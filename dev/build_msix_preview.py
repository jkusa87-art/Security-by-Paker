"""Pack the already-smoke-tested PyInstaller payload as an unsigned MSIX pilot.

This development identity is intentionally NOT a Partner Center product.
Never sign, install, upload to Store, or activate distribution here.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "packaging" / "msix"
NAME = "AI-Security-by-Paker-0.25.1-beta.1-Windows-x64-UNSIGNED-MSIX-TEST-ONLY.msix"
NS = "http://schemas.microsoft.com/appx/manifest/foundation/windows10"
UAP = "http://schemas.microsoft.com/appx/manifest/uap/windows10"
RESCAP = "http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
IDENTITY = {
    "Name": "PakerSoft.AISecurity.Development",
    "Publisher": "CN=PakerSoft Development Test Only",
    "Version": "0.25.1.0",
    "ProcessorArchitecture": "x64",
}
LOGOS = {"Square44x44Logo.png": 44, "Square150x150Logo.png": 150, "StoreLogo.png": 50}
REQUIRED = ["AI-Security-by-Paker.exe", "worker/PakerSecurityWorker.exe",
            "LICENSE.txt", "NOTICE.md", "PRIVACY.md", "THIRD-PARTY-NOTICES.txt"]


def checked_files(root: Path) -> list[Path]:
    """Accept an exact regular-file hierarchy, not Windows junctions/links."""
    root = Path(root)
    if not root.is_dir():
        raise ValueError("Missing staging/payload directory")
    result, seen = [], set()

    def reject_link(p):
        s = p.lstat()
        if stat.S_ISLNK(s.st_mode) or getattr(s, "st_file_attributes", 0) & 0x400:
            raise ValueError("Reparse point or symlink refused")
        return s

    def walk(directory):
        if not stat.S_ISDIR(reject_link(directory).st_mode):
            raise ValueError("Not a regular staging directory")
        for p in sorted(directory.iterdir()):
            s = reject_link(p)
            relative = p.relative_to(root).as_posix()
            folded = relative.casefold()
            if folded in seen:
                raise ValueError("Case-insensitive path collision")
            seen.add(folded)
            if stat.S_ISDIR(s.st_mode):
                walk(p)
            elif stat.S_ISREG(s.st_mode):
                result.append(p)
            else:
                raise ValueError("Nonregular staging file refused")

    walk(root)
    return result


def verify_template(template: Path) -> None:
    root = ET.parse(template / "AppxManifest.xml").getroot()
    if root.tag != f"{{{NS}}}Package":
        raise ValueError("Unexpected manifest root")
    identity = root.findall(f"{{{NS}}}Identity")
    if len(identity) != 1 or identity[0].attrib != IDENTITY:
        raise ValueError("Unexpected package identity")
    caps = root.findall(f"{{{NS}}}Capabilities")
    if len(caps) != 1 or [(x.tag, x.attrib) for x in caps[0]] != [
        (f"{{{RESCAP}}}Capability", {"Name": "runFullTrust"})
    ]:
        raise ValueError("Unexpected capabilities")
    apps = root.findall(f"{{{NS}}}Applications")
    if len(apps) != 1 or len(apps[0]) != 1 or apps[0][0].tag != f"{{{NS}}}Application":
        raise ValueError("Unexpected application definitions")
    app = apps[0][0]
    if app.attrib != {"Id": "PakerSecurity", "Executable": r"App\AI-Security-by-Paker.exe",
                      "EntryPoint": "Windows.FullTrustApplication"}:
        raise ValueError("Unexpected application entry point")
    if any(x.tag.rsplit("}", 1)[-1] in {"Extensions", "Extension"} for x in root.iter()):
        raise ValueError("No auto-start, service, protocol or other extension expected")
    for filename, size in LOGOS.items():
        with (template / "Assets" / filename).open("rb") as f:
            header = f.read(24)
        if len(header) != 24 or header[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" or struct.unpack(">II", header[16:]) != (size, size):
            raise ValueError("Invalid logo dimensions or format")


def stage_payload(payload: Path, stage: Path, template: Path = TEMPLATE) -> None:
    """Copy only the regular files of the exact prior build to a fresh layout."""
    verify_template(template)
    # A Store package cannot install a system service, so that part stays out.
    files = [p for p in checked_files(payload) if p.relative_to(payload).parts[0] != "kontrola"]
    names = {p.relative_to(payload).as_posix() for p in files}
    if not set(REQUIRED) <= names:
        raise ValueError("Expected complete application and worker payload")
    if not any(n.startswith("_internal/") for n in names):
        raise ValueError("Application runtime dependencies missing")
    if not any(n.startswith("worker/_internal/") for n in names):
        raise ValueError("Worker runtime dependencies missing")
    assets = checked_files(template)
    if {p.relative_to(template).as_posix() for p in assets} != {
        "AppxManifest.xml", *(f"Assets/{x}" for x in LOGOS)
    }:
        raise ValueError("Unexpected packaging template files")
    stage.mkdir(exist_ok=False)
    for source, rel in [(p, Path("App") / p.relative_to(payload)) for p in files] + [
        (p, p.relative_to(template)) for p in assets
    ]:
        dst = stage / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, dst)


def digest(stream) -> str:
    h = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(chunk)
    return h.hexdigest()


def verify_package(package: Path, stage: Path) -> None:
    """Ensure MakeAppx packed exactly the tested payload and manifest."""
    expected = {}
    for p in checked_files(stage):
        with p.open("rb") as f:
            expected[p.relative_to(stage).as_posix()] = digest(f)
    generated = {"AppxBlockMap.xml", "[Content_Types].xml"}
    aliases={}
    for name in set(expected)|generated:
        for encoded in (name,quote(name,safe="/-._~")):
            if encoded in aliases and aliases[encoded]!=name:
                raise ValueError("Ambiguous MSIX part encoding")
            aliases[encoded]=name
    with zipfile.ZipFile(package) as z:
        observed = set()
        for item in z.infolist():
            raw = item.filename
            path = PurePosixPath(raw)
            if raw != path.as_posix() or path.is_absolute() or ".." in path.parts or "\\" in raw:
                raise ValueError("Unexpected archive path")
            name=aliases.get(raw)
            if name is None:
                raise ValueError("Unexpected package member (including signature): "+repr(raw[:240]))
            if name in observed:
                raise ValueError("Duplicate archive part")
            observed.add(name)
            if name in generated:
                continue
            with z.open(item) as f:
                if digest(f) != expected[name]:
                    raise ValueError("Package payload digest mismatch")
        if observed != set(expected) | generated:
            raise ValueError("Package payload or required MSIX metadata missing")


def official_makeappx() -> Path:
    root = Path(os.environ["ProgramFiles(x86)"]) / "Windows Kits" / "10" / "bin"
    candidates = []
    for p in root.glob("*/x64/makeappx.exe"):
        version = p.parent.parent.name
        if p.is_file() and re.fullmatch(r"\d+(?:\.\d+){3}", version):
            candidates.append((tuple(map(int, version.split("."))), p))
    if not candidates:
        raise RuntimeError("Windows SDK MakeAppx x64 missing")
    return max(candidates)[1]


def main() -> None:
    if os.name != "nt" or struct.calcsize("P") != 8:
        raise SystemExit("Windows x64 SDK required")
    target = ROOT / "dist" / "AI-Security-by-Paker"
    out = ROOT / "release-msix-preview"
    out.mkdir(exist_ok=False)
    package = out / NAME
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / "layout"
        stage_payload(target, stage)
        subprocess.run([str(official_makeappx()), "pack", "/d", str(stage), "/p",
                        str(package), "/o"], check=True, timeout=600)
        verify_package(package, stage)
    with package.open("rb") as f:
        checksum = digest(f)
    (out / "SHA256SUMS.txt").write_text(f"{checksum}  {NAME}\n", encoding="ascii")
    (out / "TEST-ONLY.txt").write_text(
        "UNSIGNED DEVELOPMENT MSIX. Test identity only, not a Store submission or installable production package. "
        "Do not change Windows trust settings. Production identity, signing/Store certification, "
        "package-installed runtime validation and data migration remain open.\n", encoding="ascii")
    print("MakeAppx validation and exact MSIX content comparison passed; unsigned test only")


if __name__ == "__main__":
    main()
