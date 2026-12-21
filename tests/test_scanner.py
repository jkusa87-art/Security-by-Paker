import hashlib
import json
import os
from pathlib import Path
import tempfile
import sys
import threading
import unittest
from unittest.mock import patch
from shared.scanner import (ClamAV, Evidence, EICAR_SHA, aggregate, hash_evidence, local_hashes,
                            report, scan_file, scan_paths)
from desktop.i18n import LANGUAGES, STRINGS, KEYS


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.file = self.root / "sample.txt"
        self.data = b"Harmless Paker test fixture"
        self.file.write_bytes(self.data)
        self.digest = hashlib.sha256(self.data).hexdigest()

    def tearDown(self):
        self.temp.cleanup()

    def test_hash_without_engine_is_unknown(self):
        result = scan_file(self.file)
        self.assertEqual(result.sha256,self.digest)
        self.assertEqual(result.size,len(self.data))
        self.assertEqual(result.state,"unknown")
        self.assertEqual(self.file.read_bytes(),self.data)

    def test_local_match_is_review_not_malware(self):
        result = scan_file(self.file,{self.digest:"QA fixture"})
        self.assertEqual(result.state,"review")
        self.assertEqual(result.evidence[0].detail,"QA fixture")

    def test_builtin_eicar_hash_without_storing_test_binary(self):
        self.assertEqual(hash_evidence(EICAR_SHA,{}).state,"test")

    def test_load_hash_list(self):
        p = self.root/"list.tsv"
        p.write_text("# comment\n"+self.digest.upper()+"\tTest fixture\n",encoding="utf-8")
        self.assertEqual(local_hashes(p),{self.digest:"Test fixture"})

    def test_invalid_hash_list(self):
        p = self.root/"list.tsv"
        p.write_text("invalid\tSomething",encoding="utf-8")
        with self.assertRaises(ValueError): local_hashes(p)

    def test_conflicting_hash_list(self):
        p = self.root/"list.tsv"
        p.write_text(self.digest+"\tA\n"+self.digest+"\tB",encoding="utf-8")
        with self.assertRaises(ValueError): local_hashes(p)

    def test_size_bound(self):
        self.assertEqual(scan_file(self.file,max_bytes=1).state,"skipped")

    def test_missing_file(self):
        self.assertEqual(scan_file(self.root/"missing").state,"incomplete")

    def test_symlink_skipped(self):
        link = self.root/"link"
        try: link.symlink_to(self.file)
        except OSError: self.skipTest("symlink unavailable")
        self.assertEqual(scan_file(link).state,"skipped")
        self.assertIn("skipped",[r.state for r in scan_paths([self.root])])

    def test_symlink_ancestor_skipped(self):
        folder = self.root/"folder"
        folder.mkdir()
        (folder/"f").write_text("a")
        link = self.root/"linked-folder"
        try: link.symlink_to(folder,target_is_directory=True)
        except OSError: self.skipTest("symlink unavailable")
        self.assertEqual(scan_file(link/"f").state,"skipped")

    @unittest.skipUnless(hasattr(os,"mkfifo"),"POSIX only")
    def test_fifo_skipped(self):
        fifo = self.root/"pipe"
        os.mkfifo(fifo)
        self.assertEqual(scan_file(fifo).state,"skipped")

    def test_nested_directory(self):
        folder = self.root/"folder"; folder.mkdir()
        (folder/"a").write_text("1")
        (folder/"b").write_text("2")
        results = list(scan_paths([self.root]))
        self.assertEqual(len(results),3)
        self.assertTrue(all(r.state=="unknown" for r in results))

    def test_file_count_limit_not_silent(self):
        (self.root/"b").write_text("2")
        results = list(scan_paths([self.root],max_files=1))
        self.assertEqual(len(results),2)
        self.assertEqual(results[-1].evidence[0].code,"file_limit")

    def test_cancellation(self):
        stop = threading.Event(); stop.set()
        result = list(scan_paths([self.file],stop=stop))
        self.assertEqual(result[-1].state,"cancelled")

    def test_cancelled_file(self):
        stop=threading.Event(); stop.set()
        self.assertEqual(scan_file(self.file,stop=stop).state,"cancelled")

    def test_changed_during_engine(self):
        class Mutating:
            def scan(inner,path,stop):
                path.write_bytes(b"edited")
                return Evidence("ClamAV","no_detections","engine_no_match")
        r=scan_file(self.file,clam=Mutating())
        self.assertEqual(r.state,"incomplete")
        self.assertIsNone(r.sha256)

    def test_engine_match_survives_unknown(self):
        class MockEngine:
            def scan(inner,path,stop):
                return Evidence("ClamAV","detected","engine_match","QA")
        self.assertEqual(scan_file(self.file,clam=MockEngine()).state,"detected")

    def test_engine_clean_not_guaranteed(self):
        class MockEngine:
            def scan(inner,path,stop):
                return Evidence("ClamAV","no_detections","engine_no_match")
        self.assertEqual(scan_file(self.file,clam=MockEngine()).state,"no_detections")

    def test_report_serializable(self):
        payload=json.loads(json.dumps(report([scan_file(self.file)])))
        self.assertEqual(payload["schema"],1)
        self.assertEqual(payload["results"][0]["sha256"],self.digest)

    def test_aggregate_priorities(self):
        self.assertEqual(aggregate([Evidence("a","detected","x"),Evidence("b","incomplete","x")]),"detected")
        self.assertEqual(aggregate([Evidence("a","incomplete","x"),Evidence("b","no_detections","x")]),"incomplete")

    def test_locale_keys(self):
        self.assertEqual(len(LANGUAGES),14)
        self.assertTrue(all(set(v)==set(KEYS) for v in STRINGS.values()))


