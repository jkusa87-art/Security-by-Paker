"""Bounded read-only APK structural inspection, not signature verification.
No extraction, execution, installation, decryption or networking. GPL-3.0-only.
"""
from __future__ import annotations
import os
import re
import stat
import struct
import zipfile
from pathlib import Path
from .file_identity import path_stat,descriptor_stat
from .scanner import MAX_BYTES, file_stat, normal_path, unchanged, SkipFile
MAX_ENTRIES=10000
MAX_CD=4*1024*1024
MAX_EXPANDED=2*1024*1024*1024

def _directory(f,size):
    # Restrict central directory before invoking ZipFile. Reject ZIP64/multi-disk.
    if size<22: raise ValueError("not_zip")
    f.seek(max(0,size-65557))
    tail=f.read(65557)
    i=tail.rfind(b"PK\x05\x06")
    if i<0 or len(tail)-i<22: raise ValueError("missing_eocd")
    marker,disk,cd_disk,n_disk,n_total,cd_size,cd_offset,comment=struct.unpack_from("<4s4H2LH",tail,i)
    end_offset=size-len(tail)+i
    if i+22+comment!=len(tail): raise ValueError("invalid_eocd")
    if disk or cd_disk or n_disk!=n_total or n_total==65535 or cd_size==0xffffffff or cd_offset==0xffffffff:
        raise ValueError("unsupported_zip_layout")
    if n_total>MAX_ENTRIES or cd_size>MAX_CD: raise ValueError("directory_limit")
    if cd_offset+cd_size!=end_offset or cd_offset<4: raise ValueError("directory_bounds")
    # Reject ZIP64 locator, even if ordinary EOCD fields were forged.
    if end_offset>=20:
        f.seek(end_offset-20)
        if f.read(4)==b"PK\x06\x07": raise ValueError("zip64_unsupported")
    f.seek(0)
    if f.read(4)!=b"PK\x03\x04": raise ValueError("no_local_header")
    return n_total,cd_offset

def inspect_apk(path):
    p=normal_path(Path(path))
    before=file_stat(p)
    if before.st_size>MAX_BYTES: raise ValueError("apk_size_limit")
    fd=os.open(p,os.O_RDONLY|getattr(os,"O_BINARY",0)|getattr(os,"O_NOFOLLOW",0)|getattr(os,"O_NONBLOCK",0))
    with os.fdopen(fd,"rb") as f:
        opened=descriptor_stat(f.fileno())
        if not stat.S_ISREG(opened.st_mode) or not unchanged(before,opened): raise ValueError("file_changed")
        count,offset=_directory(f,opened.st_size)
        marker=False
        if offset>=16:
            f.seek(offset-16)
            marker=f.read(16)==b"APK Sig Block 42"
        flags=set(); names=set(); folded=set(); total=0; dex=0; legacy=0; has_manifest=False
        try:
            with zipfile.ZipFile(f,"r") as z:
                infos=z.infolist()
                if len(infos)!=count or z.start_dir!=offset: raise ValueError("directory_mismatch")
                for e in infos:
                    raw=e.orig_filename
                    name=e.filename
                    total+=e.file_size
                    if raw!=name or "\x00" in raw or any(ord(c)<32 or ord(c)==127 for c in raw): flags.add("ambiguous_entry_name")
                    if name.startswith(("/","\\")) or "\\" in name or re.match(r"^[A-Za-z]:",name) or ".." in name.split("/"): flags.add("unsafe_entry_path")
                    if name in names: flags.add("duplicate_entry")
                    if name.casefold() in folded and name not in names: flags.add("case_collision")
                    names.add(name);folded.add(name.casefold())
                    if e.flag_bits&1: flags.add("encrypted_entry")
                    if e.compress_type not in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED): flags.add("unusual_compression")
                    if stat.S_ISLNK(e.external_attr>>16): flags.add("symlink_entry")
                    if e.file_size>64*1024*1024 and e.file_size>max(1,e.compress_size)*200: flags.add("expansion_ratio")
                    if e.header_offset<0 or e.header_offset>=offset: flags.add("entry_offset")
                    if name=="AndroidManifest.xml" and not e.is_dir() and e.file_size>0: has_manifest=True
                    if re.fullmatch(r"classes(?:[2-9]|[1-9][0-9]+)?\.dex",name): dex+=1
                    if re.fullmatch(r"META-INF/[^/]+\.(?:RSA|DSA|EC)",name,re.IGNORECASE): legacy+=1
        except (zipfile.BadZipFile,RuntimeError,UnicodeError,NotImplementedError) as e:
            raise ValueError("invalid_zip_directory") from e
        if total>MAX_EXPANDED: flags.add("expansion_total")
        if not has_manifest: flags.add("manifest_missing")
        if not unchanged(opened,descriptor_stat(f.fileno())): raise ValueError("file_changed")
    if not unchanged(before,file_stat(p)): raise ValueError("file_changed")
    return {"module":"paker-apk-structure-v1","status":"review" if flags else "unknown",
            "entry_count":count,"declared_expanded_bytes":total,"manifest_entry_present":has_manifest,
            "dex_entries":dex,"legacy_signature_entries":legacy,"signing_block_marker":marker,
            "signature_status":"unverified","flags":sorted(flags),
            "verdict":"not_a_safety_verdict","network_used":False,"extracted":False}
