"""Experimental encrypted incident copy. NOT removal/quarantine of original files.

Read-only source; no execution, no original filename/path in container, no
overwrite. Only restore to a new nonstandard extension after explicit choice
in UI. Not a sandbox; only harmless samples until system testing/audit.
GPL-3.0-only.
"""
from __future__ import annotations

import hashlib
import hmac
import os
import re
import secrets
import stat
import tempfile
from pathlib import Path
from dataclasses import dataclass
from .file_identity import path_stat,descriptor_stat
from .scanner import Result, SkipFile, check_parents, file_stat, normal_path, unchanged
from .monitor import offline
from .vault import (
    _backend, _key, _master, VaultError, VaultUnavailable,
    SALT_BYTES, NONCE_BYTES, TAG_BYTES,
)

MAGIC = b"PAKER-ISO\x01"
HEADER_BYTES = len(MAGIC) + SALT_BYTES + NONCE_BYTES
MAX_SAMPLE = 16 * 1024 * 1024
DIGEST_BYTES = 32
MAX_CONTAINER = HEADER_BYTES + DIGEST_BYTES + MAX_SAMPLE + TAG_BYTES
ISOLATED_EXT = ".paker-isolated"
RECOVERED_EXT = ".paker-recovered"
ELIGIBLE = ("detected", "review", "test")


class IsolationError(ValueError):
    """Stable error code, no secrets or untrusted strings."""


@dataclass(frozen=True)
class CopyInfo:
    size: int
    sha256: str


def eligible(result):
    return (isinstance(result, Result) and result.state in ELIGIBLE
            and isinstance(result.path, str) and bool(result.path)
            and type(result.size) is int and 0 <= result.size <= MAX_SAMPLE
            and isinstance(result.sha256, str)
            and re.fullmatch(r"[a-f0-9]{64}", result.sha256) is not None)


def _read(path, limit, required_size=None):
    """Bounded descriptor read with ordinary metadata race checks."""
    try:
        p = normal_path(path)
        before = file_stat(p)
        if offline(before):
            raise IsolationError("unsupported")
        if before.st_size > limit:
            raise IsolationError("size_limit")
        if required_size is not None and before.st_size != required_size:
            raise IsolationError("source_changed")
        flags = os.O_RDONLY | getattr(os,"O_BINARY",0) | getattr(os,"O_NOFOLLOW",0) | getattr(os,"O_NONBLOCK",0)
        fd = os.open(p,flags)
        with os.fdopen(fd,"rb") as f:
            opened = descriptor_stat(f.fileno())
            if not stat.S_ISREG(opened.st_mode) or offline(opened) or not unchanged(before,opened):
                raise IsolationError("source_changed")
            data = f.read(limit+1)
            if len(data)>limit or len(data)!=opened.st_size or not unchanged(opened,descriptor_stat(f.fileno())):
                raise IsolationError("source_changed")
        if not unchanged(before,file_stat(p)):
            raise IsolationError("source_changed")
        return data
    except (OSError, SkipFile, TypeError, ValueError) as exc:
        if isinstance(exc,IsolationError):raise
        raise IsolationError("read_failed") from None


def _check_destination(path, extension):
    try:
        p=normal_path(path)
        if p.suffix.lower()!=extension:
            raise IsolationError("invalid_extension")
        check_parents(p)
        if os.path.lexists(p):
            raise IsolationError("destination_exists")
        # Reject directory identity changes during write; normal race protection
        # only, not a hostile-local-filesystem guarantee.
        parent=path_stat(p.parent)
        if offline(parent) or not parent.st_ino:
            raise IsolationError("unsupported")
        return p,(parent.st_dev,parent.st_ino)
    except (OSError,SkipFile,ValueError,TypeError) as exc:
        if isinstance(exc,IsolationError):
            raise
        raise IsolationError("write_failed") from None


def _parent_matches(path, identity):
    try:
        check_parents(path)
        s=path_stat(path.parent)
        return (s.st_dev,s.st_ino)==identity and not offline(s)
    except (OSError,SkipFile):
        return False


