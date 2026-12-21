"""Bounded local metadata check; NOT an authentication or update service.

CVD/CLD header timestamps are publisher-claimed data. The trusted external
ClamAV must actually load signatures; only a successful scan AND stable
base/daily headers within policy permit a no-detections result.
"""
from __future__ import annotations
from dataclasses import dataclass
import os
from pathlib import Path
import re
import stat
import time
from .file_identity import path_stat, descriptor_stat

MAX_DAILY_AGE=7*86400
CLOCK_TOLERANCE=300
MAX_HEADER=512
NUMBER=re.compile(r"[0-9]{1,10}\Z")

@dataclass(frozen=True)
class Header:
    version: int
    signatures: int
    timestamp: int

@dataclass(frozen=True)
class DatabaseStatus:
    state: str
    daily: Header | None = None
    # Compare immutable identity/header tuples across scans, not just mtime.
    identity: tuple = ()


def parse_header(data):
    if len(data)!=MAX_HEADER:
        raise ValueError("header_length")
    line=data.rstrip(b" \r\n\x00").decode("ascii")
    fields=line.split(":")
    if len(fields)!=9 or fields[0]!="ClamAV-VDB" or not all(c.isprintable() for c in line):
        raise ValueError("header_format")
    if not all(NUMBER.fullmatch(fields[i]) for i in (2,3,4,8)):
        raise ValueError("header_numbers")
    version,signatures,timestamp=(int(fields[i]) for i in (2,3,8))
    if min(version,signatures,timestamp)<=0:
        raise ValueError("header_numbers")
    return Header(version,signatures,timestamp)


def _linked(s):
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s,"st_file_attributes",0)&0x400)

def _identity(s):
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def _file_header(path):
    before=path_stat(path)
    if _linked(before) or not stat.S_ISREG(before.st_mode) or before.st_size<=MAX_HEADER:
        raise ValueError("unsafe_signature_file")
    flags=os.O_RDONLY|getattr(os,"O_BINARY",0)|getattr(os,"O_NOFOLLOW",0)|getattr(os,"O_NONBLOCK",0)
    fd=os.open(path,flags)
    with os.fdopen(fd,"rb") as f:
        opened=descriptor_stat(f.fileno())
        if _linked(opened) or not stat.S_ISREG(opened.st_mode) or _identity(opened)!=_identity(before):
            raise ValueError("changed_signature_file")
        data=f.read(MAX_HEADER)
        if _identity(opened)!=_identity(descriptor_stat(f.fileno())):
            raise ValueError("changed_signature_file")
    after=path_stat(path)
    if _linked(after) or _identity(before)!=_identity(after):
        raise ValueError("changed_signature_file")
    return parse_header(data),(path.name,_identity(before),data)


def database_status(directory, now=None):
    if directory is None:
        return DatabaseStatus("implicit")
    root=Path(directory)
    now=time.time() if now is None else now
    try:
        if os.name=="nt":
            from .clam_worker import local_path
            local_path(str(root),directory=True)
        # Do not follow directory junctions or symlinks. No directory listing:
        # exactly four candidate names, so custom DB count cannot exhaust us.
        for parent in (root,*root.parents):
            info=parent.lstat()
            if _linked(info) or not stat.S_ISDIR(info.st_mode):
                raise ValueError("unsafe_signature_directory")
        headers={}
        identities=[]
        for stem in ("main","daily"):
            candidates=[]
            for suffix in (".cvd",".cld"):
                p=root/(stem+suffix)
                try:
                    p.lstat()
                except FileNotFoundError:
                    continue
                candidates.append(p)
            if not candidates:
                return DatabaseStatus("missing")
            if len(candidates)!=1:
                return DatabaseStatus("ambiguous")
            header,ident=_file_header(candidates[0])
            headers[stem]=header
            identities.append(ident)
        daily=headers["daily"]
        if any(h.timestamp>now+CLOCK_TOLERANCE for h in headers.values()):
            return DatabaseStatus("future",daily,tuple(identities))
        if now-daily.timestamp>MAX_DAILY_AGE:
            return DatabaseStatus("stale",daily,tuple(identities))
        return DatabaseStatus("recent_header",daily,tuple(identities))
    except (OSError,ValueError,UnicodeError,OverflowError):
        return DatabaseStatus("unverified")


def negative_scan_status(before,after):
    """Reason code for a non-match which cannot be treated as comprehensive."""
    if before.state!="recent_header":
        return "clam_db_"+before.state
    if after.state!="recent_header":
        return "clam_db_"+after.state
    if before.identity!=after.identity:
        return "clam_db_changed"
    return None
