"""Portable staging and content checks; MakeAppx itself is tested on Windows CI."""
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

from dev import build_msix_preview as msix


class MSIXPreviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.payload = self.root / "payload"
        self.payload.mkdir()
        self.stage = self.root / "stage"
        self.template = self.root / "template"
        shutil.copytree(msix.TEMPLATE, self.template)
        for name in (*msix.REQUIRED, "_internal/runtime.dll", "worker/_internal/runtime.dll"):
            p = self.payload / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(("Synthetic " + name).encode())

    def stage_ok(self):
        msix.stage_payload(self.payload, self.stage, self.template)

    def test_exact_pilot_manifest_and_assets(self):
        msix.verify_template(self.template)

    def test_refuse_real_or_changed_identity(self):
        file = self.template / "AppxManifest.xml"
        file.write_text(file.read_text().replace("PakerSoft.AISecurity.Development", "PakerSoft.AISecurity"))
        with self.assertRaises(ValueError):
            self.stage_ok()

    def test_reject_added_capability(self):
        file = self.template / "AppxManifest.xml"
        file.write_text(file.read_text().replace("</Capabilities>", '<Capability Name="internetClient"/></Capabilities>'))
        with self.assertRaises(ValueError):
            self.stage_ok()

    def test_reject_added_extensions(self):
        file = self.template / "AppxManifest.xml"
        file.write_text(file.read_text().replace("</Application>", "<Extensions/></Application>"))
        with self.assertRaises(ValueError):
            self.stage_ok()

    def test_reject_wrong_logo_size(self):
        shutil.copyfile(self.template / "Assets/StoreLogo.png", self.template / "Assets/Square44x44Logo.png")
        with self.assertRaises(ValueError):
            self.stage_ok()

    def test_payload_and_worker_copied(self):
        self.stage_ok()
        for p in self.payload.rglob("*"):
            if p.is_file():
                self.assertEqual(p.read_bytes(), (self.stage / "App" / p.relative_to(self.payload)).read_bytes())

    def test_missing_worker(self):
        (self.payload / "worker/PakerSecurityWorker.exe").unlink()
        with self.assertRaises(ValueError):
            self.stage_ok()
        self.assertFalse(self.stage.exists())

    def test_missing_worker_runtime(self):
        (self.payload / "worker/_internal/runtime.dll").unlink()
        with self.assertRaises(ValueError):
            self.stage_ok()

    def test_reject_reparse(self):
        try:
            (self.payload / "link").symlink_to(self.payload / "LICENSE.txt")
        except OSError:
            self.skipTest("symlink not available")
        with self.assertRaises(ValueError):
            self.stage_ok()

    def simulated_msix(self, *, change=None, skip=None, extra=None):
        self.stage_ok()
        package = self.root / "sample.msix"
        with zipfile.ZipFile(package, "w") as z:
            for p in self.stage.rglob("*"):
                if not p.is_file():
                    continue
                name = p.relative_to(self.stage).as_posix()
                if name == skip:
                    continue
                z.writestr(name, b"tampered" if name == change else p.read_bytes())
            z.writestr("AppxBlockMap.xml", b"test metadata, not actual MakeAppx")
            z.writestr("[Content_Types].xml", b"test metadata, not actual MakeAppx")
            if extra:
                z.writestr(extra, b"unexpected")
        return package

    def test_expected_canonical_uri_name(self):
        path=self.payload/"_internal"/"GMT+1"
        path.write_bytes(b"synthetic timezone data")
        self.stage_ok()
        package=self.root/"encoded.msix"
        with zipfile.ZipFile(package,"w") as z:
            for p in self.stage.rglob("*"):
                if p.is_file():
                    name=p.relative_to(self.stage).as_posix().replace("GMT+1","GMT%2B1")
                    z.writestr(name,p.read_bytes())
            z.writestr("AppxBlockMap.xml",b"fixture")
            z.writestr("[Content_Types].xml",b"fixture")
        msix.verify_package(package,self.stage)
        with zipfile.ZipFile(package,"a") as z:
            z.writestr("App/_internal/GMT+1",b"synthetic timezone data")
        with self.assertRaises(ValueError):
            msix.verify_package(package,self.stage)

    def test_exact_content(self):
        msix.verify_package(self.simulated_msix(), self.stage)

    def test_reject_modified_inner_payload(self):
        package = self.simulated_msix(change="App/AI-Security-by-Paker.exe")
        with self.assertRaises(ValueError):
            msix.verify_package(package, self.stage)

    def test_reject_missing_payload(self):
        package = self.simulated_msix(skip="App/worker/PakerSecurityWorker.exe")
        with self.assertRaises(ValueError):
            msix.verify_package(package, self.stage)

    def test_reject_unexpected_signed_or_extra_member(self):
        package = self.simulated_msix(extra="AppxSignature.p7x")
        with self.assertRaises(ValueError):
            msix.verify_package(package, self.stage)

    def test_reject_unsafe_archive_path(self):
        package = self.simulated_msix(extra="../unexpected")
        with self.assertRaises(ValueError):
            msix.verify_package(package, self.stage)
