"""Optional YARA rule adapter; controlled child process, not an OS sandbox."""
from __future__ import annotations
import hashlib
import json
import os
import re
import stat
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from .file_identity import path_stat,descriptor_stat
from .scanner import Evidence, SkipFile, cancelled, file_stat, normal_path, unchanged, MAX_YARA_BYTES

MAX_SOURCE=128*1024
MAX_REPLY=8192
MAX_RULES=12
WALL_SECONDS=8.0
RULE_ID=re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,127}\Z")
ERRORS=frozenset({
    "unavailable","version_mismatch","compile_error","invalid_input","scan_timeout",
    "scan_error","worker_limit_failed","worker_error","worker_timeout","worker_reply",
})

class YaraError(ValueError):
    """Stable non-sensitive code."""
    pass


def validate_source(source):
    if (type(source) is not bytes or not 0<len(source)<=MAX_SOURCE):
        raise YaraError("rule_size")
    try:text=source.decode("ascii")
    except UnicodeError:raise YaraError("rule_format") from None
    if (any(c not in "\r\n\t" and not 32<=ord(c)<=126 for c in text)
            or re.search(r"\b(?:import|include)\b",text,re.ASCII|re.IGNORECASE)):
        raise YaraError("rule_format")
    return source


def read_source(path):
    try:
        p=normal_path(path)
        if p.suffix.lower() not in (".yar",".yara"):
            raise YaraError("rule_format")
        before=file_stat(p)
        if before.st_size>MAX_SOURCE or not before.st_size:
            raise YaraError("rule_size")
        # No symlinks, offline/recall placeholders, or other unsupported objects.
        if getattr(before,"st_file_attributes",0)&(0x1000|0x40000|0x400000):
            raise YaraError("rule_read")
        fd=os.open(p,os.O_RDONLY|getattr(os,"O_BINARY",0)|getattr(os,"O_NOFOLLOW",0)|getattr(os,"O_NONBLOCK",0))
        with os.fdopen(fd,"rb") as file:
            opened=descriptor_stat(file.fileno())
            if not stat.S_ISREG(opened.st_mode) or not unchanged(before,opened):raise YaraError("rule_read")
            raw=file.read(MAX_SOURCE+1)
            if len(raw)!=opened.st_size or not unchanged(opened,descriptor_stat(file.fileno())):raise YaraError("rule_read")
        if not unchanged(before,file_stat(p)):raise YaraError("rule_read")
    except (OSError,SkipFile):raise YaraError("rule_read") from None
    return validate_source(raw)


def decode_reply(raw,mode):
    if type(raw) is not bytes or not 0<len(raw)<=MAX_REPLY:
        raise YaraError("worker_reply")
    def unique(pairs):
        obj={}
        for k,v in pairs:
            if k in obj:raise ValueError("duplicate key")
            obj[k]=v
        return obj
    try:
        p=json.loads(raw.decode("ascii"),object_pairs_hook=unique)
    except (ValueError,UnicodeError,RecursionError):raise YaraError("worker_reply") from None
    if type(p) is not dict or type(p.get("status")) is not str:
        raise YaraError("worker_reply")
    status=p["status"]
    if status in ERRORS and set(p)=={"status"}:
        raise YaraError(status)
    if mode=="compile" and p=={"status":"ready"}:return p
    if (mode!="scan" or status not in ("match","no_match") or set(p)!={"status","rules","bounded"}
            or type(p["rules"]) is not list or type(p["bounded"]) is not bool):
        raise YaraError("worker_reply")
    names=p["rules"]
    if (len(names)>MAX_RULES or any(type(n) is not str or RULE_ID.fullmatch(n) is None for n in names)
            or len(set(names))!=len(names) or (status=="match")!=bool(names)
            or p["bounded"]!=(len(names)==MAX_RULES)):
        raise YaraError("worker_reply")
    return p


def run_worker(mode,source,sample=b"",stop=None):
    if mode not in ("compile","scan") or type(sample) is not bytes or len(sample)>MAX_YARA_BYTES or mode=="compile" and sample:
        raise YaraError("invalid_input")
    source=validate_source(source)
    cancelled(stop)
    payload=struct.pack("!II",len(source),len(sample))+source+sample
    script=Path(__file__).with_name("yara_worker.py").resolve()
    from .worker_launch import worker_command,child_environment
    try:
        cmd,cwd=worker_command("yara",script,[mode])
        with tempfile.TemporaryFile() as output:
            with subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=output,stderr=subprocess.DEVNULL,
                                  shell=False,cwd=cwd,env=child_environment(),creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0)) as proc:
                start=time.monotonic()
                first=True
                try:
                    while True:
                        cancelled(stop)
                        if time.monotonic()-start>WALL_SECONDS:
                            raise YaraError("worker_timeout")
                        if os.fstat(output.fileno()).st_size>MAX_REPLY:
                            raise YaraError("worker_reply")
                        try:
                            proc.communicate(input=payload if first else None,timeout=.1)
                            break
                        except subprocess.TimeoutExpired:
                            first=False
                    cancelled(stop)
                    if proc.returncode!=0:raise YaraError("worker_error")
                    output.seek(0)
                    raw=output.read(MAX_REPLY+1)
                finally:
                    if proc.poll() is None:
                        proc.kill()
                        proc.communicate()
        return decode_reply(raw,mode)
    except (OSError,subprocess.SubprocessError):
        raise YaraError("worker_error") from None


class YaraEngine:
    def __init__(self,source):
        self.source=validate_source(source)
        self.sha256=hashlib.sha256(self.source).hexdigest()
        # Don't allow a silently inactive or invalid engine configuration.
        run_worker("compile",self.source)

    @classmethod
    def from_file(cls,path):
        return cls(read_source(path))

    def scan(self,data,stop=None):
        if type(data) is not bytes or len(data)>MAX_YARA_BYTES:
            return Evidence("YARA","incomplete","yara_size_limit")
        try:
            p=run_worker("scan",self.source,data,stop)
        except YaraError as exc:
            return Evidence("YARA","incomplete","yara_"+str(exc),self.sha256)
        if p["status"]=="match":
            # Never elevate explicitly selected rules to a confirmed malware verdict.
            return Evidence("YARA","review","yara_match_bounded" if p["bounded"] else "yara_match",
                            ", ".join(p["rules"])+" | Rules SHA-256: "+self.sha256)
        return Evidence("YARA","unknown","yara_no_match",self.sha256)
