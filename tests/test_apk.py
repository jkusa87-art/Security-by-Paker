import os
import stat
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path
from unittest.mock import patch
from shared.apk import inspect_apk

class ApkTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=Path(self.tmp.name)/"test.apk"
    def tearDown(self): self.tmp.cleanup()
    def write(self,entries):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore",UserWarning)
            with zipfile.ZipFile(self.path,"w") as z:
                for k,v in entries:z.writestr(k,v)
    def test_normal_metadata_not_signature(self):
        self.write([("AndroidManifest.xml",b"fixture"),("classes.dex",b"fixture"),("META-INF/X.RSA",b"not a signature")])
        r=inspect_apk(self.path)
        self.assertEqual(r["status"],"unknown")
        self.assertTrue(r["manifest_entry_present"])
        self.assertEqual(r["dex_entries"],1)
        self.assertEqual(r["legacy_signature_entries"],1)
        self.assertEqual(r["signature_status"],"unverified")
        self.assertFalse(r["extracted"])
    def test_missing_manifest(self):
        self.write([("classes.dex",b"fixture")])
        self.assertIn("manifest_missing",inspect_apk(self.path)["flags"])
    def test_traversal_duplicates(self):
        self.write([("AndroidManifest.xml",b"x"),("../x",b"x"),("file",b"x"),("file",b"x"),("FILE",b"x")])
        flags=inspect_apk(self.path)["flags"]
        for flag in ("unsafe_entry_path","duplicate_entry","case_collision"):self.assertIn(flag,flags)
    def test_symlink_entry(self):
        e=zipfile.ZipInfo("link")
        e.create_system=3;e.external_attr=(stat.S_IFLNK|0o777)<<16
        self.write([("AndroidManifest.xml",b"x"),(e,b"elsewhere")])
        self.assertIn("symlink_entry",inspect_apk(self.path)["flags"])
    def test_bad_zip(self):
        self.path.write_bytes(b"not an apk")
        with self.assertRaises(ValueError):inspect_apk(self.path)
    def test_entry_limit_before_open(self):
        self.write([("AndroidManifest.xml",b"x"),("a",b"b")])
        with patch("shared.apk.MAX_ENTRIES",1),patch("shared.apk.zipfile.ZipFile",side_effect=AssertionError):
            with self.assertRaises(ValueError):inspect_apk(self.path)
    def test_never_extracts(self):
        self.write([("AndroidManifest.xml",b"x")])
        with patch("zipfile.ZipFile.open",side_effect=AssertionError),patch("socket.socket",side_effect=AssertionError):
            self.assertFalse(inspect_apk(self.path)["network_used"])
    def test_trailing_bytes_refused(self):
        self.write([("AndroidManifest.xml",b"x")])
        with self.path.open("ab") as f:f.write(b"more")
        with self.assertRaises(ValueError):inspect_apk(self.path)
