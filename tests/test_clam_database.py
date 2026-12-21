import os
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch
from shared.clam_database import database_status,negative_scan_status,parse_header,MAX_DAILY_AGE
from shared.scanner import ClamAV

NOW=1_798_000_000

def fixture(path, timestamp=NOW, version=42):
    # Metadata fixture ONLY: this is not a valid or signed ClamAV database.
    raw=f"ClamAV-VDB:20 Dec 2026 12-00 +0000:{version}:100:90:0123456789abcdef0123456789abcdef:dummy:fixture:{timestamp}".encode("ascii")
    path.write_bytes(raw.ljust(512,b" ")+b"harmless fixture not a database")
    return path

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        fixture(self.root/"main.cvd",NOW-365*86400)
        fixture(self.root/"daily.cld",NOW-1000)

    def test_recent_header_not_authenticated(self):
        status=database_status(self.root,NOW)
        self.assertEqual(status.state,"recent_header")
        self.assertEqual(status.daily.version,42)
        self.assertEqual(status.daily.signatures,100)
        self.assertIsNone(negative_scan_status(status,database_status(self.root,NOW)))

    def test_stale_even_when_mtime_now(self):
        fixture(self.root/"daily.cld",NOW-MAX_DAILY_AGE-1)
        os.utime(self.root/"daily.cld",None)
        status=database_status(self.root,NOW)
        self.assertEqual(status.state,"stale")
        self.assertEqual(negative_scan_status(status,status),"clam_db_stale")

    def test_future_and_missing_and_implicit(self):
        fixture(self.root/"daily.cld",NOW+301)
        self.assertEqual(database_status(self.root,NOW).state,"future")
        (self.root/"main.cvd").unlink()
        self.assertEqual(database_status(self.root,NOW).state,"missing")
        self.assertEqual(database_status(None,NOW).state,"implicit")

    def test_conflicting_files(self):
        fixture(self.root/"daily.cvd",NOW)
        self.assertEqual(database_status(self.root,NOW).state,"ambiguous")

    def test_malformed_header(self):
        (self.root/"daily.cld").write_bytes(b"x"*600)
        self.assertEqual(database_status(self.root,NOW).state,"unverified")
        with self.assertRaises(ValueError):parse_header(b"x"*512)

    def test_changed_during_scan(self):
        before=database_status(self.root,NOW)
        fixture(self.root/"daily.cld",NOW,43)
        after=database_status(self.root,NOW)
        self.assertEqual(negative_scan_status(before,after),"clam_db_changed")

    @unittest.skipIf(os.name=="nt","POSIX symlink fixture")
    def test_symlink_refused(self):
        (self.root/"daily.cld").unlink()
        (self.root/"daily.cld").symlink_to(self.root/"main.cvd")
        self.assertEqual(database_status(self.root,NOW).state,"unverified")

    @unittest.skipIf(os.name=="nt","POSIX process fixture")
    def test_output_limit_and_negative_gate(self):
        import sys
        engine=self.root/"clamscan"
        sample=self.root/"sample.txt"
        sample.write_text("synthetic")
        engine.write_text("#!"+sys.executable+"\nimport sys,time\nsys.stdout.write('x'*1200000);sys.stdout.flush();time.sleep(5)\n")
        engine.chmod(0o700)
        scanner=ClamAV(engine,timeout=10,database=self.root)
        start=time.monotonic()
        result=scanner.scan(sample)
        self.assertEqual(result.code,"engine_limit")
        self.assertLess(time.monotonic()-start,4)
        engine.write_text("#!"+sys.executable+"\nprint('Known viruses: 1\\nScanned files: 1\\nInfected files: 0')\n")
        with patch("shared.clam_database.time.time",return_value=NOW):
            self.assertEqual(scanner.scan(sample).state,"no_detections")
            fixture(self.root/"daily.cld",NOW-MAX_DAILY_AGE-5)
            self.assertEqual(scanner.scan(sample).code,"clam_db_stale")
        engine.write_text("#!"+sys.executable+"\nprint('test: Synthetic.Marker FOUND')\nraise SystemExit(1)\n")
        self.assertEqual(scanner.scan(sample).state,"detected")
