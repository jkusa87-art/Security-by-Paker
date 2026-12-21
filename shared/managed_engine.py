"""Install the pinned official portable ClamAV package in a private local cache.

No administrator, shell, service or upload. Fail closed on an unexpected cache,
archive layout or digest. Only the application's exact upstream ZIP is trusted.
GPL-3.0-only.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import tempfile
import time
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, ProxyHandler, Request
import zipfile

from .windows_paths import windows_part_is_reserved

VERSION = "1.5.5"
URL = f"https://github.com/Cisco-Talos/clamav/releases/download/clamav-{VERSION}/clamav-{VERSION}.win.x64.zip"
SHA256 = "90169f5e551010bfbd0208b50d9b2fa8988ef396cccbd46b0cc8cae03e22a4a4"
HOSTS = {"github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com", "github-releases.githubusercontent.com"}
MAX_ARCHIVE = 300 * 1024**2
MAX_EXPANDED = 4 * 1024**3
MAX_RUNTIME = 2 * 1024**3
MAX_ITEMS = 4096
CHUNK = 1024**2


def stopped(stop):
    if stop is not None and stop.is_set():
        raise InterruptedError("cancelled")


def plain(path, directory=False):
    s = path.lstat()
    if getattr(s, "st_file_attributes", 0) & 0x400 or not (
        stat.S_ISDIR(s.st_mode) if directory else stat.S_ISREG(s.st_mode) and s.st_nlink == 1
    ):
        raise ValueError("unsafe_engine_cache")
    return s


def safe_url(url):
    p = urlsplit(url)
    return p.scheme == "https" and p.hostname in HOSTS and p.netloc == p.hostname and not p.fragment


class OfficialRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not safe_url(newurl):
            raise ValueError("unexpected_download_redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(target, stop):
    opener = build_opener(ProxyHandler({}), OfficialRedirect())
    h = hashlib.sha256()
    total = 0
    deadline = time.monotonic() + 300
    stopped(stop)
    with opener.open(Request(URL, headers={"User-Agent": "PakerSecurity/ClamAV-bootstrap"}), timeout=20) as response:
        if not safe_url(response.geturl()):
            raise ValueError("unexpected_download_host")
        length = response.headers.get("Content-Length")
        if length is not None and not 0 < int(length) <= MAX_ARCHIVE:
            raise ValueError("archive_size")
        with target.open("xb") as file:
            while True:
                stopped(stop)
                if time.monotonic() > deadline:
                    raise TimeoutError("download_timeout")
                block = response.read(CHUNK)
                if not block:
                    break
                total += len(block)
                if total > MAX_ARCHIVE:
                    raise ValueError("archive_size")
                h.update(block)
                file.write(block)
    if not total or h.hexdigest() != SHA256:
        raise ValueError("archive_digest")


def digest_stream(file, stop):
    h = hashlib.sha256()
    while True:
        stopped(stop)
        block = file.read(CHUNK)
        if not block:
            return h.hexdigest()
        h.update(block)


def manifest(z):
    """Validate all archive names before writing anything, including Windows aliases."""
    dirs = set()
    explicit = set()
    files = {}
    casing = {}
    size = 0
    if not 0 < len(z.infolist()) <= MAX_ITEMS:
        raise ValueError("archive_items")
    for item in z.infolist():
        name = item.orig_filename
        # zipfile can normalize backslashes on Windows and truncate at NUL.
        # Validate the original name, not just its normalized representation.
        if name != item.filename:
            raise ValueError("archive_path")
        raw = name[:-1] if item.is_dir() else name
        parts = raw.split("/")
        if (not raw or "\\" in name or any(
            not part or part in (".", "..") or windows_part_is_reserved(part)
            or any(ord(c) < 32 or c in '<>:"|?*' for c in part) for part in parts
        ) or len(raw)>240 or item.flag_bits & 1):
            raise ValueError("archive_path")
        mode = stat.S_IFMT(item.external_attr >> 16)
        if mode not in (0, stat.S_IFDIR if item.is_dir() else stat.S_IFREG):
            raise ValueError("archive_type")
        path = PurePosixPath(raw)
        for part in (path, *path.parents):
            if part == PurePosixPath("."):
                continue
            key = str(part).casefold()
            if key in casing and casing[key] != part:
                raise ValueError("archive_alias")
            casing[key] = part
        if path in explicit:
            raise ValueError("archive_duplicate")
        explicit.add(path)
        dirs.update(p for p in path.parents if p != PurePosixPath("."))
        if item.is_dir():
            dirs.add(path)
        else:
            size += item.file_size
            if size > MAX_EXPANDED:
                raise ValueError("archive_expanded_size")
            files[path] = item
    if dirs.intersection(files):
        raise ValueError("archive_collision")
    engines = [p for p in files if p.name.lower() == "clamscan.exe"]
    if len(engines) != 1 or engines[0].with_name("freshclam.exe") not in files:
        raise ValueError("archive_layout")
    # Preserve the vendor's complete directory layout, including certificate
    # stores, configuration, libraries and notices. Only omit Windows debug
    # symbol files; they are not needed to execute the engine or FreshClam.
    # The original verified ZIP still retains all of them.
    engine = engines[0]
    runtime = {p: item for p, item in files.items() if p.suffix.lower() != ".pdb"}
    if sum(item.file_size for item in runtime.values()) > MAX_RUNTIME:
        raise ValueError("archive_runtime_size")
    runtime_dirs = {parent for p in runtime for parent in p.parents if parent != PurePosixPath(".")}
    return runtime_dirs, runtime, engine


def verify_package(root, stop=None, *, extract=False):
    plain(root, True)
    archive, payload = root / "clamav.zip", root / "payload"
    if not 0 < plain(archive).st_size <= MAX_ARCHIVE:
        raise ValueError("archive_size")
    if set(p.name for p in root.iterdir()) != ({"clamav.zip"} if extract else {"clamav.zip", "payload"}):
        raise ValueError("unexpected_engine_entry")
    # Verify and parse the same open archive.
    with archive.open("rb") as f:
        if digest_stream(f, stop) != SHA256:
            raise ValueError("archive_digest")
        f.seek(0)
        with zipfile.ZipFile(f) as z:
            dirs, files, engine = manifest(z)
            if extract:
                if shutil.disk_usage(root).free < sum(item.file_size for item in files.values()) + 64 * CHUNK:
                    raise OSError("insufficient_engine_disk_space")
                payload.mkdir()
                for path in sorted(dirs, key=lambda p: len(p.parts)):
                    stopped(stop)
                    (payload / path).mkdir()
                for path, item in files.items():
                    stopped(stop)
                    with z.open(item) as source, (payload / path).open("xb") as dest:
                        while block := source.read(CHUNK):
                            stopped(stop)
                            dest.write(block)
            plain(payload, True)
            # Refuse extra DLLs/configuration files as well as replaced binaries.
            expected = dirs | set(files)
            seen = set()
            def walk(directory, relative):
                for entry in directory.iterdir():
                    stopped(stop)
                    path = relative / entry.name
                    if path not in expected or path in seen:
                        raise ValueError("unexpected_engine_entry")
                    seen.add(path)
                    plain(entry, path in dirs)
                    if path in dirs:
                        walk(entry, path)
                    else:
                        item = files[path]
                        if entry.stat().st_size != item.file_size:
                            raise ValueError("engine_file_size")
                        with entry.open("rb") as actual, z.open(item) as original:
                            if digest_stream(actual, stop) != digest_stream(original, stop):
                                raise ValueError("engine_file_digest")
            walk(payload, PurePosixPath("."))
            if seen != expected:
                raise ValueError("missing_engine_entry")
            return payload / engine


def provision(root, allow_download=False, stop=None):
    """Root is an already validated local directory. Never replace an existing cache."""
    plain(root, True)
    target = root / ("clamav-engine-" + VERSION)
    stopped(stop)
    if os.path.lexists(target):
        return verify_package(target, stop)
    if not allow_download:
        return None
    stage = Path(tempfile.mkdtemp(prefix="clamav-stage-", dir=root))
    try:
        download(stage / "clamav.zip", stop)
        verify_package(stage, stop, extract=True)
        stopped(stop)
        # On Windows rename cannot replace an existing directory.
        try:
            stage.rename(target)
        except FileExistsError:
            pass
        return verify_package(target, stop)
    finally:
        if stage.exists():
            shutil.rmtree(stage)


def prepare(allow_download, stop=None):
    if os.name != "nt":
        return None
    from .clam_worker import local_path
    root = local_path(os.environ["LOCALAPPDATA"], directory=True) / "Security-by-Paker"
    root.mkdir(exist_ok=True)
    local_path(str(root), directory=True)
    executable = provision(root, allow_download, stop)
    if executable is not None:
        local_path(str(executable))
    return executable
