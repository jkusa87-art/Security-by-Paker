import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from shared import clam_worker
from shared.scanner import ClamAV
from shared.worker_launch import worker_command

class ClamWorkerTests(unittest.TestCase):
    def test_bad_arg_count(self):
        for args in ([],["clamscan.exe"],["x","y"],["x","y","z","a"]):
            self.assertEqual(clam_worker.main(args),2)

    def test_never_runs_on_non_windows(self):
        if os.name!="nt":
            self.assertEqual(clam_worker.main(["x","y","z"]),2)

    @unittest.skipUnless(os.name=="nt","Windows local path validation")
    def test_reject_relative_unc_ads_and_directory_as_exe(self):
        for value in ("clamscan.exe",r"\\server\share\clamscan.exe",r"C:\file:stream"):
            with self.assertRaises((ValueError,OSError)):
                clam_worker.local_path(value)
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                clam_worker.local_path(tmp)
            self.assertEqual(clam_worker.local_path(tmp,True),Path(tmp))

    def test_worker_command_fixed_kind(self):
        cmd,_=worker_command("clam",Path(clam_worker.__file__),["test","sample","db"])
        self.assertEqual(cmd[-3:],["test","sample","db"])
        with self.assertRaises(ValueError):
            worker_command("arbitrary",Path(clam_worker.__file__),[])

    def test_isolated_source_worker_can_start(self):
        # A normal package import does not test the actual -I child entry point.
        cmd, cwd = worker_command("clam", Path(clam_worker.__file__).resolve(), [])
        result = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, 2, result.stderr.decode(errors="replace"))
        self.assertEqual(result.stderr, b"")
        self.assertEqual(result.stdout, b"")
