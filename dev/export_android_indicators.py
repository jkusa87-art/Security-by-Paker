"""Generate Android review-only historical research indicators from pinned source blobs.

No network, no source key, no malware downloads. A maintainer can replace the
five snapshots and their independent provenance pins after reviewing upstream
changes. This generator never fetches or implicitly trusts a moving branch.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "third_party/eset-ioc"
TARGET = ROOT / "android/app/src/main/java/io/github/jkusa87art/security/HashScanner.java"
LICENSE = ROOT / "android/app/src/main/res/raw/eset_ioc_license.txt"
BEGIN = "        // BEGIN GENERATED ESET RESEARCH HASHES\n"
END = "        // END GENERATED ESET RESEARCH HASHES"
ALLOWED = {"aridspy": "AridSpy", "gref": "GREF / BadBazaar", "kamran": "Kamran",
           "gravityrat": "GravityRAT", "ngate": "NGate"}

def git_blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def checked_rows():
    index = json.loads((DATA / "sources.json").read_text())
    if index["license"] != "BSD-2-Clause" or index["repository"] != "https://github.com/eset/malware-ioc":
        raise ValueError("unexpected_source")
    if git_blob(LICENSE.read_bytes()) != index["license_git_blob"]:
        raise ValueError("license_pin")
    seen_sources, entries = set(), {}
    for item in index["sources"]:
        name = item["local"].removesuffix(".sha256")
        if name not in ALLOWED or name in seen_sources or item["local"] != f"{name}.sha256" or item["path"] != f"{name}/samples.sha256" or item["label"] != ALLOWED[name]:
            raise ValueError("source_not_reviewed")
        seen_sources.add(name)
        raw = (DATA / item["local"]).read_bytes()
        if len(raw) > 1024 * 1024 or git_blob(raw) != item["git_blob"]:
            raise ValueError("source_blob_pin")
        hashes = raw.decode("ascii").splitlines()
        if not hashes or len(hashes) != item["count"]:
            raise ValueError("source_count")
        for value in hashes:
            if not re.fullmatch(r"[a-fA-F0-9]{64}", value):
                raise ValueError("bad_digest")
            value = value.lower()
            if value in entries:
                raise ValueError("duplicate_digest")
            entries[value] = "ESET Research: " + ALLOWED[name]
    if seen_sources != set(ALLOWED):
        raise ValueError("source_missing")
    return entries

def generate(check=False):
    data = checked_rows()
    original = TARGET.read_text()
    before, mid = original.split(BEGIN)
    _, after = mid.split(END)
    # Prevent an ESET source from relabeling NCSC or EICAR.
    if any(h in before for h in data):
        raise ValueError("built_in_collision")
    generated = before + BEGIN + "".join(f'        seed.put("{h}","{label}");\n' for h, label in sorted(data.items())) + END + after
    if check and generated != original:
        raise ValueError("generated_source_stale")
    if not check:
        TARGET.write_text(generated)
    return len(data)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    print("Verified ESET research indicators:", generate(args.check))
