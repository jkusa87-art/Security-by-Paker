"""Release gate: verify signatures, package, and strictly increasing versionCode.

Inputs must be the actual previous distributed APK and the prospective update.
Use a certificate fingerprint pinned independently of either of those files.
Never extract, create, or handle private keys here.
"""
import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess

SHA256 = re.compile(r"[0-9a-f]{64}")
PACKAGE = re.compile(r"package: name='([^']+)' versionCode='([0-9]+)'")
CERT = re.compile(r"^Signer #[0-9]+ certificate SHA-256 digest: ([0-9a-fA-F]{64})$", re.M)
CHANNELS = {
    "pilot": "io.github.jkusa87art.security.pilot",
    "production": "io.github.jkusa87art.security",
}


@dataclass(frozen=True)
class Apk:
    package: str
    version_code: int
    certificate: str


def _run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True,
                          timeout=120).stdout


def inspect(sdk_tools, path):
    sig = _run(str(sdk_tools / "apksigner"), "verify", "--print-certs", str(path))
    certs = CERT.findall(sig)
    if len(certs) != 1:
        raise ValueError("Expected exactly one verified signer")
    metadata = _run(str(sdk_tools / "aapt"), "dump", "badging", str(path))
    package = PACKAGE.match(metadata.splitlines()[0]) if metadata else None
    if not package:
        raise ValueError("Missing or unexpected APK metadata")
    return Apk(package[1], int(package[2]), certs[0].lower())


def validate(previous, candidate, channel, expected):
    if not SHA256.fullmatch(expected):
        raise ValueError("An independently pinned certificate SHA-256 is required")
    if previous.package != CHANNELS[channel] or candidate.package != CHANNELS[channel]:
        raise ValueError("Package identity changed or wrong distribution channel")
    if previous.certificate != expected or candidate.certificate != expected:
        raise ValueError("Certificate mismatch; never uninstall to make an update succeed")
    if candidate.version_code <= previous.version_code:
        raise ValueError("Update versionCode must strictly increase")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tools", type=Path, required=True)
    parser.add_argument("--channel", choices=CHANNELS, required=True)
    parser.add_argument("--certificate-sha256", required=True)
    parser.add_argument("previous", type=Path)
    parser.add_argument("candidate", type=Path)
    a = parser.parse_args()
    try:
        previous, candidate = [inspect(a.tools, p) for p in (a.previous, a.candidate)]
        validate(previous, candidate, a.channel, a.certificate_sha256.lower())
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"APK upgrade rejected: {exc}\n")
    print(f"Verified {a.channel} update: {previous.version_code} -> {candidate.version_code}")


if __name__ == "__main__":
    main()
