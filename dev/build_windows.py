"""Build and smoke-test the unsigned x64 Windows preview; no publishing or signing."""
from __future__ import annotations
import hashlib
import json
import importlib.metadata as md
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
VERSION="0.25.2-beta.1"

def run(*args,timeout=600,env=None):
    subprocess.run([str(x) for x in args],cwd=ROOT,check=True,timeout=timeout,env=env)

def notice_files(target):
    notices=target/"Third-party-licenses"
    notices.mkdir()
    # Bundle license/notice files present in the distribution metadata. Record exact
    # installed versions. This is not a substitute for a redistribution/legal audit.
    names=("pyinstaller","pyinstaller-hooks-contrib","cryptography","yara-python","cffi",
           "pycparser","altgraph","packaging","pefile","pywin32-ctypes","setuptools")
    records=[]
    for name in names:
        try: d=md.distribution(name)
        except md.PackageNotFoundError: continue
        records.append(f"{name}=={d.version}")
        for f in d.files or ():
            lower=str(f).lower()
            if ".dist-info/" not in lower or not any(x in lower for x in ("license","copying","notice","authors")):
                continue
            src=Path(d.locate_file(f))
            if src.is_file():
                dest=notices/name/Path(*f.parts[1:])
                dest.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(src,dest)
    base=Path(sys.base_prefix)
    for file in ("LICENSE.txt","LICENSE","tcl/tcl8.6/license.terms","tcl/tk8.6/license.terms"):
        p=base/file
        if p.is_file():
            d=notices/"Python-Tcl-Tk"/file
            d.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,d)
    (notices/"build-dependencies.txt").write_text("\n".join(records)+"\n",encoding="utf-8")
    (notices/"build-dependencies.json").write_text(json.dumps(
        {"scope":"Python build environment only; not a complete SBOM",
         "packages":[{"name":r.split("==")[0],"version":r.split("==")[1]} for r in records]},
         indent=2)+"\n",encoding="utf-8")
    for n in ("LICENSE.txt","NOTICE.md","THIRD-PARTY-NOTICES.txt","PRIVACY.md","README.md","README.en.md"):
        shutil.copyfile(ROOT/n,target/n)

def parental_setup(target):
    """The pinned Parental Control setup, built and tested in its own repository."""
    from shared import parental
    import urllib.request
    with urllib.request.urlopen(parental.SETUP_URL,timeout=120) as answer:
        data=answer.read(64*1024*1024)
    if hashlib.sha256(data).hexdigest()!=parental.SETUP_SHA256:
        raise SystemExit("Parental Control setup digest mismatch")
    folder=target/parental.SETUP_FOLDER;folder.mkdir()
    (folder/parental.SETUP_NAME).write_bytes(data)

