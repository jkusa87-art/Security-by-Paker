"""Local quarantine: the exact scanned file is moved out of reach, reversibly.

The stored copy is re-encoded (not encrypted) so it cannot be started or opened
by accident and other scanners do not report it again. The original is removed
only after the stored copy has been read back and its SHA-256 matches the scan.
On Windows removal goes through the same exclusive handle that was verified.
GPL-3.0-only.
"""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import stat
import time

from .file_identity import descriptor_stat
from .scanner import MAX_BYTES, Result, SkipFile, check_parents, file_stat, normal_path, unchanged

MAGIC = b"PAKER-QUARANTINE\x01"
CHUNK = 1024 * 1024
MAX_ITEMS = 2000
MAX_META = 96 * 1024
ELIGIBLE = ("detected", "review", "test")
ID_RE = re.compile(r"[0-9a-f]{32}")
SHA_RE = re.compile(r"[0-9a-f]{64}")


class QuarantineError(ValueError):
    """Stable code only; never a path or file content."""


@dataclass(frozen=True)
class Item:
    id: str
    path: str
    size: int
    sha256: str
    reason: str
    state: str
    moved: int
    mtime_ns: int
    zone: str = ""

    @property
    def name(self):
        return re.split(r"[\\/]", self.path)[-1]


def default_directory():
    if os.name == "nt":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    else:
        base = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    return base / "Security-by-Paker" / "quarantine"


def eligible(result):
    return (isinstance(result, Result) and result.state in ELIGIBLE and bool(result.path)
            and isinstance(result.sha256, str) and SHA_RE.fullmatch(result.sha256) is not None)


def system_location(path):
    """Never remove operating-system files because of a possible false alarm."""
    if os.name != "nt":
        return any(Path(path).is_relative_to(p) for p in ("/usr", "/bin", "/sbin", "/lib", "/lib64", "/etc", "/boot"))
    root = os.environ.get("SystemRoot")
    if not root:
        return True
    value = os.path.normcase(str(path))
    return value.startswith(os.path.normcase(root).rstrip("\\") + "\\")


def _tables(key):
    # Fixed, documented byte permutation: it must decode the same way in every
    # future version of Python and of this application.
    noise = b"".join(hashlib.sha256(f"{key}:{i}".encode("ascii")).digest() for i in range(16))
    order = list(range(256))
    for i in range(255, 0, -1):
        j = int.from_bytes(noise[2 * i:2 * i + 2], "big") % (i + 1)
        order[i], order[j] = order[j], order[i]
    encode = bytes(order)
    decode = bytearray(256)
    for i, value in enumerate(encode):
        decode[value] = i
    return encode, bytes(decode)


def _open_exclusive(path):
    """Read+delete handle. Others cannot write, rename or replace the object."""
    import ctypes
    from ctypes import wintypes as w
    import msvcrt
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateFileW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, ctypes.c_void_p, w.DWORD, w.DWORD, w.HANDLE]
    k.CreateFileW.restype = w.HANDLE
    # GENERIC_READ|DELETE, FILE_SHARE_READ, OPEN_EXISTING, OPEN_REPARSE_POINT
    # The resident antivirus or the indexer may hold a new file for a moment.
    for attempt in range(12):
        handle = k.CreateFileW(str(path), 0x80000000 | 0x00010000, 1, None, 3, 0x00200000, None)
        if handle is not None and handle != ctypes.c_void_p(-1).value:
            break
        error = ctypes.get_last_error()
        if error not in (32, 33) or attempt == 11:
            raise ctypes.WinError(error)
        time.sleep(.15)
    return msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)


def _delete_open(fd):
    import ctypes
    from ctypes import wintypes as w
    import msvcrt
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.SetFileInformationByHandle.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD]
    k.SetFileInformationByHandle.restype = w.BOOL
    flag = ctypes.c_ubyte(1)
    if not k.SetFileInformationByHandle(msvcrt.get_osfhandle(fd), 4, ctypes.byref(flag), 1):
        raise ctypes.WinError(ctypes.get_last_error())


@contextmanager
def _writable(path):
    """A read-only attribute would block removal; restore it if we fail."""
    mode = path.lstat().st_mode
    changed = os.name == "nt" and not mode & stat.S_IWRITE
    if changed:
        os.chmod(path, mode | stat.S_IWRITE)
    try:
        yield
    except BaseException:
        if changed and path.exists():
            os.chmod(path, mode)
        raise


def _zone(path):
    if os.name != "nt":
        return ""
    try:
        with open(str(path) + ":Zone.Identifier", "rb") as f:
            return f.read(4096).decode("utf-8", errors="ignore")
    except OSError:
        return ""


