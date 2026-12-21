import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from shared.scanner import Evidence,Result,scan_file,scan_paths,report,summarize,StopScan
from shared.__main__ import main as cli_main

class ReliabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.file=self.root/"sample.txt"
        self.file.write_bytes(b"harmless sample file")
        self.digest=hashlib.sha256(self.file.read_bytes()).hexdigest()

    def test_hash_only_changed_after_hash_discarded(self):
        def changed(*args):
            self.file.write_text("replacement content")
            return []
        with patch("shared.scanner.inspect_name_header",side_effect=changed):
            r=scan_file(self.file,{self.digest:"old hash"})
        self.assertEqual((r.state,r.sha256,r.ai_analysis),("incomplete",None,None))
        self.assertEqual([e.code for e in r.evidence],["changed"])

    def test_layer_failure_preserves_finding_and_continues(self):
        class BrokenYara:
            def scan(self,*args):raise RuntimeError("do not expose this string")
        class Clam:
            def scan(self,*args):return Evidence("ClamAV","detected","engine_match","synthetic")
        second=self.root/"second.txt"
        second.write_text("another benign input")
        results=list(scan_paths([self.file,second],yara=BrokenYara(),clam=Clam()))
        self.assertEqual(len(results),2)
        self.assertTrue(all(r.state=="detected" for r in results))
        self.assertTrue(all(any(e.code=="layer_error" for e in r.evidence) for r in results))
        payload=report(results)
        self.assertEqual(payload["summary"]["limited_results"],2)
        self.assertEqual(payload["summary"]["execution_status"],"incomplete")
        self.assertEqual(payload["summary"]["state_counts"]["detected"],2)
        self.assertNotIn("do not expose",json.dumps(payload))
        self.assertFalse(payload["summary"]["safety_verdict"])

    def test_invalid_engine_reply_fails_closed(self):
        class BrokenClam:
            def scan(self,*args):return {"state":"no_detections"}
        r=scan_file(self.file,clam=BrokenClam())
        self.assertEqual(r.state,"incomplete")
        self.assertIn("layer_invalid_reply",[e.code for e in r.evidence])
        self.assertEqual(r.sha256,self.digest)

    def test_signed_db_exception_preserves_local_match(self):
        class BrokenFeed:
            def evidence(self,*args):raise OSError("private path")
        r=scan_file(self.file,{self.digest:"review"},signed_feed=BrokenFeed())
        self.assertEqual(r.state,"review")
        self.assertEqual(summarize([r])["execution_status"],"incomplete")
        self.assertIn("layer_error",[e.code for e in r.evidence])

    def test_ai_failure_separate_from_verdict(self):
        class BrokenAI:
            def evaluate(self,*args):raise ValueError("fixture")
        r=scan_file(self.file,ai_model=BrokenAI())
        self.assertEqual(r.state,"unknown")
        self.assertEqual(r.ai_analysis.status,"incomplete")
        self.assertEqual(r.ai_analysis.code,"analysis_error")

    def test_empty_tree_and_visit_limit(self):
        empty=self.root/"empty"
        empty.mkdir()
        r=list(scan_paths([empty]))[0]
        self.assertEqual((r.state,r.evidence[0].code),("incomplete","empty_selection"))
        for i in range(5):(empty/str(i)).mkdir()
        results=list(scan_paths([empty],max_visits=3))
        self.assertEqual(len(results),1)
        self.assertEqual(results[0].evidence[0].code,"visit_limit")

    def test_dir_metadata_change_reported(self):
        iterator=scan_paths([self.root])
        with contextlib.closing(iterator):
            r=next(iterator)
            self.assertEqual(r.sha256,self.digest)
            st=self.root.stat()
            os.utime(self.root,ns=(st.st_atime_ns,st.st_mtime_ns-3_000_000_000))
            tail=list(iterator)
        self.assertTrue(any(e.code=="directory_changed" for x in tail for e in x.evidence))

    def test_report_for_empty_and_cancelled(self):
        self.assertEqual(summarize([])["execution_status"],"incomplete")
        flag=threading.Event()
        flag.set()
        results=list(scan_paths([self.file],stop=flag))
        self.assertEqual(len(results),1)
        self.assertEqual(summarize(results)["execution_status"],"cancelled")

    def test_offline_placeholder_before_data_open(self):
        original=Path.lstat
        def fake(path,*a,**kw):
            if path==self.file:return SimpleNamespace(st_mode=stat.S_IFREG,st_file_attributes=0x1000)
            return original(path,*a,**kw)
        with patch.object(Path,"lstat",fake),patch("shared.scanner.path_stat") as open_metadata,patch("shared.scanner.os.open") as open_data:
            r=scan_file(self.file)
            open_metadata.assert_not_called()
            open_data.assert_not_called()
        self.assertEqual((r.state,r.evidence[0].code),("skipped","offline_placeholder"))

    def test_cli_explicit_clam_database(self):
        db=self.root/"db";db.mkdir()
        exe=self.root/"clamscan.exe"
        with patch.object(sys,"argv",["paker","--clamav",str(exe),"--clamav-db",str(db),str(self.file)]),patch("shared.__main__.ClamAV") as factory,contextlib.redirect_stdout(io.StringIO()) as out:
            factory.return_value.scan.return_value=Evidence("ClamAV","incomplete","clam_db_missing")
            code=cli_main()
        factory.assert_called_once_with(exe,database=db)
        self.assertEqual(code,2)
        self.assertEqual(json.loads(out.getvalue())["summary"]["limited_results"],1)

    def test_cli_rejects_unpaired_clam_database(self):
        for args in (["--clamav","clamscan.exe"],["--clamav-db",str(self.root)]):
            with patch.object(sys,"argv",["paker",*args,str(self.file)]),contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as err:cli_main()
                self.assertEqual(err.exception.code,2)

    def test_cli_rejects_database_in_separate_mode(self):
        with patch.object(sys,"argv",["paker","--scam-stdin","--clamav-db",str(self.root)]),contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as err:cli_main()
            self.assertEqual(err.exception.code,2)
