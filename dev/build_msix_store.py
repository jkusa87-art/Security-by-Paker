"""Build a Store submission candidate, never install/sign/publish it."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET

if __package__:
    from . import build_msix_preview as preview
else:
    import build_msix_preview as preview

APP = "Ochrona AI by Paker"
FIELDS = {"product_name", "name", "publisher", "publisher_display_name", "version"}
FIXTURE = {
    "product_name": APP, "name": "PakerSoft.AISecurity.CIFixture",
    "publisher": "CN=00000000-0000-0000-0000-000000000001",
    "publisher_display_name": "CI fixture only", "version": "1.0.0.0",
}


def validate_identity(data: dict, *, fixture=False) -> dict:
    if (not isinstance(data, dict) or set(data) != FIELDS
            or any(not isinstance(v, str) or not v.strip() or v != v.strip()
                   or any(ord(c) < 32 for c in v) for v in data.values())):
        raise ValueError("Provide the five exact Partner Center identity fields")
    if data["product_name"] != APP:
        raise ValueError("Product must be the reserved Ochrona AI by Paker app")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{2,49}", data["name"]):
        raise ValueError("Invalid package identity name")
    if not re.fullmatch(r"CN=[0-9A-Fa-f]{8}(?:-[0-9A-Fa-f]{4}){3}-[0-9A-Fa-f]{12}", data["publisher"]):
        raise ValueError("Expected the Partner Center Publisher CN GUID, not a test or unsigned identity")
    version = data["version"]
    if not re.fullmatch(r"(?:0|[1-9][0-9]{0,4})(?:\.(?:0|[1-9][0-9]{0,4})){3}", version):
        raise ValueError("Invalid Store package version")
    parts = [int(x) for x in version.split(".")]
    if not 1 <= parts[0] <= 65535 or max(parts) > 65535 or parts[3] != 0:
        raise ValueError("Store version needs positive major, uint16 parts and zero fourth component")
    if len(data["publisher_display_name"]) > 256:
        raise ValueError("Publisher display name too long")
    if fixture:
        if data != FIXTURE:
            raise ValueError("Only the exact CI fixture is supported in fixture mode")
    elif (data["name"].casefold() in {preview.IDENTITY["Name"].casefold(), FIXTURE["name"].casefold()}
          or data["publisher"].casefold() == FIXTURE["publisher"].casefold()
          or data["publisher_display_name"].casefold() == FIXTURE["publisher_display_name"].casefold()):
        raise ValueError("Development / CI identity cannot be used for a submission")
    return dict(data)


def stage_store(payload: Path, stage: Path, data: dict, *, fixture=False) -> None:
    data = validate_identity(data, fixture=fixture)
    # Reuse the hardened preview staging and original capability allowlist.
    preview.stage_payload(payload, stage)
    manifest = stage / "AppxManifest.xml"
    tree = ET.parse(manifest)
    root = tree.getroot()
    ns = {"p": preview.NS, "uap": preview.UAP}
    identity = root.find("p:Identity", ns)
    identity.set("Name", data["name"])
    identity.set("Publisher", data["publisher"])
    identity.set("Version", data["version"])
    props = root.find("p:Properties", ns)
    props.find("p:DisplayName", ns).text = APP
    props.find("p:PublisherDisplayName", ns).text = data["publisher_display_name"]
    root.find("p:Resources/p:Resource", ns).set("Language", "pl-pl")
    visual = root.find("p:Applications/p:Application/uap:VisualElements", ns)
    visual.set("DisplayName", APP)
    visual.set("Description", "Lokalny skaner bezpieczeństwa - wersja beta, nie zastępuje antywirusa")
    if fixture:
        props.find("p:DisplayName", ns).text = "Paker CI fixture - not for Store"
        visual.set("DisplayName", "Paker CI fixture - not for Store")
    # Keep the namespace prefix used by IgnorableNamespaces.
    for prefix, uri in (("", preview.NS), ("uap", preview.UAP), ("rescap", preview.RESCAP)):
        ET.register_namespace(prefix, uri)
    tree.write(manifest, encoding="utf-8", xml_declaration=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--identity-file", type=Path, help="Exact non-secret values from this app's Product identity page")
    group.add_argument("--ci-fixture", action="store_true", help="MakeAppx validation only; temporary output")
    args = parser.parse_args()
    if args.ci_fixture:
        data = FIXTURE
    else:
        if args.identity_file.stat().st_size > 8192:
            raise ValueError("Identity file too large")
        data = json.loads(args.identity_file.read_text(encoding="utf-8-sig"))
    data = validate_identity(data, fixture=args.ci_fixture)
    if os.name != "nt" or struct.calcsize("P") != 8:
        raise SystemExit("Windows x64 SDK required")
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        stage = base / "layout"
        package = base / "Store-submission-unsigned.msix"
        stage_store(preview.ROOT / "dist" / "AI-Security-by-Paker", stage, data, fixture=args.ci_fixture)
        subprocess.run([str(preview.official_makeappx()), "pack", "/d", str(stage),
                        "/p", str(package), "/o"], check=True, timeout=600)
        preview.verify_package(package, stage)
        if not args.ci_fixture:
            # The private candidate is NOT an installable or distributable release.
            import shutil
            out = preview.ROOT / "release-msix-store-submission"
            out.mkdir(exist_ok=False)
            dest = out / package.name
            shutil.copyfile(package, dest)
            with dest.open("rb") as f:
                checksum = preview.digest(f)
            (out / "SHA256SUMS.txt").write_text(f"{checksum}  {dest.name}\n", encoding="ascii")
            (out / "SUBMISSION-ONLY.txt").write_text(
                "Unsigned MSIX intended solely for Partner Center submission; not a public release. "
                "Check the actual product identity and version in Partner Center before upload. "
                "Store certification, signature and installed-runtime validation remain mandatory.\n",
                encoding="ascii")
    print("MakeAppx and exact staged content verification passed; no signing or publication")


if __name__ == "__main__":
    main()