def parental_smoke(candidate, release_dir):
    """The page's own client against the real service, then removal with the program."""
    import time
    from unittest.mock import patch
    from shared import parental
    def wait(check,seconds=60):
        end=time.monotonic()+seconds
        while time.monotonic()<end:
            try:
                if check():return
            except parental.ParentalError:pass
            time.sleep(.5)
        raise AssertionError("Parental Control did not reach the expected state")
    def remove():
        run(Path(parental.installed()).with_name("Odinstaluj.exe"),"/S",timeout=120)
        wait(lambda:parental.installed() is None)
        time.sleep(3)
    assert parental.installed() is None
    # 1. Switched on from the page of an installed program.
    bundled=release_dir/parental.SETUP_FOLDER/parental.SETUP_NAME
    broken=release_dir.parent/"changed.exe";broken.write_bytes(bundled.read_bytes()+b"x")
    with patch.object(parental,"setup_path",return_value=broken):
        assert not parental.install() and parental.installed() is None, "A changed setup was started"
    with patch.object(parental,"setup_path",return_value=bundled):
        assert parental.install(), "Parental Control was not installed"
    wait(lambda:parental.ask("HELLO")[2]==parental.SERVICE_VERSION)
    assert parental.ask("HELLO")[0]=="0"
    parental.ask("SETPIN","","2468")
    rows=[r.split("\t") for r in parental.ask("LIST","2468")]
    assert any(r[2]=="1" for r in rows), rows
    try:parental.ask("LIST","1111")
    except parental.ParentalError as error:assert error.code=="pin"
    else:raise AssertionError("A wrong PIN was accepted")
    child="paker-kid"
    run("net","user",child,"Pk!"+os.urandom(5).hex(),"/add")
    try:
        sid=next(r[0] for r in (x.split("\t") for x in parental.ask("LIST","2468")) if r[1].lower()==child)
        rules=parental.Rules.parse(parental.ask("GET","2468",sid))
        rules.on=True;rules.apps=[["cs2.exe",0]];rules.sites=["example.com"]
        parental.ask("SET","2468",sid,*rules.lines())
        assert parental.Rules.parse(parental.ask("GET","2468",sid))==rules
        info=parental.ask("INFO","2468",sid);assert info[0]=="1" and len(info)>=10, info
        parental.ask("ADD","2468",sid,"15");parental.ask("REPORT","2468",sid)
    finally:
        run("net","user",child,"/delete")
    remove()
    # 2. Only this part, chosen in the setup: its own shortcut, no scanner.
    run(candidate,"/S","/LANG=1045","/TYLKOKONTROLA",f"/D={release_dir.parent/'none'}",timeout=240)
    wait(lambda:parental.ask("HELLO"))
    assert not (release_dir.parent/"none").exists()
    remove()
    # 3. Both parts; the caller uninstalls the program and checks that it took this along.
    run(candidate,"/S","/LANG=1045","/KONTROLA",f"/D={release_dir}",timeout=240)
    wait(lambda:parental.ask("HELLO"))
    print("Parental Control: page client, pinned setup, single part and joint setup passed")

def clam_smoke(exe, env, verify_cli=False):
    # External dependency is test-only; never copied into the distribution.
    engine=os.environ.get("PAKER_CI_CLAMSCAN")
    if not engine:
        return
    run(exe,"--smoke-freshclam",Path(engine).resolve(strict=True),timeout=45,env=env)
    print("FreshClam official sibling probe passed (offline)")
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        database=base/"database"
        database.mkdir()
        marker=b"PAKER-HARMLESS-INTEGRATION-MARKER-932753"
        (database/"synthetic.ndb").write_text("Paker.CI.Harmless:0:*:"+marker.hex()+"\n",encoding="ascii")
        sample=base/"marker.txt"
        sample.write_bytes(marker)
        clean=base/"ordinary.txt"
        clean.write_text("ordinary synthetic document",encoding="ascii")
        run(exe,"--smoke-clam",Path(engine).resolve(strict=True),database,sample,clean,timeout=140,env=env)
        print("ClamAV integration: synthetic match and conservative incomplete non-match passed")
        if verify_cli:
            proc=subprocess.run([sys.executable,"-m","shared","--clamav",str(Path(engine).resolve(strict=True)),
                                 "--clamav-db",str(database),str(sample),str(clean)],
                                cwd=ROOT,env=env,capture_output=True,encoding="utf-8",timeout=140)
            payload=json.loads(proc.stdout)
            assert proc.returncode==1 and [r["state"] for r in payload["results"]]==["detected","incomplete"]
            assert payload["summary"]["limited_results"]==1 and payload["summary"]["execution_status"]=="incomplete"
            print("ClamAV explicit CLI database and scan coverage summary passed")

def nsis_payload(target):
    """Emit exact paths from the built, local unsigned payload. Never recurse
    over an installation directory when uninstalling."""
    def nsis(value):
        if any(c in value for c in '\r\n\0"'):
            raise ValueError("unsupported payload path")
        return value.replace("$","$$")
    files=sorted(p for p in target.rglob("*") if p.is_file())
    if not files or any(p.is_symlink() for p in target.rglob("*")):
        raise ValueError("invalid preview payload")
    install=[];preflight=[];uninstall=[];directories=set();last=None
    sep=chr(92)
    def win_path(path):
        return nsis(Path(path).as_posix().replace("/",sep))
    for p in files:
        rel=p.relative_to(target)
        parent=str(rel.parent)
        dest="$INSTDIR" if parent=="." else "$INSTDIR"+sep+win_path(parent)
        if dest!=last:
            install.extend([f'StrCpy $0 "{dest}"','ClearErrors',f'SetOutPath "{dest}"','IfErrors write_failed']);last=dest
        destination=f"$INSTDIR{sep}{win_path(rel)}"
        preflight.extend([f'StrCpy $0 "{destination}"','Call CheckWritable'])
        install.extend([f'StrCpy $0 "{destination}"','ClearErrors',f'File "{nsis(str(p.resolve()))}"','IfErrors write_failed'])
        uninstall.append(f'Delete "{destination}"')
        directories.update(str(d) for d in rel.parents if str(d)!=".")
    for d in sorted(directories,key=lambda d:(len(Path(d).parts),d),reverse=True):
        uninstall.append(f'RMDir "$INSTDIR{sep}{win_path(d)}"')
    for name,rows in (("payload-preflight.nsh",preflight),("payload-install.nsh",install),("payload-uninstall.nsh",uninstall)):
        (ROOT/"installer"/name).write_text("\n".join(rows)+"\n",encoding="utf-8-sig")
    return len(files)

