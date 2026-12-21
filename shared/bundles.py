"""Experimental, offline Ed25519 detached-signature release-data verifier.
Verifier only; persistent local trust is implemented separately in feeds.py.
GPL-3.0-only.
"""
from __future__ import annotations
from datetime import datetime, timezone, timedelta
import hashlib
import hmac
import json
import re
from .ai import _reject_duplicate_keys

MANIFEST_LIMIT=16384
PAYLOAD_LIMIT=16*1024*1024
CONTEXT=b"PAKER-INDICATORS-V1\x00"
SHA=re.compile(r"[a-f0-9]{64}")

def verify_indicators(manifest, signature, key, expected_key_sha256, payload, min_sequence, now=None):
    return _verify(manifest, signature, key, expected_key_sha256, payload, min_sequence, now, True)

def _verify(manifest, signature, key, expected_key_sha256, payload, min_sequence, now, require_current):
    if not isinstance(payload,bytes) or len(payload)>PAYLOAD_LIMIT: raise ValueError("payload_limit")
    d=verify_manifest(manifest,signature,key,expected_key_sha256,min_sequence,now,require_current=require_current)
    if d["payload_size"]!=len(payload): raise ValueError("payload_size_mismatch")
    if not hmac.compare_digest(d["payload_sha256"],hashlib.sha256(payload).hexdigest()):
        raise ValueError("payload_hash_mismatch")
    return {"status":"verified_signature_and_payload","sequence":d["sequence"],
            "key_sha256":expected_key_sha256,"payload_sha256":d["payload_sha256"],
            "issued_utc":d["issued_utc"],"expires_utc":d["expires_utc"],"imported":False,"network_used":False,
            "note":"Authenticity relative to supplied trusted key; not evidence of accuracy or malware safety."}

def verify_manifest(manifest, signature, key, expected_key_sha256, min_sequence, now=None, *, require_current=True):
    """Authenticate and validate metadata before a payload download, not activation."""
    if not isinstance(manifest,bytes) or not 1<=len(manifest)<=MANIFEST_LIMIT: raise ValueError("manifest_limit")
    if not isinstance(signature,bytes) or len(signature)!=64 or not isinstance(key,bytes) or len(key)!=32:
        raise ValueError("signature_or_key_format")
    if not isinstance(expected_key_sha256,str) or not SHA.fullmatch(expected_key_sha256): raise ValueError("trusted_fingerprint_required")
    if not hmac.compare_digest(hashlib.sha256(key).hexdigest(),expected_key_sha256): raise ValueError("untrusted_key")
    if type(min_sequence) is not int or min_sequence<1: raise ValueError("minimum_sequence_required")
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
    except ImportError as e:
        raise ValueError("ed25519_backend_unavailable") from e
    try:Ed25519PublicKey.from_public_bytes(key).verify(signature,CONTEXT+manifest)
    except InvalidSignature as e:raise ValueError("invalid_signature") from e
    except UnsupportedAlgorithm as e:raise ValueError("ed25519_backend_unavailable") from e
    try:d=json.loads(manifest.decode("utf-8"),object_pairs_hook=_reject_duplicate_keys)
    except (UnicodeError,ValueError,RecursionError) as e:raise ValueError("manifest_invalid") from e
    keys={"format","kind","sequence","issued_utc","expires_utc","payload_size","payload_sha256"}
    if not isinstance(d,dict) or set(d)!=keys or d["format"]!="paker-indicators-v1" or d["kind"]!="sha256-tsv":
        raise ValueError("manifest_schema")
    if type(d["sequence"]) is not int or not min_sequence<=d["sequence"]<2**53: raise ValueError("rollback_or_bad_sequence")
    if type(d["payload_size"]) is not int or not 0<=d["payload_size"]<=PAYLOAD_LIMIT: raise ValueError("payload_size_mismatch")
    if not isinstance(d["payload_sha256"],str) or not SHA.fullmatch(d["payload_sha256"]):
        raise ValueError("payload_hash_mismatch")
    def utc(s):
        if not isinstance(s,str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z",s):raise ValueError("invalid_timestamp")
        return datetime.strptime(s,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    issued,expires=utc(d["issued_utc"]),utc(d["expires_utc"])
    now=now or datetime.now(timezone.utc)
    if now.tzinfo is None or not timedelta(0)<expires-issued<=timedelta(days=30) or (require_current and not issued<=now<expires):
        raise ValueError("expired_or_invalid_lifetime")
    return d
