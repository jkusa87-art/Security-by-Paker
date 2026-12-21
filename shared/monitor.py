"""Opt-in polling of one directory. Read-only, not an on-access antivirus."""
from __future__ import annotations

import os
import stat
import time
from dataclasses import dataclass
from pathlib import Path
from .file_identity import path_stat
from .scanner import (
    Evidence, Result, SkipFile, StopScan, cancelled, check_parents, file_stat,
    is_link, normal_path, scan_file, offline,
)

INTERVAL = 2.0
MAX_ENTRIES = 1000
MAX_PER_CYCLE = 8
MAX_MONITOR_BYTES = 64 * 1024 * 1024
RETRY_DELAYS = (30, 120) # two further attempts per unchanged file
TRANSIENT_CODES = frozenset({"read_error","engine_error","layer_error","engine_limit"})


class MonitorError(Exception):
    """Stable error code, not a coverage or safety verdict."""


@dataclass(frozen=True)
class Snapshot:
    files: dict
    omitted: int


@dataclass(frozen=True)
class Progress:
    observed: int
    pending: int
    stabilizing: int
    omitted: int
    retrying: int = 0


def fingerprint(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def regular(info):
    return stat.S_ISREG(info.st_mode) and not is_link(info) and not offline(info)


def _windows_fixed_drive(root):
    if os.name == "nt":
        import ctypes
        # DRIVE_FIXED only; reject UNC, mapped network, removable/unknown drives.
        get_type = ctypes.windll.kernel32.GetDriveTypeW
        get_type.argtypes = [ctypes.c_wchar_p]
        get_type.restype = ctypes.c_uint
        if get_type(str(root.anchor)) != 3:
            raise MonitorError("volume")


class FolderMonitor:
    """One explicit, flat directory, current process only; bounded metadata polling."""
    def __init__(self, path, *, hashes=None, clam=None, ai_model=None, stop=None, yara=None, signed_feed=None):
        try:
            self.root = normal_path(path)
            if self.root == self.root.parent:
                raise MonitorError("root")
            _windows_fixed_drive(self.root)
            self.identity = self._root_identity()
        except (OSError, SkipFile, ValueError):
            raise MonitorError("directory") from None
        self.hashes = dict(hashes or {})
        self.clam = clam
        self.ai_model = ai_model
        self.yara = yara
        self.signed_feed = signed_feed
        self.stop = stop
        self.previous = {}
        self.done = {}
        self.retries = {} # path -> (fingerprint, retries scheduled, due monotonic time)

    def _root_identity(self):
        check_parents(self.root)
        st = path_stat(self.root)
        if is_link(st) or offline(st) or not stat.S_ISDIR(st.st_mode) or not st.st_ino:
            raise MonitorError("directory")
        return (st.st_dev, st.st_ino)

    def verify_root(self):
        try:
            if self._root_identity() != self.identity:
                raise MonitorError("root_changed")
        except (OSError, SkipFile, MonitorError):
            raise MonitorError("root_changed") from None

    def snapshot(self):
        self.verify_root()
        files = {}
        omitted = 0
        try:
            with os.scandir(self.root) as entries:
                for count, entry in enumerate(entries, 1):
                    cancelled(self.stop)
                    if count > MAX_ENTRIES:
                        raise MonitorError("entry_limit")
                    p = self.root / entry.name
                    try:
                        # Refuse disclosed placeholders/links before opening a file-ID handle.
                        if not regular(p.lstat()):
                            omitted += 1
                            continue
                        # Do not reuse cached DirEntry metadata for actual file identity.
                        st = path_stat(p)
                        if not regular(st) or not st.st_ino:
                            omitted += 1
                            continue
                        files[p] = fingerprint(st)
                    except OSError:
                        omitted += 1
        except OSError:
            raise MonitorError("directory") from None
        self.verify_root()
        return Snapshot(files, omitted)

    def _current(self, path, expected):
        self.verify_root()
        try:
            info = file_stat(path)
            return regular(info) and fingerprint(info) == expected
        except (OSError, SkipFile):
            return False

    def cycle(self, emit):
        """One snapshot and a bounded batch. Two unchanged observations first."""
        cancelled(self.stop)
        snap = self.snapshot()
        # Removed/replaced files cannot keep an earlier completion.
        self.done = {p: sig for p, sig in self.done.items() if snap.files.get(p) == sig}
        self.retries = {p: item for p,item in self.retries.items() if snap.files.get(p)==item[0]}
        now=time.monotonic()
        stable = [p for p, sig in snap.files.items()
                  if self.previous.get(p) == sig and self.done.get(p) != sig
                  and (p not in self.retries or self.retries[p][2]<=now)]
        # First observations have priority over previously failed attempts.
        stable.sort(key=lambda p: p in self.retries)
        retrying=sum(1 for item in self.retries.values() if item[2]>now)
        waiting = sum(1 for p, sig in snap.files.items()
                      if self.previous.get(p) != sig)
        self.previous = dict(snap.files)
        # A bounded batch; completed observations are suppressed on later cycles.
        emit("progress", Progress(len(snap.files), len(stable), waiting, snap.omitted,retrying))
        remaining = len(stable)
        for path in stable[:MAX_PER_CYCLE]:
            cancelled(self.stop)
            expected = snap.files[path]
            if not self._current(path, expected):
                self.previous.pop(path, None)
                self.retries.pop(path,None)
                remaining -= 1
                waiting += 1
                continue
            result = scan_file(path, self.hashes, self.clam, self.stop,
                               max_bytes=MAX_MONITOR_BYTES, ai_model=self.ai_model, yara=self.yara, signed_feed=self.signed_feed)
            cancelled(self.stop)
            if not self._current(path, expected):
                # Don't attach a previous result to a changed path.
                result = Result(str(path), "incomplete",
                    evidence=[Evidence("Paker", "incomplete", "changed")])
                self.previous.pop(path, None)
                self.retries.pop(path,None)
                waiting += 1
            else:
                attempt=self.retries.get(path,(expected,0,0))[1]
                transient=result.state=="incomplete" and any(e.code in TRANSIENT_CODES for e in result.evidence)
                if transient and attempt<len(RETRY_DELAYS):
                    self.retries[path]=(expected,attempt+1,time.monotonic()+RETRY_DELAYS[attempt])
                    retrying+=1
                else:
                    self.retries.pop(path,None)
                    self.done[path] = expected
            emit("result", result)
            remaining -= 1
            emit("progress", Progress(len(snap.files), remaining, waiting, snap.omitted,retrying))
        self.verify_root()

    def run(self, emit):
        """Called only after explicit user start, with a cancellation Event."""
        if self.stop is None:
            raise ValueError("A cancellation event is required")
        while not self.stop.is_set():
            self.cycle(emit)
            if self.stop.wait(INTERVAL):
                break
