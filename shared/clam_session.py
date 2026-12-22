"""One local clamd process per scan: signatures are loaded once, not per file.

File contents are streamed over a loopback socket, so sample paths never reach
the engine's command line. The daemon only lives as long as the scan session.
Windows starts it through clam_worker, inside a kill-on-close job object.
GPL-3.0-only.
"""
from __future__ import annotations

import os
from pathlib import Path
import re
import shutil
import signal
import socket
import struct
import subprocess
import tempfile
import time
from .worker_launch import child_environment, worker_command

STREAM_LIMIT = 100 * 1024 * 1024
START_TIMEOUT = 240
FILE_TIMEOUT = 150
CHUNK = 256 * 1024
CONFIG = """TCPSocket {port}
TCPAddr 127.0.0.1
Foreground yes
AlertEncrypted yes
AlertExceedsMax yes
StreamMaxLength 101M
MaxThreads 2
SelfCheck 0
"""


class SessionError(Exception):
    """The daemon is unavailable; callers fall back to the one-shot engine."""


def daemon_path(scanner):
    """clamd installed next to the chosen clamscan (or the system one on Linux)."""
    name = "clamd.exe" if os.name == "nt" else "clamd"
    sibling = Path(scanner).with_name(name)
    if sibling.is_file():
        return sibling
    if os.name != "nt" and Path(scanner).parent in (Path("/usr/bin"), Path("/usr/local/bin")):
        found = shutil.which("clamd", path="/usr/sbin:/usr/local/sbin:/usr/bin:/usr/local/bin")
        return Path(found) if found else None
    return None


def free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class ClamSession:
    def __init__(self, scanner, database):
        self.scanner = Path(scanner)
        self.database = Path(database)
        self.process = None
        self.port = None
        self.temp = None

    def start(self, stop=None):
        if daemon_path(self.scanner) is None:
            raise SessionError("daemon_missing")
        self.port = free_port()
        environment = child_environment()
        environment["LC_ALL"] = environment["LANG"] = "C"
        try:
            if os.name == "nt":
                command, cwd = worker_command("clam", Path(__file__).with_name("clam_worker.py"),
                                              ["daemon", str(self.scanner), str(self.database), str(self.port)])
            else:
                self.temp = tempfile.TemporaryDirectory(prefix="paker-clamd-")
                config = Path(self.temp.name) / "clamd.conf"
                config.write_text(CONFIG.format(port=self.port), encoding="ascii")
                command = [str(daemon_path(self.scanner)), "--config-file=" + str(config),
                           "--datadir=" + str(self.database)]
                cwd = self.temp.name
            # Never a pipe: an unread pipe could block a chatty engine.
            self.process = subprocess.Popen(
                command, cwd=cwd, env=environment, shell=False, stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                start_new_session=os.name != "nt",
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            deadline = time.monotonic() + START_TIMEOUT
            while True:
                if stop is not None and stop.is_set():
                    raise SessionError("cancelled")
                if self.process.poll() is not None:
                    raise SessionError("daemon_exit")
                try:
                    if self._command(b"zPING\0", 5) == "PONG":
                        return self
                except OSError:
                    pass
                if time.monotonic() > deadline:
                    raise SessionError("daemon_timeout")
                time.sleep(.15)
        except OSError:
            self.close()
            raise SessionError("daemon_start") from None
        except BaseException:
            self.close()
            raise

    def alive(self):
        return self.process is not None and self.process.poll() is None

    def _command(self, data, timeout):
        with socket.create_connection(("127.0.0.1", self.port), timeout=2) as s:
            s.settimeout(timeout)
            s.sendall(data)
            return self._reply(s)

    @staticmethod
    def _reply(s):
        data = b""
        while not data.endswith(b"\0") and len(data) < 4096:
            block = s.recv(1024)
            if not block:
                break
            data += block
        return data.rstrip(b"\0").decode("utf-8", errors="replace").strip()

    def scan(self, path, stop=None):
        """Raw daemon verdict for exactly the bytes read here."""
        if not self.alive():
            raise SessionError("daemon_exit")
        flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
        try:
            with os.fdopen(os.open(path, flags), "rb") as f, \
                    socket.create_connection(("127.0.0.1", self.port), timeout=5) as s:
                s.settimeout(30)
                s.sendall(b"zINSTREAM\0")
                total = 0
                while block := f.read(CHUNK):
                    if stop is not None and stop.is_set():
                        raise SessionError("cancelled")
                    total += len(block)
                    if total > STREAM_LIMIT:
                        raise SessionError("size_limit")
                    s.sendall(struct.pack(">I", len(block)) + block)
                s.sendall(struct.pack(">I", 0))
                # Short receive slices keep cancellation responsive.
                s.settimeout(.25)
                deadline = time.monotonic() + FILE_TIMEOUT
                data = b""
                while not data.endswith(b"\0"):
                    if stop is not None and stop.is_set():
                        raise SessionError("cancelled")
                    if time.monotonic() > deadline or len(data) > 4096:
                        raise SessionError("file_timeout")
                    try:
                        block = s.recv(1024)
                    except socket.timeout:
                        continue
                    if not block:
                        raise SessionError("daemon_reply")
                    data += block
        except OSError:
            raise SessionError("stream_error") from None
        return data.rstrip(b"\0").decode("utf-8", errors="replace").strip()

    def close(self):
        process, self.process = self.process, None
        if process is not None:
            if process.poll() is None:
                if os.name == "nt":
                    process.kill()  # the worker's job object ends clamd as well
                else:
                    try:
                        os.killpg(process.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                pass
        if self.temp is not None:
            self.temp.cleanup()
            self.temp = None


def parse_reply(reply):
    """('clean'|'found'|'error', signature name or '')."""
    if reply == "stream: OK":
        return "clean", ""
    match = re.fullmatch(r"stream: (.{1,300}) FOUND", reply)
    if match:
        return "found", match.group(1)
    return "error", ""
