"""Offline regression tests for default engine provisioning."""
import hashlib
import io
import os
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch
import zipfile

from shared import managed_engine as me


class PackageTests(unittest.TestCase):
    def archive(self, files=None):
        output=io.BytesIO()
        with zipfile.ZipFile(output,"w") as z:
            for filename,content in (files if files is not None else {
                    "clamav/clamscan.exe":b"synthetic executable fixture",
                    "clamav/freshclam.exe":b"synthetic updater fixture",
                    "clamav/engine.dll":b"synthetic library fixture"}).items():
                z.writestr(filename,content)
        return output.getvalue()

    def install(self, root, data):
        def fake_download(path,stop):
            path.write_bytes(data)
        with patch.object(me,"SHA256",hashlib.sha256(data).hexdigest()),patch.object(me,"download",side_effect=fake_download):
            path=me.provision(root,True)
            self.assertEqual(me.provision(root,False),path)
            return path

    def test_no_consent_no_download(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(me,"download") as download:
            self.assertIsNone(me.provision(Path(tmp),False))
            download.assert_not_called()

    def test_correct_pinned_archive_can_be_reused_offline(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=self.install(Path(tmp),self.archive())
            self.assertEqual(p.name,"clamscan.exe")
            self.assertTrue(p.is_file())

    def test_extract_only_verified_runtime(self):
        data=self.archive({"clamav/clamscan.exe":b"x","clamav/freshclam.exe":b"x",
                           "clamav/engine.dll":b"x","clamav/debug.pdb":b"debug",
                           "docs/readme.txt":b"documentation"})
        with tempfile.TemporaryDirectory() as tmp:
            p=self.install(Path(tmp),data)
            self.assertTrue(p.with_name("engine.dll").is_file())
            self.assertFalse(p.with_name("debug.pdb").exists())
            self.assertTrue((p.parent.parent/"docs"/"readme.txt").is_file())

    def test_wrong_digest_no_cache_published(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(me,"download",side_effect=lambda p,s:p.write_bytes(self.archive())):
            with self.assertRaisesRegex(ValueError,"archive_digest"):
                me.provision(Path(tmp),True)
            self.assertEqual(list(Path(tmp).iterdir()),[])

    def test_tampering_and_unexpected_dll_refused_without_replacement(self):
        data=self.archive()
        for change in ("modified","extra","missing"):
            with self.subTest(change=change),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);p=self.install(root,data)
                if change=="modified":p.write_bytes(b"tampered")
                elif change=="extra":(p.parent/"unexpected.dll").write_bytes(b"not trusted")
                else:(p.parent/"engine.dll").unlink()
                with patch.object(me,"SHA256",hashlib.sha256(data).hexdigest()),patch.object(me,"download") as download:
                    with self.assertRaises(ValueError):
                        me.provision(root,True)
                    download.assert_not_called()

    def test_windows_unsafe_layout(self):
        for name in ("../escape","/absolute","x:stream","nested/CON.txt","foo./a","case/DLL.dll"):
            files={"clamscan.exe":b"x","freshclam.exe":b"x","case/dll.dll":b"x",name:b"x"}
            with self.subTest(name=name),zipfile.ZipFile(io.BytesIO(self.archive(files))) as z:
                with self.assertRaises(ValueError):me.manifest(z)

    def test_raw_backslash_and_nul_not_hidden_by_zipfile_normalization(self):
        clean=self.archive({"clamscan.exe":b"x","freshclam.exe":b"x","a/b":b"x"})
        for raw in (b"a\\b",b"a\0b"):
            # Patch the name bytes in local and central headers, avoiding the
            # platform-specific ZipInfo writer normalization.
            with self.subTest(raw=raw),zipfile.ZipFile(io.BytesIO(clean.replace(b"a/b",raw))) as z:
                with self.assertRaises(ValueError):me.manifest(z)

    def test_cancel_no_download(self):
        event=threading.Event();event.set()
        with tempfile.TemporaryDirectory() as tmp,patch.object(me,"download") as download:
            with self.assertRaises(InterruptedError):me.provision(Path(tmp),True,event)
            download.assert_not_called()

    def test_redirect_is_restricted(self):
        self.assertTrue(me.safe_url(me.URL))
        self.assertTrue(me.safe_url("https://release-assets.githubusercontent.com/asset?token=temporary"))
        for url in ("http://github.com/x","https://github.com.evil.example/a","https://evil@github.com/x",
                    "https://github.com:443/x","https://example.org/a","file:///tmp/a"):
            self.assertFalse(me.safe_url(url))

    def test_actual_official_archive_if_ci_fixture_available(self):
        fixture=os.environ.get("PAKER_CI_CLAM_ARCHIVE")
        if not fixture:self.skipTest("official Windows ZIP is tested in Windows CI")
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            with patch.object(me,"download",side_effect=lambda p,s:shutil.copyfile(fixture,p)):
                path=me.provision(root,True)
                self.assertEqual(me.provision(root,False),path)
                self.assertTrue(path.with_name("freshclam.exe").is_file())
                if os.name=="nt":
                    from shared.clam_update import update_database
                    from shared.scanner import ClamAV
                    self.assertEqual(update_database(path,probe=True,timeout=30).state,"probe_ok")
                    database=root/"synthetic-db";database.mkdir()
                    marker=b"PAKER-HARMLESS-INTEGRATION-MARKER-932753"
                    (database/"synthetic.ndb").write_text("Paker.CI.Harmless:0:*:"+marker.hex()+"\n",encoding="ascii")
                    sample=root/"marker.txt";sample.write_bytes(marker)
                    evidence=ClamAV(path,database=database,timeout=60).scan(sample)
                    if evidence.state!="detected" and os.environ.get("PAKER_CI_CLAMSCAN"):
                        original=ClamAV(Path(os.environ["PAKER_CI_CLAMSCAN"]),database=database,timeout=60).scan(sample)
                        self.fail(f"Provisioned: {evidence!r}; unmodified fixture: {original!r}")
                    self.assertEqual(evidence.state,"detected",repr(evidence))