def locked_install_smoke(setup, directory):
    """Simulate the customer's locked _bz2.pyd; no modification is allowed
    before rejecting an upgrade. Only runs inside the disposable CI install."""
    import ctypes
    from ctypes import wintypes
    kernel=ctypes.WinDLL("kernel32",use_last_error=True)
    create=kernel.CreateFileW
    create.argtypes=[wintypes.LPCWSTR,wintypes.DWORD,wintypes.DWORD,
                     wintypes.LPVOID,wintypes.DWORD,wintypes.DWORD,wintypes.HANDLE]
    create.restype=wintypes.HANDLE
    close=kernel.CloseHandle
    close.argtypes=[wintypes.HANDLE]
    close.restype=wintypes.BOOL
    target=directory/"_internal"/"_bz2.pyd"
    assert target.is_file(), "Expected the actual bundled _bz2.pyd"
    # Change an earlier-extracted known file in the CI fixture. Overwriting it
    # would expose a preflight that ran only after the installation started.
    earlier=directory/"README.md"
    original=earlier.read_bytes()
    earlier.write_bytes(original+b"\nCI BEFORE LOCKED UPDATE\n")
    def snapshot():
        return {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in directory.rglob("*") if p.is_file()}
    before=snapshot()
    # Read sharing only denies write access, just as a busy runtime can do.
    handle=create(str(target),0x80000000,1,None,3,0x80,None)
    if handle==ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        proc=subprocess.run([str(setup),"/S","/LANG=1045",f"/D={directory}"],
                            cwd=ROOT,timeout=180)
        assert proc.returncode==3, f"Locked install returned {proc.returncode}, expected 3"
    finally:
        close(handle)
    assert snapshot()==before, "Locked upgrade modified its installation directory"
    print("Locked _bz2.pyd upgrade rejected before modifying any installed file")
    # Also map the exact PE image as Windows does for loaded extensions,
    # without invoking its initialization or executing any code from it.
    load=kernel.LoadLibraryExW
    load.argtypes=[wintypes.LPCWSTR,wintypes.HANDLE,wintypes.DWORD]
    load.restype=wintypes.HMODULE
    free=kernel.FreeLibrary
    free.argtypes=[wintypes.HMODULE]
    free.restype=wintypes.BOOL
    module=load(str(target),None,1)  # DONT_RESOLVE_DLL_REFERENCES
    if not module:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        proc=subprocess.run([str(setup),"/S","/LANG=1033",f"/D={directory}"],
                            cwd=ROOT,timeout=180)
        assert proc.returncode==3, f"Mapped extension update returned {proc.returncode}, expected 3"
    finally:
        if not free(module):
            raise ctypes.WinError(ctypes.get_last_error())
    assert snapshot()==before, "Mapped extension upgrade modified the installation"
    print("Mapped _bz2.pyd upgrade rejected before modifying any installed file")
    # Keep a read-sharing lock during the beginning of a new install, then
    # release it: setup should wait for the transient lock without user input.
    import time
    handle=create(str(target),0x80000000,1,None,3,0x80,None)
    if handle==ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        proc=subprocess.Popen([str(setup),"/S","/LANG=1033",f"/D={directory}"],cwd=ROOT)
        time.sleep(1.0)
    finally:
        close(handle)
    with proc:
        try:code=proc.wait(timeout=180)
        except subprocess.TimeoutExpired:
            proc.kill();proc.wait();raise
        assert code==0, f"Transient lock update returned {code}"
    assert earlier.read_bytes()==original
    print("Upgrade succeeded with a transient _bz2.pyd lock released during setup")
    return original



