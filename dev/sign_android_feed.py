#!/usr/bin/env python3
"""Offline PHF1 publisher. Does not fetch, generate keys, or publish anything."""
from __future__ import annotations
import argparse
import getpass
import hashlib
from pathlib import Path
import re
import struct
import time
import unicodedata
from dataclasses import dataclass

MAX_PAYLOAD = 4 * 1024 * 1024
MAX_SEQUENCE = 9007199254740991
MAX_TIME = 4102444800
MAX_LIFETIME = 14 * 86400
MAX_ENVELOPE = 32 + MAX_PAYLOAD + 2 + 80


def validate_payload(payload: bytes) -> None:
    if not 1 <= len(payload) <= MAX_PAYLOAD:
        raise ValueError("payload size")
    # Canonical publisher subset: unique lowercase hashes, UTF-8 TSV, LF only.
    if not payload.endswith(b"\n"):
        raise ValueError("missing final LF")
    seen = set()
    for line in payload.decode("utf-8").split("\n")[:-1]:
        fields = line.split("\t")
        if len(fields) != 2:
            raise ValueError("TSV")
        digest, label = fields
        if not re.fullmatch(r"[a-f0-9]{64}", digest) or digest in seen:
            raise ValueError("hash")
        if not label or label.strip() != label or len(label.encode("utf-16-le")) // 2 > 160:
            raise ValueError("label")
        if any(unicodedata.category(c)[0] == "C" or unicodedata.category(c) in ("Zl", "Zp") for c in label):
            raise ValueError("unsafe label")
        seen.add(digest)
        if len(seen) > 100_000:
            raise ValueError("too many rows")
    if not seen:
        raise ValueError("empty")


def envelope(payload: bytes, key, sequence: int, issued: int, expires: int) -> bytes:
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec
    validate_payload(payload)
    if not isinstance(key, ec.EllipticCurvePrivateKey) or not isinstance(key.curve, ec.SECP256R1):
        raise ValueError("P-256 feed-only signing key required")
    if not 1 <= sequence <= MAX_SEQUENCE or not 0 < issued < expires <= MAX_TIME or expires - issued > MAX_LIFETIME:
        raise ValueError("sequence or validity")
    body = struct.pack(">IqqqI", 0x50484631, sequence, issued, expires, len(payload)) + payload
    signature = key.sign(body, ec.ECDSA(hashes.SHA256()))
    if not 8 <= len(signature) <= 80:
        raise ValueError("signature size")
    key.public_key().verify(signature, body, ec.ECDSA(hashes.SHA256()))
    return body + struct.pack(">H", len(signature)) + signature


@dataclass(frozen=True)
class VerifiedFeed:
    sequence: int
    issued: int
    expires: int
    payload_sha256: str


def check_digest(raw: bytes, expected: str, purpose: str) -> None:
    if not re.fullmatch(r"[a-fA-F0-9]{64}", expected) or hashlib.sha256(raw).hexdigest() != expected.lower():
        raise ValueError(f"{purpose} digest mismatch")


def read_bounded(path: Path, limit: int) -> bytes:
    with path.open("rb") as f:
        data = f.read(limit + 1)
    if not 1 <= len(data) <= limit:
        raise ValueError("file size")
    return data