def _write_new(path, data, extension):
    """Same-directory temp + fsync + no-clobber link. No unsafe fallback.

    Recovery temp contains plaintext with a nonstandard extension. On failure
    cleanup only our own temp inode, and do not touch an existing destination.
    Power loss can leave the temporary file. No permissions/ACL changes.
    """
    p,identity=_check_destination(path,extension)
    tmp=None
    temp_identity=None
    try:
        prefix=".paker-isolation-" if extension==ISOLATED_EXT else ".paker-recovery-"
        fd,raw=tempfile.mkstemp(prefix=prefix,suffix=extension,dir=p.parent)
        tmp=Path(raw)
        with os.fdopen(fd,"wb") as f:
            st=descriptor_stat(f.fileno())
            temp_identity=(st.st_dev,st.st_ino)
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        if not _parent_matches(p,identity):
            raise IsolationError("destination_changed")
        st=file_stat(tmp)
        if (st.st_dev,st.st_ino)!=temp_identity or st.st_size!=len(data):
            raise IsolationError("destination_changed")
        os.link(tmp,p)
    except FileExistsError:
        raise IsolationError("destination_exists") from None
    except (OSError,SkipFile):
        raise IsolationError("write_failed") from None
    finally:
        if tmp is not None and temp_identity is not None and _parent_matches(p,identity):
            try:
                st=file_stat(tmp)
                if (st.st_dev,st.st_ino)==temp_identity:
                    tmp.unlink()
            except (OSError,SkipFile):
                pass


def _crypt(password):
    try:
        return _master(password),_backend()
    except VaultUnavailable:
        raise IsolationError("crypto_unavailable") from None
    except VaultError:
        raise IsolationError("invalid_password") from None


def _encrypt(data,password):
    master,backend=_crypt(password)
    Argon2id,AESGCM,_,UnsupportedAlgorithm=backend
    salt=secrets.token_bytes(SALT_BYTES)
    nonce=secrets.token_bytes(NONCE_BYTES)
    header=MAGIC+salt+nonce
    digest=hashlib.sha256(data).digest()
    try:
        key=_key(Argon2id,master,salt)
        return header+AESGCM(key).encrypt(nonce,digest+data,header)
    except UnsupportedAlgorithm:
        raise IsolationError("crypto_unavailable") from None


def _decrypt(blob,password):
    if (type(blob) is not bytes or not HEADER_BYTES+DIGEST_BYTES+TAG_BYTES<=len(blob)<=MAX_CONTAINER
            or not blob.startswith(MAGIC)):
        raise IsolationError("invalid_container")
    master,backend=_crypt(password)
    Argon2id,AESGCM,InvalidTag,UnsupportedAlgorithm=backend
    header=blob[:HEADER_BYTES]
    salt=header[len(MAGIC):len(MAGIC)+SALT_BYTES]
    nonce=header[-NONCE_BYTES:]
    try:
        key=_key(Argon2id,master,salt)
        payload=AESGCM(key).decrypt(nonce,blob[HEADER_BYTES:],header)
    except InvalidTag:
        raise IsolationError("authentication_failed") from None
    except UnsupportedAlgorithm:
        raise IsolationError("crypto_unavailable") from None
    digest,data=payload[:DIGEST_BYTES],payload[DIGEST_BYTES:]
    if len(digest)!=DIGEST_BYTES or len(data)>MAX_SAMPLE or not hmac.compare_digest(hashlib.sha256(data).digest(),digest):
        raise IsolationError("invalid_container")
    return data,CopyInfo(len(data),digest.hex())


def create_copy(result,destination,password):
    """Save authenticated encrypted copy of SAME CONTENT as eligible scan result.

    Original is never moved, deleted, locked, executed or modified.
    """
    if not eligible(result):
        raise IsolationError("invalid_result")
    _check_destination(destination,ISOLATED_EXT)
    data=_read(result.path,MAX_SAMPLE,result.size)
    digest=hashlib.sha256(data).hexdigest()
    if not hmac.compare_digest(digest,result.sha256):
        raise IsolationError("source_changed")
    blob=_encrypt(data,password)
    _write_new(destination,blob,ISOLATED_EXT)
    return CopyInfo(len(data),digest)


def _read_container(container,password):
    try:
        if normal_path(container).suffix.lower()!=ISOLATED_EXT:
            raise IsolationError("invalid_extension")
    except (SkipFile,OSError,TypeError,ValueError) as exc:
        if isinstance(exc,IsolationError):raise
        raise IsolationError("read_failed") from None
    return _decrypt(_read(container,MAX_CONTAINER),password)


def verify_copy(container,password):
    """Authenticate and verify content hash, without writing recovered data."""
    _,info=_read_container(container,password)
    return info


def recover_copy(container,destination,password):
    """Explicit export of decrypted contents as new nonstandard-extension file."""
    _check_destination(destination,RECOVERED_EXT)
    data,info=_read_container(container,password)
    _write_new(destination,data,RECOVERED_EXT)
    return info
