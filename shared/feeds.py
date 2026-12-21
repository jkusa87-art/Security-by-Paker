"""Explicit offline signed hash feed; one pinned issuer, no production key.
GPL-3.0-only. Local state is not tamper-proof against privileged users.
"""
from __future__ import annotations
import base64
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import io
import os
from pathlib import Path
import stat
import tempfile
from types import MappingProxyType
import unicodedata
from .ai import _reject_duplicate_keys
from .bundles import MANIFEST_LIMIT, PAYLOAD_LIMIT, SHA, _verify, verify_indicators
from .file_identity import path_stat,descriptor_stat
from .scanner import Evidence, SkipFile, check_parents, file_stat, is_link, normal_path, unchanged

STATE_LIMIT = 4*((PAYLOAD_LIMIT+MANIFEST_LIMIT+128+2)//3)+4096
MAX_ROWS = 100_000
STATE = ".paker-indicators.json"
LOCK = ".paker-indicators.lock"


def default_store_path():
    return Path(os.environ.get("LOCALAPPDATA") or Path.home()/".local/share")/"AI-Security-by-Paker"/"indicators"


def bounded_bytes(path, limit):
    p = normal_path(path)
    before = file_stat(p)
    if before.st_size > limit:
        raise ValueError("file_limit")
    fd = os.open(p, os.O_RDONLY | getattr(os,"O_BINARY",0) | getattr(os,"O_NOFOLLOW",0) | getattr(os,"O_NONBLOCK",0))
    with os.fdopen(fd,"rb") as f:
        opened = descriptor_stat(f.fileno())
        if not stat.S_ISREG(opened.st_mode) or not unchanged(before,opened):
            raise ValueError("changed")
        data = f.read(limit+1)
        if len(data)>limit or len(data)!=opened.st_size or not unchanged(opened,descriptor_stat(f.fileno())):
            raise ValueError("changed_or_limit")
    if not unchanged(before,file_stat(p)):
        raise ValueError("changed")
    return data


def parse_payload(payload):
    if not isinstance(payload,bytes) or not 1<=len(payload)<=PAYLOAD_LIMIT:
        raise ValueError("feed_payload_invalid")
    result = {}
    try:
        # LF/CRLF only, no hidden record separators.
        for number,line in enumerate(io.StringIO(payload.decode("utf-8"),newline="\n"),1):
            if number>MAX_ROWS+1000:
                raise ValueError("feed_payload_invalid")
            if line.endswith("\n"):
                line=line[:-1].removesuffix("\r")
            if not line:
                continue
            if line.startswith("#"):
                if not all(c.isprintable() for c in line):
                    raise ValueError("feed_payload_invalid")
                continue
            parts=line.split("\t")
            if len(parts)!=2:
                raise ValueError("feed_payload_invalid")
            digest,label=parts
            if not SHA.fullmatch(digest) or not 1<=len(label)<=160 or label!=label.strip() or any(not c.isprintable() or unicodedata.category(c).startswith("C") for c in label):
                raise ValueError("feed_payload_invalid")
            if digest in result or len(result)>=MAX_ROWS:
                raise ValueError("feed_payload_invalid")
            result[digest]=label
    except UnicodeError as exc:
        raise ValueError("feed_payload_invalid") from exc
    if not result:
        raise ValueError("feed_payload_invalid")
    return MappingProxyType(result)


def utc(s):
    return datetime.strptime(s,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


@dataclass(frozen=True)
class FeedSnapshot:
    info: object = None
    hashes: object = None

    def status(self, now=None):
        if self.info is None:
            return "invalid"
        now=now or datetime.now(timezone.utc)
        if now.tzinfo is None or not utc(self.info["issued_utc"])<=now<utc(self.info["expires_utc"]):
            return "inactive"
        return "active"

    def evidence(self,digest,now=None):
        status=self.status(now)
        if status!="active":
            return Evidence("Paker signed DB","incomplete","signed_feed_"+status)
        version=f"seq={self.info['sequence']}; SHA-256={self.info['payload_sha256']}"
        if digest in self.hashes:
            return Evidence("Paker signed DB","review","signed_feed_match",self.hashes[digest]+" · "+version)
        return Evidence("Paker signed DB","unknown","signed_feed_no_match",version)


def directory(path):
    check_parents(path)
    s=path_stat(path)
    if is_link(s) or not stat.S_ISDIR(s.st_mode):
        raise ValueError("feed_store_invalid")
    return s


def ensure_parents(path):
    try:
        directory(path)
    except FileNotFoundError:
        ensure_parents(path.parent)
        try:
            path.mkdir(mode=0o700)
        except FileExistsError:
            pass
        directory(path)


def same_identity(a,b):
    return (a.st_dev,a.st_ino)==(b.st_dev,b.st_ino)


class FeedStore:
    def __init__(self, path):
        self.root=normal_path(path)
        self.state=self.root/STATE

    def exists(self):
        # A link, malformed state, or an inaccessible path must not be interpreted as unconfigured.
        for p in reversed((self.root,*self.root.parents)):
            try:
                s=p.lstat()
            except FileNotFoundError:
                return False
            if is_link(s) or not stat.S_ISDIR(s.st_mode):
                raise ValueError("feed_store_invalid")
        return True

    def _read(self):
        directory(self.root)
        raw=bounded_bytes(self.state,STATE_LIMIT)
        d=json.loads(raw.decode("utf-8"),object_pairs_hook=_reject_duplicate_keys)
        if not isinstance(d,dict) or set(d)!={"schema","manifest","signature","key","pin","floor","payload"} or type(d["schema"]) is not int or d["schema"]!=1:
            raise ValueError("feed_store_invalid")
        if type(d["floor"]) is not int or not 1<=d["floor"]<2**53:
            raise ValueError("feed_store_invalid")
        def decode(k):
            if not isinstance(d[k],str):
                raise ValueError("feed_store_invalid")
            return base64.b64decode(d[k],validate=True)
        manifest,signature,key,payload=(decode(k) for k in ("manifest","signature","key","payload"))
        # Historical state remains the sequence floor even if no longer active.
        info=_verify(manifest,signature,key,d["pin"],payload,d["floor"],None,False)
        hashes=parse_payload(payload)
        info["imported"]=True
        return d,key,FeedSnapshot(MappingProxyType(info),hashes)

    def load(self):
        try:
            if not self.exists():
                return None
            return self._read()[2]
        except (OSError,ValueError,SkipFile,RecursionError):
            return FeedSnapshot()

    def install(self,manifest,signature,payload,*,key=None,pin=None,floor=None,now=None,expected_pin=None):
        initial=not self.exists()
        if initial:
            if expected_pin is not None:
                raise ValueError("feed_store_changed")
            # Verify before creating any directories. User supplies independently trusted pin.
            info=verify_indicators(manifest,signature,key,pin,payload,floor,now)
            hashes=parse_payload(payload)
            ensure_parents(self.root.parent)
            self.root.mkdir(mode=0o700)  # exclusive; another creator means abort
        elif any(v is not None for v in (key,pin,floor)):
            raise ValueError("feed_key_already_pinned")
        root_id=directory(self.root)
        lock=self.root/LOCK
        lock.mkdir(mode=0o700)  # never steal an existing lock
        lock_id=path_stat(lock)
        temp=None
        temp_id=None
        try:
            if not initial:
                old,key,snapshot=self._read()
                old_id=file_stat(self.state)
                pin,floor=old["pin"],old["floor"]
                if expected_pin is not None and pin!=expected_pin:
                    raise ValueError("feed_store_changed")
                info=verify_indicators(manifest,signature,key,pin,payload,snapshot.info["sequence"]+1,now)
                hashes=parse_payload(payload)
            data={"schema":1,"pin":pin,"floor":floor}
            for k,v in (("manifest",manifest),("signature",signature),("key",key),("payload",payload)):
                data[k]=base64.b64encode(v).decode("ascii")
            encoded=json.dumps(data,ensure_ascii=True,separators=(",",":")).encode("ascii")
            if len(encoded)>STATE_LIMIT:
                raise ValueError("feed_store_invalid")
            fd,name=tempfile.mkstemp(prefix=".paker-indicators-",dir=self.root)
            temp=Path(name)
            with os.fdopen(fd,"wb") as file:
                temp_id=descriptor_stat(file.fileno())
                file.write(encoded)
                file.flush()
                os.fsync(file.fileno())
            if not same_identity(root_id,directory(self.root)) or not same_identity(lock_id,path_stat(lock)):
                raise ValueError("feed_store_changed")
            if initial:
                # Create without replacing anything else.
                os.link(temp,self.state)
            else:
                if not unchanged(old_id,file_stat(self.state)):
                    raise ValueError("feed_store_changed")
                os.replace(temp,self.state)
                temp=None
            info["imported"]=True
            return FeedSnapshot(MappingProxyType(info),hashes)
        finally:
            try:
                if temp is not None and temp_id is not None and same_identity(root_id,directory(self.root)) and same_identity(temp_id,path_stat(temp)):
                    temp.unlink()
            except (OSError,ValueError,SkipFile):
                pass
            try:
                if same_identity(root_id,directory(self.root)) and same_identity(lock_id,path_stat(lock)):
                    lock.rmdir()
            except (OSError,ValueError,SkipFile):
                pass
