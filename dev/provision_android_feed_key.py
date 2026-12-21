#!/usr/bin/env python3
"""One-time owner-operated OFFLINE provisioning of a PHF1-only key.

No upload, no APK signing, no production policy change. Run outside CI
on a trusted offline machine, with an owner-controlled encrypted backup.
"""
from __future__ import annotations

import argparse
import base64
import getpass
import hashlib
import json
import os
from pathlib import Path
import sys
import warnings

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec

ROOT = Path(__file__).resolve().parents[1]
PRIVATE_NAME = "feed-private.encrypted.pem"
PUBLIC_NAME = "feed-public.spki.der"
METADATA_NAME = "feed-public.json"


def _exclusive_write(path: Path, data: bytes, mode: int = 0o600) -> None:
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, mode)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def provision(directory: Path, password: str) -> dict[str, str]:
    """Create exactly one new key set in an explicitly chosen, new directory."""
    if len(password) < 16 or len(password.encode("utf-8")) > 1024:
        raise ValueError("Use a strong passphrase of at least 16 characters, max 1024 UTF-8 bytes")
    destination = directory.resolve()
    if destination.is_relative_to(ROOT.resolve()):
        raise ValueError("Key material must be outside the source repository")
    if directory.exists() or directory.is_symlink():
        raise FileExistsError("Choose a new, nonexistent output directory")
    if not destination.parent.is_dir():
        raise ValueError("The chosen secure parent directory must already exist")
    key = ec.generate_private_key(ec.SECP256R1())
    encrypted = key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
        serialization.BestAvailableEncryption(password.encode("utf-8")),
    )
    restored = serialization.load_pem_private_key(encrypted, password=password.encode("utf-8"))
    spki = key.public_key().public_bytes(
        serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo
    )
    if restored.public_key().public_bytes(
        serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo
    ) != spki:
        raise ValueError("Encrypted key recovery verification failed")
    metadata = {
        "purpose": "PHF1-indicator-feed-only",
        "algorithm": "ECDSA-P256-SHA256",
        "spkiBase64": base64.b64encode(spki).decode("ascii"),
        "spkiSha256": hashlib.sha256(spki).hexdigest(),
    }
    # New directory only. On Windows choose a secure parent with owner-only
    # access: POSIX mode bits do not establish Windows ACLs.
    destination.mkdir(mode=0o700, exist_ok=False)
    _exclusive_write(destination / PRIVATE_NAME, encrypted)
    _exclusive_write(destination / PUBLIC_NAME, spki)
    _exclusive_write(destination / METADATA_NAME,
                     (json.dumps(metadata, indent=2) + "\n").encode("ascii"))
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path,
                        help="New directory inside an existing secure parent, outside this repository")
    args = parser.parse_args()
    if os.environ.get("CI") or os.environ.get("GITHUB_ACTIONS") or not sys.stdin.isatty() or not sys.stderr.isatty():
        parser.error("Owner-operated interactive offline terminal required; never run key provisioning in CI")
    print("New FEED-ONLY key. Do not use an APK key. Keep the encrypted private file offline.")
    print("Choose a trusted, access-restricted parent and reserve an encrypted recovery backup.")
    if input("Type CREATE FEED KEY to proceed: ") != "CREATE FEED KEY":
        parser.error("Cancelled")
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        password = getpass.getpass("New feed key passphrase (not sent anywhere): ")
        repeated = getpass.getpass("Repeat passphrase: ")
    if password != repeated:
        parser.error("Passphrases do not match")
    metadata = provision(args.output_dir, password)
    print("Public SPKI SHA-256:", metadata["spkiSha256"])
    print("Back up the encrypted private key securely. Share ONLY feed-public.json for independent verification.")


if __name__ == "__main__":
    main()
