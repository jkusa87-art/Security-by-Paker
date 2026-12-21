import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from shared import clam_worker
from shared.scanner import SkipFile, normal_path, scan_file
from shared.windows_paths import windows_part_is_reserved


class WindowsPathCompatibilityTests(unittest.TestCase):
    def test_safety_rules_do_not_require_new_or_removed_stdlib_method(self):
        bad = [
            "", ".", "..", "NUL", "nul.txt", "con .txt", "LPT9.log",
            "COM¹", "lpt².bin", "CONIN$", "conout$.log", "aux.data",
            "x:secret", "a/b", r"a\b", "trailing.", "trailing ",
            "wild*", "control\x01", "ask?", 'quote"', "pipe|", "less<",
        ]
        good = ["Paker", "Dane użytkownika", "normal.txt", "konkurs", "COM10", "LPT10", ".config"]
        # Simulate the older runtime with no native ntpath.isreserved.
        with patch("shared.windows_paths.ntpath.isreserved", None, create=True):
            for value in bad:
                with self.subTest(value=value):
                    self.assertTrue(windows_part_is_reserved(value))
            for value in good:
                with self.subTest(value=value):
                    self.assertFalse(windows_part_is_reserved(value))

    def test_modern_api_adds_checks_without_using_pathlib_is_reserved(self):
        with patch("shared.windows_paths.ntpath.isreserved", create=True) as native:
            native.side_effect = lambda value: value == "future_reserved"
            self.assertTrue(windows_part_is_reserved("future_reserved"))
            self.assertFalse(windows_part_is_reserved("normal.txt"))
            self.assertTrue(windows_part_is_reserved("NUL.txt"))

    @unittest.skipUnless(os.name == "nt", "Windows path validation")
    def test_windows_scanner_and_worker_accept_real_paths_without_legacy_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "normal.txt"
            sample.write_text("Paker harmless test", encoding="utf-8")
            # Deliberately break the removed method even on Python 3.12.
            with patch.object(Path, "is_reserved", side_effect=AssertionError("legacy API used"), create=True):
                self.assertEqual(normal_path(sample), sample)
                self.assertEqual(clam_worker.local_path(str(sample)), sample)
                self.assertEqual(scan_file(sample).state, "unknown")
                for name in ("NUL.txt", "test:ads", "COM¹", "end."):
                    with self.subTest(name=name):
                        with self.assertRaises((SkipFile, OSError)):
                            normal_path(str(Path(tmp) / name))
                        with self.assertRaises((ValueError, OSError)):
                            clam_worker.local_path(str(Path(tmp) / name))