class Quarantine:
    def __init__(self, directory=None):
        self.directory = Path(directory) if directory is not None else default_directory()

    def _file(self, item_id):
        if not isinstance(item_id, str) or ID_RE.fullmatch(item_id) is None:
            raise QuarantineError("invalid_item")
        return self.directory / (item_id + ".pakerq")

    def _prepare(self):
        try:
            self.directory.mkdir(parents=True, exist_ok=True)
            check_parents(self.directory / "x")
        except (OSError, SkipFile):
            raise QuarantineError("storage") from None

    def _header(self, f):
        if f.read(len(MAGIC)) != MAGIC:
            raise QuarantineError("invalid_item")
        size = int.from_bytes(f.read(4), "big")
        if not 0 < size <= MAX_META:
            raise QuarantineError("invalid_item")
        try:
            meta = json.loads(f.read(size))
            key = meta.pop("key")
            item = Item(**meta)
            ok = (type(key) is str and re.fullmatch(r"[0-9a-f]{32}", key) and SHA_RE.fullmatch(item.sha256)
                  and type(item.path) is str and 0 < len(item.path) <= 32768 and type(item.size) is int
                  and 0 <= item.size <= MAX_BYTES and item.state in ELIGIBLE and type(item.reason) is str
                  and type(item.moved) is int and type(item.mtime_ns) is int and type(item.zone) is str)
        except (ValueError, TypeError, KeyError, UnicodeDecodeError):
            ok = False
        if not ok:
            raise QuarantineError("invalid_item")
        return item, key

    def items(self):
        """Newest first. Unreadable entries are left alone and not listed."""
        result = []
        try:
            entries = sorted(self.directory.glob("*.pakerq"))[:MAX_ITEMS]
        except OSError:
            return result
        for path in entries:
            try:
                file_stat(path)
                with path.open("rb") as f:
                    item, _key = self._header(f)
                if item.id == path.stem:
                    result.append(item)
            except (OSError, SkipFile, QuarantineError):
                continue
        return sorted(result, key=lambda i: i.moved, reverse=True)

    def _verify(self, path, item):
        """Read the stored copy back completely before trusting it."""
        with path.open("rb") as f:
            stored, key = self._header(f)
            if item is not None and stored != item:
                raise QuarantineError("invalid_item")
            _encode, decode = _tables(key)
            digest, size = hashlib.sha256(), 0
            while block := f.read(CHUNK):
                digest.update(block.translate(decode))
                size += len(block)
        if digest.hexdigest() != stored.sha256 or size != stored.size:
            raise QuarantineError("damaged")
        return stored, decode

    def add(self, result, reason=""):
        if not eligible(result):
            raise QuarantineError("invalid_result")
        try:
            source = normal_path(result.path)
            if system_location(source):
                raise QuarantineError("system_file")
            self._prepare()
            before = file_stat(source)
            if before.st_nlink != 1:
                raise QuarantineError("linked")
            if before.st_size > MAX_BYTES:
                raise QuarantineError("size_limit")
            if shutil.disk_usage(self.directory).free < before.st_size + 32 * CHUNK:
                raise QuarantineError("disk_space")
            with _writable(source):
                return self._move(source, result, reason)
        except QuarantineError:
            raise
        except SkipFile:
            raise QuarantineError("changed") from None
        except FileNotFoundError:
            raise QuarantineError("missing") from None
        except OSError as exc:
            # Sharing violation (also a PermissionError in Python): the file is
            # open elsewhere, e.g. it is running.
            if getattr(exc, "winerror", 0) in (32, 33):
                raise QuarantineError("in_use") from None
            raise QuarantineError("access" if isinstance(exc, PermissionError) else "io") from None

    def _move(self, source, result, reason):
        item_id, key = secrets.token_hex(16), secrets.token_hex(16)
        target = self._file(item_id)
        encode, _decode = _tables(key)
        zone = _zone(source)
        before = file_stat(source)
        if os.name == "nt":
            fd = _open_exclusive(source)
        else:
            fd = os.open(source, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        created = False
        try:
            with os.fdopen(fd, "rb") as f:
                opened = descriptor_stat(f.fileno())
                if not unchanged(before, opened):
                    raise QuarantineError("changed")
                item = Item(item_id, str(source), opened.st_size, result.sha256, str(reason)[:300],
                            result.state, int(time.time()), opened.st_mtime_ns, zone)
                meta = json.dumps({**item.__dict__, "key": key}, ensure_ascii=True).encode("ascii")
                if len(meta) > MAX_META:
                    raise QuarantineError("invalid_result")
                digest = hashlib.sha256()
                with target.open("xb") as out:
                    created = True
                    out.write(MAGIC + len(meta).to_bytes(4, "big") + meta)
                    while block := f.read(CHUNK):
                        digest.update(block)
                        out.write(block.translate(encode))
                    out.flush()
                    os.fsync(out.fileno())
                if digest.hexdigest() != result.sha256 or not unchanged(opened, descriptor_stat(f.fileno())):
                    raise QuarantineError("changed")
                self._verify(target, item)
                if os.name == "nt":
                    _delete_open(f.fileno())
                else:
                    if not unchanged(opened, file_stat(source)):
                        raise QuarantineError("changed")
                    source.unlink()
        except BaseException:
            if created and os.path.lexists(source):
                target.unlink(missing_ok=True)
            raise
        return item

    def restore(self, item_id, destination=None):
        """Write back a verified copy; never replaces an existing file."""
        path = self._file(item_id)
        created = None
        try:
            file_stat(path)
            item, decode = self._verify(path, None)
            target = normal_path(destination or item.path)
            check_parents(target)
            with path.open("rb") as f, target.open("xb") as out:
                created = target
                self._header(f)
                while block := f.read(CHUNK):
                    out.write(block.translate(decode))
                out.flush()
                os.fsync(out.fileno())
            if item.zone and os.name == "nt":
                # Keep the Windows "downloaded from the Internet" warning.
                try:
                    with open(str(target) + ":Zone.Identifier", "w", encoding="utf-8", newline="") as f:
                        f.write(item.zone)
                except OSError:
                    pass
            os.utime(target, ns=(item.mtime_ns, item.mtime_ns))
            path.unlink()
            return target
        except QuarantineError:
            raise
        except FileExistsError:
            raise QuarantineError("destination_exists") from None
        except (FileNotFoundError, SkipFile):
            raise QuarantineError("destination_missing") from None
        except OSError:
            if created is not None:
                created.unlink(missing_ok=True)
            raise QuarantineError("io") from None

    def delete(self, item_id):
        path = self._file(item_id)
        try:
            file_stat(path)
            path.unlink()
        except (OSError, SkipFile):
            raise QuarantineError("io") from None