def verify_existing(raw: bytes, public_key, expected_sha256: str) -> VerifiedFeed:
    """Authenticate even an expired predecessor; expiry does not reset sequence."""
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec
    check_digest(raw, expected_sha256, "previous envelope")
    if not isinstance(public_key, ec.EllipticCurvePublicKey) or not isinstance(public_key.curve, ec.SECP256R1):
        raise ValueError("P-256 feed-only signing key required")
    if not 35 <= len(raw) <= MAX_ENVELOPE:
        raise ValueError("envelope size")
    magic, sequence, issued, expires, size = struct.unpack(">IqqqI", raw[:32])
    if magic != 0x50484631 or not 1 <= sequence <= MAX_SEQUENCE or not 0 < issued < expires <= MAX_TIME or expires - issued > MAX_LIFETIME:
        raise ValueError("envelope header")
    if not 1 <= size <= MAX_PAYLOAD or 32 + size + 2 > len(raw):
        raise ValueError("payload size")
    end = 32 + size
    sig_size = struct.unpack(">H", raw[end:end+2])[0]
    if not 8 <= sig_size <= 80 or end + 2 + sig_size != len(raw):
        raise ValueError("signature size")
    public_key.verify(raw[end+2:], raw[:end], ec.ECDSA(hashes.SHA256()))
    payload = raw[32:end]
    validate_payload(payload)
    return VerifiedFeed(sequence, issued, expires, hashlib.sha256(payload).hexdigest())


def check_transition(sequence: int, issued: int, previous: VerifiedFeed | None, *, initial: bool) -> None:
    """No skipped or repeated release numbers, nor a backwards publisher clock."""
    if not 1 <= sequence <= MAX_SEQUENCE or not 0 < issued <= MAX_TIME:
        raise ValueError("invalid release number or issue time")
    if initial:
        if previous is not None or sequence != 1:
            raise ValueError("initial release must be sequence 1 without a predecessor")
        return
    if previous is None or sequence != previous.sequence + 1 or issued < previous.issued:
        raise ValueError("expected next sequence and nondecreasing issue time")

def main():
    from cryptography.hazmat.primitives import serialization
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reviewed-tsv", required=True, type=Path)
    parser.add_argument("--reviewed-tsv-sha256", required=True, help="Independently approved exact TSV digest")
    parser.add_argument("--encrypted-key", required=True, type=Path)
    parser.add_argument("--expected-spki-sha256", required=True)
    parser.add_argument("--sequence", required=True, type=int)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--initial", action="store_true", help="Explicit unpublished sequence 1 only")
    mode.add_argument("--previous-feed", type=Path, help="Exact last published envelope, even if expired")
    parser.add_argument("--previous-feed-sha256", help="Independently recorded last published artifact digest")
    parser.add_argument("--expires-days", default=7, type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if not 1 <= args.expires_days <= 14:
        parser.error("expiry must be 1–14 days")
    if bool(args.previous_feed) != bool(args.previous_feed_sha256):
        parser.error("previous feed and its independent SHA-256 are both required")
    payload = read_bounded(args.reviewed_tsv, MAX_PAYLOAD)
    check_digest(payload, args.reviewed_tsv_sha256, "reviewed TSV")
    validate_payload(payload)
    pem = read_bounded(args.encrypted_key, 16 * 1024)
    if len(pem) > 16 * 1024 or not pem.startswith(b"-----BEGIN ENCRYPTED PRIVATE KEY-----"):
        parser.error("encrypted PKCS#8 PEM required")
    key = serialization.load_pem_private_key(pem, getpass.getpass("Feed signing key password: ").encode("utf-8"))
    spki = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    if hashlib.sha256(spki).hexdigest() != args.expected_spki_sha256.lower():
        parser.error("unexpected key identity")
    previous = None
    if args.previous_feed:
        previous = verify_existing(read_bounded(args.previous_feed, MAX_ENVELOPE),
                                   key.public_key(), args.previous_feed_sha256)
    issued = int(time.time())
    check_transition(args.sequence, issued, previous, initial=args.initial)
    signed = envelope(payload, key, args.sequence, issued, issued + args.expires_days * 86400)
    verified = verify_existing(signed, key.public_key(), hashlib.sha256(signed).hexdigest())
    if verified.payload_sha256 != args.reviewed_tsv_sha256.lower() or verified.sequence != args.sequence:
        raise ValueError("signed artifact mismatch")
    # Never overwrite an existing artifact. This is a local offline operation.
    with args.output.open("xb") as f:
        f.write(signed)
    print("PHF1 sha256:", hashlib.sha256(signed).hexdigest())


if __name__ == "__main__":
    main()