class ClamInterpretation(unittest.TestCase):
    def test_success_real_summary_shape(self):
        e=ClamAV.interpret(0,"----------- SCAN SUMMARY -----------\nKnown viruses: 42\nScanned files: 1\nInfected files: 0\n")
        self.assertEqual(e.state,"no_detections")

    def test_zero_files(self):
        self.assertEqual(ClamAV.interpret(0,"Scanned files: 0\nInfected files: 0").state,"incomplete")

    def test_zero_signatures_duplicate_and_errors_are_incomplete(self):
        for text in (
            "Known viruses: 0\nScanned files: 1\nInfected files: 0",
            "Scanned files: 1\nInfected files: 0",
            "Known viruses: 42\nScanned files: 1\nScanned files: 1\nInfected files: 0",
            "Known viruses: 42\nScanned files: 1\nInfected files: 0\nTotal errors: 1",
        ):
            self.assertEqual(ClamAV.interpret(0,text).state,"incomplete")

    def test_error(self):
        self.assertEqual(ClamAV.interpret(2,"database missing").state,"incomplete")

    def test_zero_with_warning(self):
        self.assertEqual(ClamAV.interpret(0,"WARNING: database stale\nScanned files: 1\nInfected files: 0").state,"incomplete")

    def test_unknown_zero_summary(self):
        self.assertEqual(ClamAV.interpret(0,"").state,"incomplete")

    def test_malware(self):
        self.assertEqual(ClamAV.interpret(1,"/test: Win.Test FOUND").state,"detected")

    def test_limit_is_not_malware(self):
        self.assertEqual(ClamAV.interpret(1,"/test: Heuristics.Limits.Exceeded FOUND").state,"incomplete")

    def test_encrypted_is_not_malware(self):
        self.assertEqual(ClamAV.interpret(1,"/test: Heuristics.Encrypted.Zip FOUND").state,"incomplete")

    def test_no_detail_is_review(self):
        self.assertEqual(ClamAV.interpret(1,"").state,"review")

    def test_eicar_is_test(self):
        self.assertEqual(ClamAV.interpret(1,"/test: Eicar-Signature FOUND").state,"test")

    @unittest.skipIf(os.name=="nt","POSIX test fixture")
    def test_subprocess_adapter(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            scanner=root/"clamscan"
            scanner.write_text("#!"+sys.executable+"\nimport sys\nassert sys.argv[1:3]==['--infected','--alert-exceeds-max=yes']\nprint('Known viruses: 42\\nScanned files: 1\\nInfected files: 0')\n")
            scanner.chmod(0o700)
            target=root/"file name; harmless.txt"
            target.write_bytes(b"fixture")
            r=scan_file(target,clam=ClamAV(scanner))
            self.assertEqual(r.state,"incomplete")
            self.assertIn("clam_db_implicit",[e.code for e in r.evidence])
            self.assertEqual(target.read_bytes(),b"fixture")

    @unittest.skipIf(os.name=="nt","POSIX test fixture")
    def test_subprocess_timeout(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            scanner=root/"clamscan"
            scanner.write_text("#!"+sys.executable+"\nimport time\ntime.sleep(10)\n")
            scanner.chmod(0o700)
            target=root/"file"
            target.write_bytes(b"fixture")
            self.assertEqual(scan_file(target,clam=ClamAV(scanner,timeout=.1)).state,"incomplete")

    def test_bad_executable(self):
        with self.assertRaises(ValueError): ClamAV(Path("not-clamscan.cmd"))

if __name__ == "__main__":
    unittest.main()