# Kept separate from the preview identity; the Manager resolves PakerSecurity.
# Neither this function nor the build publishes or signs artifacts.
PREVIEW_KEY = r"Software\Microsoft\Windows\CurrentVersion\Uninstall\PakerSecurityPreviewNSIS"
RELEASE_KEY = r"Software\Microsoft\Windows\CurrentVersion\Uninstall\PakerSecurity"


def registry_install(key):
    import winreg
    try:
        handle = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key)
    except FileNotFoundError:
        return None
    with handle:
        return {name: winreg.QueryValueEx(handle, name)[0] for name in
                ("DisplayName", "DisplayVersion", "InstallLocation", "UninstallString")}


def assert_registered(key, directory, suffix):
    data = registry_install(key)
    assert data is not None, f"Missing registration: {key}"
    assert data["DisplayName"].endswith(suffix)
    assert data["DisplayVersion"] == VERSION
    assert Path(data["InstallLocation"]) == directory
    assert data["UninstallString"] == f'"{directory / "Uninstall.exe"}"'


def await_uninstalled(key, directory, sentinel, seconds=10):
    import time
    start = time.monotonic()
    while time.monotonic() - start < seconds:
        if not (directory / "AI-Security-by-Paker.exe").exists() and not (directory / "Uninstall.exe").exists() and registry_install(key) is None:
            break
        time.sleep(.2)
    print(f"Uninstall finished or gave up after {time.monotonic() - start:.1f} s", flush=True)
    assert not (directory / "AI-Security-by-Paker.exe").exists()
    assert not (directory / "Uninstall.exe").exists()
    assert registry_install(key) is None, "Uninstall registration remained"
    assert sentinel.read_text() == "harmless", "Uninstall removed unknown file"


def assert_unsigned_candidate(candidate):
    """Use the hosted runner's PowerShell Core module path, not Windows PowerShell 5.1.

    Never treat an unavailable provider or a PowerShell command error as unsigned.
    """
    shell = shutil.which("pwsh")
    if not shell:
        raise RuntimeError("PowerShell Core is required for Authenticode validation")
    env = os.environ.copy(); env["PAKER_CANDIDATE_PATH"] = str(candidate)
    run(shell, "-NoProfile", "-NonInteractive", "-Command",
        "$ErrorActionPreference = 'Stop'; Import-Module Microsoft.PowerShell.Security -ErrorAction Stop; "
        "$signature = Get-AuthenticodeSignature -LiteralPath $env:PAKER_CANDIDATE_PATH -ErrorAction Stop; "
        "if ($null -eq $signature -or $signature.Status -ne 'NotSigned') { exit 1 }; "
        "Write-Output 'Verified unsigned CI candidate'",
        timeout=30, env=env)


