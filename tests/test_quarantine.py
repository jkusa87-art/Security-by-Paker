import hashlib
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from shared import quarantine as q
from shared.scanner import Result, scan_file


class QuarantineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.source = self.root / "zażółć faktura.pdf.exe"
        self.data = b"MZ harmless" + bytes(range(256)) * 9000
        self.source.write_bytes(self.data)
        os.utime(self.source, (1_700_000_000, 1_700_000_000))
        self.store = q.Quarantine(self.root / "store")
        self.result = scan_file(self.source)

    def tearDown(self):
        self.tmp.cleanup()

    def stored(self):
        return list((self.root / "store").glob("*"))

    def test_round_trip(self):
        self.assertEqual(self.result.state, "review")
        item = self.store.add(self.result, "reason")
        self.assertFalse(self.source.exists())
        self.assertEqual([i.id for i in self.store.items()], [item.id])
        self.assertEqual(self.store.items()[0].name, "zażółć faktura.pdf.exe")
        self.assertNotIn(self.data[:64], self.stored()[0].read_bytes())
        self.assertEqual(self.store.restore(item.id), self.source)
        self.assertEqual(self.source.read_bytes(), self.data)
        self.assertEqual(int(self.source.stat().st_mtime), 1_700_000_000)
        self.assertEqual(self.store.items(), [])

    def test_empty_file(self):
        self.source.write_bytes(b"")
        item = self.store.add(scan_file(self.source))
        self.store.restore(item.id)
        self.assertEqual(self.source.read_bytes(), b"")

    def test_changed_source_is_kept_and_no_copy_left(self):
        self.source.write_bytes(b"different")
        with self.assertRaisesRegex(q.QuarantineError, "changed"):
            self.store.add(self.result)
        self.assertEqual(self.source.read_bytes(), b"different")
        self.assertEqual(self.stored(), [])

    def test_failed_removal_keeps_source_only(self):
        name = "_delete_open" if os.name == "nt" else None
        target = patch.object(q, name, side_effect=PermissionError()) if name else patch.object(Path, "unlink", autospec=True, side_effect=self._no_unlink)
        with target:
            with self.assertRaisesRegex(q.QuarantineError, "access"):
                self.store.add(self.result)
        self.assertEqual(self.source.read_bytes(), self.data)
        self.assertEqual(self.stored(), [])

    def _no_unlink(self, path, missing_ok=False):
        if path == self.source:
            raise PermissionError()
        os.unlink(path)

    def test_restore_never_overwrites_and_accepts_other_place(self):
        item = self.store.add(self.result)
        self.source.write_bytes(b"new user file")
        with self.assertRaisesRegex(q.QuarantineError, "destination_exists"):
            self.store.restore(item.id)
        self.assertEqual(self.source.read_bytes(), b"new user file")
        other = self.root / "other.bin"
        self.store.restore(item.id, other)
        self.assertEqual(hashlib.sha256(other.read_bytes()).hexdigest(), self.result.sha256)

    def test_missing_folder(self):
        folder = self.root / "gone"
        folder.mkdir()
        sample = folder / "a.pdf.exe"
        sample.write_bytes(b"x" * 100)
        item = self.store.add(scan_file(sample))
        folder.rmdir()
        with self.assertRaisesRegex(q.QuarantineError, "destination_missing"):
            self.store.restore(item.id)
        self.assertEqual(len(self.store.items()), 1)

    def test_damaged_copy_is_not_restored(self):
        item = self.store.add(self.result)
        path = self.stored()[0]
        raw = bytearray(path.read_bytes())
        raw[-1] ^= 1
        path.write_bytes(raw)
        with self.assertRaisesRegex(q.QuarantineError, "damaged"):
            self.store.restore(item.id)
        self.assertFalse(self.source.exists())
        self.assertTrue(path.exists())

    def test_delete_and_foreign_ids(self):
        item = self.store.add(self.result)
        for bad in ("../x", "", "a" * 31, None):
            with self.assertRaises(q.QuarantineError):
                self.store.delete(bad)
        (self.root / "store" / ("f" * 32 + ".pakerq")).write_bytes(b"junk")
        self.assertEqual(len(self.store.items()), 1)
        self.store.delete(item.id)
        self.assertEqual(self.store.items(), [])

    def test_only_flagged_results_and_never_system_files(self):
        self.assertFalse(q.eligible(Result("x", "unknown", 1, "0" * 64)))
        with self.assertRaisesRegex(q.QuarantineError, "invalid_result"):
            self.store.add(Result(str(self.source), "no_detections", 1, "0" * 64))
        if os.name == "nt":
            self.assertTrue(q.system_location(Path(os.environ["SystemRoot"]) / "System32" / "x.dll"))
        else:
            self.assertTrue(q.system_location("/usr/bin/env"))
        self.assertFalse(q.system_location(self.source))

    def test_hard_link_refused(self):
        os.link(self.source, self.root / "second")
        with self.assertRaisesRegex(q.QuarantineError, "linked"):
            self.store.add(scan_file(self.source))
        self.assertTrue(self.source.exists())

    @unittest.skipUnless(os.name == "nt", "Windows handles")
    def test_read_only_file_and_internet_mark(self):
        with open(str(self.source) + ":Zone.Identifier", "w") as f:
            f.write("[ZoneTransfer]\nZoneId=3\n")
        os.chmod(self.source, 0o444)
        item = self.store.add(scan_file(self.source))
        self.assertFalse(self.source.exists())
        self.store.restore(item.id)
        with open(str(self.source) + ":Zone.Identifier") as f:
            self.assertIn("ZoneId=3", f.read())

    @unittest.skipUnless(os.name == "nt", "Windows sharing")
    def test_open_file_is_reported_and_kept(self):
        with self.source.open("r+b"):
            with self.assertRaisesRegex(q.QuarantineError, "in_use"):
                self.store.add(self.result)
        self.assertTrue(self.source.exists())
        self.assertEqual(self.stored(), [])


if __name__ == "__main__":
    unittest.main()
