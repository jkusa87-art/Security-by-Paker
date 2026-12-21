"""Experimental, local encrypted vault snapshots. Not an audited password manager.

No networking, plaintext files, logs, clipboard integration, or overwrite.
Cryptography is provided by the optional cryptography package. No fallback.
GPL-3.0-only.
"""
from __future__ import annotations
import json
import os
import secrets
import stat
import tempfile
import unicodedata
from pathlib import Path
from .file_identity import path_stat,descriptor_stat
from .scanner import normal_path, check_parents, file_stat, unchanged, SkipFile

MAGIC=b"PAKER-VLT\x01"
SALT_BYTES=16
NONCE_BYTES=12
HEADER_BYTES=len(MAGIC)+SALT_BYTES+NONCE_BYTES
TAG_BYTES=16
MAX_PLAINTEXT=1024*1024
MAX_BLOB=HEADER_BYTES+MAX_PLAINTEXT+TAG_BYTES
MAX_ENTRIES=200
FIELDS={"title":256,"username":512,"site":1024,"password":2048}
MIN_MASTER=16
MAX_MASTER=1024
# v1 parameters are fixed, not controlled by an untrusted file.
MEMORY_KIB=64*1024
ITERATIONS=3
LANES=4

class VaultError(ValueError):
    """Only non-sensitive, stable error codes are exposed."""
class VaultUnavailable(VaultError):
    pass

def _backend():
    try:
        from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        from cryptography.exceptions import InvalidTag, UnsupportedAlgorithm
        return Argon2id,AESGCM,InvalidTag,UnsupportedAlgorithm
    except ImportError:
        raise VaultUnavailable("crypto_unavailable") from None

def backend_available():
    try:
        _backend()
        return True
    except VaultUnavailable:
        return False

def _master(value):
    if type(value) is not str or not MIN_MASTER<=len(value)<=MAX_MASTER or not value.strip():
        raise VaultError("invalid_master")
    try:
        return value.encode("utf-8",errors="strict")
    except UnicodeError:
        raise VaultError("invalid_master") from None

def _field(key,value):
    if type(value) is not str or len(value)>FIELDS[key]:
        raise VaultError("invalid_entry")
    try:
        encoded=value.encode("utf-8",errors="strict")
    except UnicodeError:
        raise VaultError("invalid_entry") from None
    if len(encoded)>FIELDS[key] or "\x00" in value:
        raise VaultError("invalid_entry")
    if key in ("title","username","site") and any(unicodedata.category(c).startswith("C") for c in value):
        raise VaultError("invalid_entry")
    if key in ("title","password") and not value.strip():
        raise VaultError("invalid_entry")
    return value

def validate_entries(entries):
    if type(entries) is not list or len(entries)>MAX_ENTRIES:
        raise VaultError("invalid_entries")
    clean=[]
    for entry in entries:
        if type(entry) is not dict or set(entry)!=set(FIELDS):
            raise VaultError("invalid_entry")
        clean.append({key:_field(key,entry[key]) for key in FIELDS})
    return clean

def _unique_pairs(pairs):
    out={}
    for key,value in pairs:
        if key in out:
            raise VaultError("invalid_payload")
        out[key]=value
    return out

def _serialize(entries):
    clean=validate_entries(entries)
    payload=json.dumps({"version":1,"entries":clean},ensure_ascii=False,
                       separators=(",",":"),allow_nan=False).encode("utf-8")
    if len(payload)>MAX_PLAINTEXT:
        raise VaultError("payload_limit")
    return payload

def _deserialize(payload):
    if len(payload)>MAX_PLAINTEXT:
        raise VaultError("invalid_payload")
    try:
        doc=json.loads(payload.decode("utf-8"),object_pairs_hook=_unique_pairs)
        if type(doc) is not dict or set(doc)!={"version","entries"} or type(doc["version"]) is not int or doc["version"]!=1:
            raise VaultError("invalid_payload")
        return validate_entries(doc["entries"])
    except (ValueError,TypeError,UnicodeError,RecursionError):
        raise VaultError("invalid_payload") from None

def _key(kdf,password,salt):
    return kdf(salt=salt,length=32,iterations=ITERATIONS,lanes=LANES,
               memory_cost=MEMORY_KIB).derive(password)