def candidate_identity_smoke(makensis, preview):
    """Compile an UNSIGNED production-identity candidate on disposable hosted CI.

    Cross-channel installation must refuse before any file write. Uninstall
    registrations must remain independent. This is not a signing/release step.
    """
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted":
        raise RuntimeError("Production-identity test requires disposable GitHub-hosted CI")
    assert registry_install(PREVIEW_KEY) is None and registry_install(RELEASE_KEY) is None, "Unexpected prior registration"
    out = ROOT / "release-candidate"
    out.mkdir(exist_ok=False)
    run(makensis, "/DPAKER_RELEASE_CANDIDATE", ROOT / "installer/preview.nsi", timeout=600)
    candidate = out / f"AI-Security-by-Paker-{VERSION}-Windows-x64-UNSIGNED-release-candidate.exe"
    assert candidate.is_file()
    # Check that compilation never performed signing, even if a signer is available.
    assert_unsigned_candidate(candidate)
    with tempfile.TemporaryDirectory() as tmp:
        preview_dir = Path(tmp) / "preview"
        release_dir = Path(tmp) / "candidate"
        run(preview, "/S", "/LANG=1033", f"/D={preview_dir}", timeout=180)
        assert_registered(PREVIEW_KEY, preview_dir, " (Preview)")
        run(candidate, "/S", "/LANG=1045", f"/D={release_dir}", timeout=180)
        assert_registered(RELEASE_KEY, release_dir, " (Beta)")
        assert_registered(PREVIEW_KEY, preview_dir, " (Preview)")
        # Try both directions against real installed payloads; compare every
        # file hash as well as both registrations before and after the rejection.
        def snapshot(directory):
            return {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in directory.rglob("*") if p.is_file()}
        p_before, r_before = snapshot(preview_dir), snapshot(release_dir)
        for setup, target in ((preview, release_dir), (candidate, preview_dir)):
            result = subprocess.run([str(setup), "/S", "/LANG=1045", f"/D={target}"], cwd=ROOT, timeout=180)
            assert result.returncode == 2, f"Cross-channel install returned {result.returncode}"
        assert snapshot(preview_dir) == p_before and snapshot(release_dir) == r_before
        assert_registered(PREVIEW_KEY, preview_dir, " (Preview)")
        assert_registered(RELEASE_KEY, release_dir, " (Beta)")
        env = os.environ.copy(); env["APPDATA"] = tmp; env["LOCALAPPDATA"] = tmp
        run(release_dir / "AI-Security-by-Paker.exe", "--smoke-test", timeout=75, env=env)
        clam_smoke(release_dir / "AI-Security-by-Paker.exe", env)
        original = locked_install_smoke(candidate, release_dir)
        run(candidate, "/S", "/LANG=1033", f"/D={release_dir}", timeout=180)
        assert (release_dir / "README.md").read_bytes() == original
        assert_registered(RELEASE_KEY, release_dir, " (Beta)")
        assert snapshot(preview_dir) == p_before
        preview_note = preview_dir / "user-note.txt"; preview_note.write_text("harmless")
        release_note = release_dir / "user-note.txt"; release_note.write_text("harmless")
        # The scam site rule is switched on for real, then the uninstaller must remove it.
        from shared import site_guard
        assert site_guard.state() == "off", site_guard.state()
        assert site_guard.switch(True) is None and site_guard.state() == "on", "Site blocking did not start"
        parental_smoke(candidate, release_dir)
        run(release_dir / "Uninstall.exe", "/S", timeout=150)
        # NSIS continues from a temporary copy, so the rule is checked once it has finished.
        # Removing the rule starts PowerShell first, which takes longer than deleting the files.
        await_uninstalled(RELEASE_KEY, release_dir, release_note, seconds=120)
        assert site_guard.state() == "off", "Uninstall left the site blocking rule"
        from shared import parental
        import time
        # Its uninstaller stops the service and finishes from a temporary copy of its own.
        for _ in range(120):
            if parental.installed() is None: break
            time.sleep(.5)
        assert parental.installed() is None, "Uninstall left the parental part"
        time.sleep(3)
        try: parental.ask("HELLO")
        except parental.ParentalError as error: assert error.code == "offline"
        else: raise AssertionError("The parental service still answers")
        assert_registered(PREVIEW_KEY, preview_dir, " (Preview)")
        assert (preview_dir / "AI-Security-by-Paker.exe").is_file()
        run(preview_dir / "Uninstall.exe", "/S", timeout=150)
        await_uninstalled(PREVIEW_KEY, preview_dir, preview_note)
    (out / "SHA256SUMS.txt").write_text(f"{hashlib.sha256(candidate.read_bytes()).hexdigest()}  {candidate.name}\n", encoding="ascii")
    (out / "TEST-ONLY.txt").write_text("UNSIGNED. CI identity validation only. Not a published release. Do not distribute or bypass security warnings.\n", encoding="utf-8")
    print("NSIS production identity: independent registry, cross-channel refusal, locked/same-candidate upgrade and non-destructive uninstall passed")

def main():
    if os.name!="nt" or sys.maxsize<2**32 or len(sys.argv)!=2:
        raise SystemExit("Windows x64 and a source ZIP path are required")
    archive=Path(sys.argv[1]).resolve(strict=True)
    dist=ROOT/"dist"
    target=dist/"AI-Security-by-Paker"
    if target.exists() or (dist/"PakerSecurityWorker").exists():
        raise SystemExit("Use a fresh build directory")
    common=(sys.executable,"-m","PyInstaller","--noconfirm","--clean","--onedir","--noupx","--paths",ROOT,"--distpath",dist)
    run(*common,"--windowed","--name","AI-Security-by-Paker","--icon",ROOT/"shared/assets/security.ico","--add-data","shared/assets/security-48.png:shared/assets","--add-data","shared/assets/bar:shared/assets/bar","--add-data","shared/assets/ads:shared/assets/ads","--add-data","shared/models:shared/models","dev/frozen_app.py")
    run(*common,"--console","--name","PakerSecurityWorker","dev/frozen_worker.py")
    shutil.move(str(dist/"PakerSecurityWorker"),str(target/"worker"))
    notice_files(target)
    shutil.copyfile(archive,target/archive.name)
    parental_setup(target)
    exe=target/"AI-Security-by-Paker.exe"
    with tempfile.TemporaryDirectory() as tmp:
        env=os.environ.copy()
        env["APPDATA"]=tmp
        env["LOCALAPPDATA"]=tmp
        run(exe,"--smoke-test",timeout=75,env=env)
        clam_smoke(exe,env,verify_cli=True)
    makensis=Path(os.environ["ProgramFiles(x86)"])/"NSIS"/"makensis.exe"
    if not makensis.is_file():
        fallback=shutil.which("makensis")
        if not fallback:raise SystemExit("NSIS compiler unavailable")
        makensis=Path(fallback)
    (ROOT/"release-preview").mkdir(exist_ok=True)
    print("NSIS manifest payload files:",nsis_payload(target))
    run(makensis,ROOT/"installer/preview.nsi",timeout=600)
    out=ROOT/"release-preview"
    setup=out/f"AI-Security-by-Paker-{VERSION}-Windows-x64-UNSIGNED-test-setup.exe"
    if not setup.is_file():raise SystemExit("Expected setup missing")
    # Test installation and uninstallation in an isolated CI-selected directory.
    # This applies only to CI's disposable temporary directory, never a user system.
    if os.environ.get("GITHUB_ACTIONS")=="true":
        with tempfile.TemporaryDirectory() as tmp:
            directory=Path(tmp)/"installed"
            run(setup,"/S","/LANG=1045",f"/D={directory}",timeout=180)
            env=os.environ.copy();env["APPDATA"]=tmp;env["LOCALAPPDATA"]=tmp
            run(directory/"AI-Security-by-Paker.exe","--smoke-test",timeout=75,env=env)
            clam_smoke(directory/"AI-Security-by-Paker.exe",env)
            # Same-channel overwrite (same candidate) and preservation of an
            # unknown file across uninstall, not a production upgrade claim.
            sentinel=directory/"user-note.txt";sentinel.write_text("harmless")
            original_readme=locked_install_smoke(setup,directory)
            run(setup,"/S","/LANG=1033",f"/D={directory}",timeout=180)
            assert (directory/"README.md").read_bytes()==original_readme
            print("Upgrade succeeded after releasing the locked library")
            run(directory/"AI-Security-by-Paker.exe","--smoke-test",timeout=75,env=env)
            run(directory/"Uninstall.exe","/S",timeout=150)
            import time
            for _ in range(50):
                if not (directory/"AI-Security-by-Paker.exe").exists() and not (directory/"Uninstall.exe").exists():break
                time.sleep(.2)
            if (directory/"AI-Security-by-Paker.exe").exists() or (directory/"Uninstall.exe").exists() or sentinel.read_text()!="harmless":
                raise SystemExit("Uninstall incomplete or removed unknown file")
            print("NSIS preview install, same-channel reinstall and non-destructive uninstall passed")
    if os.environ.get("GITHUB_ACTIONS")=="true":
        candidate_identity_smoke(makensis, setup)
    digest=hashlib.sha256(setup.read_bytes()).hexdigest()
    (out/"SHA256SUMS.txt").write_text(f"{digest}  {setup.name}\n",encoding="ascii")
    (out/"TEST-ONLY.txt").write_text("UNSIGNED DEVELOPMENT PREVIEW. Not stable, not for automatic distribution. Keep existing antivirus. Do not bypass security warnings.\n",encoding="utf-8")
    print("Windows unsigned test setup built; smoke test passed")
if __name__=="__main__":
    main()