def encrypt_vault(entries,master_password):
    payload=_serialize(entries)
    password=_master(master_password)
    Argon2id,AESGCM,_,UnsupportedAlgorithm=_backend()
    salt=secrets.token_bytes(SALT_BYTES)
    nonce=secrets.token_bytes(NONCE_BYTES)
    header=MAGIC+salt+nonce
    try:
        key=_key(Argon2id,password,salt)
        return header+AESGCM(key).encrypt(nonce,payload,header)
    except UnsupportedAlgorithm:
        raise VaultUnavailable("crypto_unavailable") from None

def _header(blob):
    if type(blob) is not bytes or not HEADER_BYTES+TAG_BYTES<=len(blob)<=MAX_BLOB or not blob.startswith(MAGIC):
        raise VaultError("invalid_container")
    return blob[:HEADER_BYTES]

def decrypt_vault(blob,master_password):
    header=_header(blob)
    password=_master(master_password)
    Argon2id,AESGCM,InvalidTag,UnsupportedAlgorithm=_backend()
    salt=header[len(MAGIC):len(MAGIC)+SALT_BYTES]
    nonce=header[-NONCE_BYTES:]
    try:
        key=_key(Argon2id,password,salt)
        plaintext=AESGCM(key).decrypt(nonce,blob[HEADER_BYTES:],header)
    except InvalidTag:
        raise VaultError("authentication_failed") from None
    except UnsupportedAlgorithm:
        raise VaultUnavailable("crypto_unavailable") from None
    return _deserialize(plaintext)

def read_vault(path,master_password):
    """Bounded read of an explicitly chosen regular file; no links or devices."""
    try:
        p=normal_path(path)
        before=file_stat(p)
        if before.st_size>MAX_BLOB or before.st_size<HEADER_BYTES+TAG_BYTES:
            raise VaultError("invalid_container")
        flags=os.O_RDONLY|getattr(os,"O_BINARY",0)|getattr(os,"O_NOFOLLOW",0)|getattr(os,"O_NONBLOCK",0)
        fd=os.open(p,flags)
        with os.fdopen(fd,"rb") as f:
            opened=descriptor_stat(f.fileno())
            if not stat.S_ISREG(opened.st_mode) or not unchanged(before,opened):
                raise VaultError("read_failed")
            blob=f.read(MAX_BLOB+1)
            if len(blob)>MAX_BLOB or len(blob)!=opened.st_size or not unchanged(opened,descriptor_stat(f.fileno())):
                raise VaultError("read_failed")
        if not unchanged(before,file_stat(p)):
            raise VaultError("read_failed")
    except (OSError,SkipFile):
        raise VaultError("read_failed") from None
    return decrypt_vault(blob,master_password)

def save_new_vault(path,entries,master_password):
    """Create an encrypted snapshot atomically. Never overwrite an existing name.

    Same-directory temporary file, fsync, then atomic no-clobber hard link.
    Fails on filesystems without hard-link support; no weaker fallback.
    No plaintext is ever written, even on an interrupted save.
    Does not claim resistance to a hostile local filesystem or power-loss
    durability on every OS/filesystem.
    """
    blob=encrypt_vault(entries,master_password)
    tmp=None
    try:
        p=normal_path(path)
        if p.suffix.lower()!=".pakervault":
            raise VaultError("invalid_extension")
        check_parents(p)
        if os.path.lexists(p):
            raise VaultError("destination_exists")
        fd,raw=tempfile.mkstemp(prefix=".paker-vault-",suffix=".tmp",dir=p.parent)
        tmp=Path(raw)
        with os.fdopen(fd,"wb") as f:
            f.write(blob)
            f.flush()
            os.fsync(f.fileno())
        check_parents(p)
        # os.link refuses an existing target (including symlinks).
        os.link(tmp,p)
    except FileExistsError:
        raise VaultError("destination_exists") from None
    except (OSError,SkipFile):
        raise VaultError("write_failed") from None
    finally:
        if tmp is not None:
            try: tmp.unlink()
            except OSError: pass  # residual temp contains authenticated ciphertext only
