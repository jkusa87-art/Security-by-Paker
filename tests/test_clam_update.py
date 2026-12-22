import os
import io
from contextlib import redirect_stderr
import subprocess
import sys
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest.mock import patch
from shared.clam_database import DatabaseStatus,Header
from shared.clam_update import (update_database,result_for,MANUAL_INTERVAL,AUTO_INTERVAL,
                                FAILURE_INTERVAL,RETRY_INTERVAL,retry_delay)
from shared.clam_worker import (FRESHCLAM_CONFIG,freshclam_command,managed_database,freshclam,
    record_attempt,attempt_allowed,attempt_state,COOLDOWN_EXIT,CACHE_INVALID_EXIT,WORKER_ERROR_EXIT,
    freshclam_failure,allowed_database_name)

class FreshClamTests(unittest.TestCase):
    def test_exact_versioned_detached_signature_names(self):
        for name in ("main-63.cvd.sign", "daily-28217.cvd.sign", "bytecode-339.cvd.sign",
                     "DAILY-28217.CVD.SIGN", "main.cvd", "freshclam.dat"):
            self.assertTrue(allowed_database_name(name),name)
        for name in ("custom-1.cvd.sign", "main-0.cvd.sign", "daily-01.cvd.sign",
                     "daily-12345678901.cvd.sign", "main-63.cvd.sign.exe", "daily-1.cvd",
                     "daily-1.cdiff.sign", "daily-1.cld.sign", "main-1.cvd.sign ", "daily-١.cvd.sign",
                     "../main-63.cvd.sign", "main-63.cvd.sign:stream"):
            self.assertFalse(allowed_database_name(name),name)

    def test_sanitized_worker_diagnostic(self):
        buf=io.StringIO()
        with redirect_stderr(buf):
            self.assertEqual(freshclam_failure("postcheck",ValueError("unexpected_database_entry")),WORKER_ERROR_EXIT)
        result=result_for(WORKER_ERROR_EXIT,buf.getvalue().encode(),None,None)
        self.assertEqual(result.diagnostic,"postcheck:unexpected_database_entry")
        self.assertIsNone(result.database)
        for raw in (b"arbitrary path C:\\Users\\private",b"PAKER_FRESHCLAM_DIAG:postcheck:C:\\path",
                    b"PAKER_FRESHCLAM_DIAG:unknown:os_error",b"PAKER_FRESHCLAM_DIAG:postcheck:\xff"):
            self.assertIsNone(result_for(WORKER_ERROR_EXIT,raw,None,None).diagnostic)
        buf=io.StringIO()
        with redirect_stderr(buf):
            freshclam_failure("reserve",OSError("C:\\Users\\Private\\file"))
        self.assertNotIn("Private",buf.getvalue())
        self.assertEqual(result_for(WORKER_ERROR_EXIT,buf.getvalue().encode(),None,None).diagnostic,"reserve:os_error")

    def test_fixed_config(self):
        self.assertIn("DatabaseMirror database.clamav.net\n",FRESHCLAM_CONFIG)
        self.assertIn("TestDatabases yes\n",FRESHCLAM_CONFIG)
        self.assertIn("MaxAttempts 1\n",FRESHCLAM_CONFIG)
        self.assertNotIn("OnUpdate",FRESHCLAM_CONFIG)
        self.assertNotIn("DatabaseCustomURL",FRESHCLAM_CONFIG)
        self.assertNotIn("DatabaseOwner",FRESHCLAM_CONFIG)

    def test_fixed_argv(self):
        self.assertEqual(freshclam_command("A B/freshclam.exe","config","cache",probe=True),
                         ["A B/freshclam.exe","--config-file=config","--datadir=cache","--version"])
        self.assertEqual(freshclam_command("A B/freshclam.exe","C D/freshclam.conf","--db"),
                         ["A B/freshclam.exe","--config-file=C D/freshclam.conf","--datadir=--db","--quiet"])
        with self.assertRaises(ValueError):freshclam_command("exe","conf",None)

    def test_failure_never_activates(self):
        for code,data,state in ((1,b"bad","failed"),(1,b"HTTP 429","limited"),
                                  (17,b"","limited"),(18,b"","limited"),(1,b"HTTP 403","limited"),
                                  (COOLDOWN_EXIT,b"","cooldown"),(CACHE_INVALID_EXIT,b"","cache_invalid"),(WORKER_ERROR_EXIT,b"","worker_failed"),
                                  (5,b"","connection_failed"),(7,b"","validation_failed"),(8,b"","validation_failed"),(9,b"","config_failed")):
            result=result_for(code,data,None,None)
            self.assertEqual((result.state,result.database,result.exit_code),(state,None,code))

    def test_success_requires_current_header(self):
        root=Path("cache")
        recent=DatabaseStatus("recent_header",Header(250,500,int(time.time())))
        for state in ("missing","stale","future","ambiguous","unverified"):
            with patch("shared.clam_update.database_status",return_value=DatabaseStatus(state)):
                self.assertEqual(result_for(0,b"",None,root).state,"incomplete")
        with patch("shared.clam_update.database_status",return_value=recent):
            self.assertEqual(result_for(0,b"",None,root).database,root)
            self.assertEqual(result_for(0,b"",DatabaseStatus("recent_header",Header(251,10,1)),root).state,"incomplete")

    def test_schedule(self):
        self.assertGreaterEqual(MANUAL_INTERVAL,3600)
        self.assertGreaterEqual(AUTO_INTERVAL,6*3600)
        self.assertGreaterEqual(FAILURE_INTERVAL,24*3600)
        self.assertEqual(retry_delay("off"),0)
        for state in ("cancelled","cooldown"):self.assertEqual(retry_delay(state),RETRY_INTERVAL,state)
        for state in ("updated","current","connection_failed","timeout"):self.assertEqual(retry_delay(state),MANUAL_INTERVAL,state)
        for state in ("limited","failed","validation_failed","cache_invalid"):self.assertEqual(retry_delay(state),FAILURE_INTERVAL,state)

    def test_no_arbitrary_actions(self):
        self.assertEqual(freshclam(["--daemon","foo"]),2)
        self.assertEqual(freshclam(["update","foo","other"]),2)

    @unittest.skipUnless(os.name=="nt","Windows integration")
    def test_cancel_before_network(self):
        stop=threading.Event()
        stop.set()
        self.assertEqual(update_database("missing.exe",stop).state,"cancelled")

    @unittest.skipUnless(os.name=="nt","Windows integration")
    def test_cache_refuses_unknown_entries_and_hardlinks(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{"LOCALAPPDATA":tmp}):
            root=managed_database(create=True)
            self.assertEqual(root,Path(tmp)/"Security-by-Paker"/"clamav-managed")
            sentinel=root/"do-not-touch.txt"
            sentinel.write_bytes(b"untouched")
            with self.assertRaises(ValueError):managed_database()
            self.assertEqual(sentinel.read_bytes(),b"untouched")
            sentinel.unlink()
            target=Path(tmp)/"outside"
            target.write_bytes(b"untouched")
            os.link(target,root/"daily.cvd")
            with self.assertRaises(ValueError):managed_database()
            self.assertEqual(target.read_bytes(),b"untouched")

    @unittest.skipIf(os.name=="nt","Non-Windows behavior")
    def test_non_windows(self):
        self.assertEqual(update_database("missing.exe").state,"unsupported")

    def test_existing_recent_cache_distinct_from_download(self):
        root=Path("cache")
        recent=DatabaseStatus("recent_header",Header(250,500,int(time.time())),("id",))
        with patch("shared.clam_update.database_status",return_value=recent):
            self.assertEqual(result_for(0,b"",recent,root).state,"current")
            self.assertEqual(result_for(0,b"",None,root).state,"updated")

    def test_persistent_guard_clock_rollback_and_success(self):
        with tempfile.TemporaryDirectory() as tmp, patch("shared.clam_worker.local_path",side_effect=lambda p:Path(p)):
            state=Path(tmp)/"attempt.json"
            self.assertTrue(attempt_allowed(state,1000))
            record_attempt(state,1000,FAILURE_INTERVAL)
            self.assertEqual(attempt_state(state),(1000,1000+FAILURE_INTERVAL))
            self.assertFalse(attempt_allowed(state,999))
            self.assertFalse(attempt_allowed(state,1001))
            self.assertTrue(attempt_allowed(state,1000+FAILURE_INTERVAL))
            record_attempt(state,1100,MANUAL_INTERVAL)
            self.assertFalse(attempt_allowed(state,4699))
            self.assertTrue(attempt_allowed(state,4700))
            state.write_bytes(b"unrelated file")
            with self.assertRaises(ValueError):record_attempt(state,5000,FAILURE_INTERVAL)
            self.assertEqual(state.read_bytes(),b"unrelated file")

    def test_state_size_and_schema(self):
        with tempfile.TemporaryDirectory() as tmp, patch("shared.clam_worker.local_path",side_effect=lambda p:Path(p)):
            state=Path(tmp)/"attempt.json"
            for data in (b"x"*257,b"[]",b'{"attempt":1,"next":99999999}',b'{"attempt":true,"next":10}',b'{"attempt":20,"next":10}'):
                state.write_bytes(data)
                with self.assertRaises(ValueError):attempt_state(state)

    @unittest.skipUnless(os.name=="nt","Windows worker guard")
    def test_worker_refuses_second_network_attempt(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{"LOCALAPPDATA":tmp}):
            root=Path(tmp);scanner=root/"clamscan.exe";scanner.touch()
            (root/"freshclam.exe").touch()
            with patch("shared.clam_worker.windows_job"),patch("shared.clam_worker.subprocess.run",return_value=subprocess.CompletedProcess([],17)) as child:
                self.assertEqual(freshclam(["update",str(scanner)]),17)
                child.assert_called_once()
                self.assertEqual(freshclam(["update",str(scanner)]),COOLDOWN_EXIT)
                child.assert_called_once()

    @unittest.skipUnless(os.name=="nt","Windows worker guard")
    def test_interrupted_update_recovers_after_a_short_pause(self):
        # 0.22: closing the program or starting a scan left tmp.<hex> behind and
        # a 24 h pause, so the database stayed out of date.
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{"LOCALAPPDATA":tmp}):
            root=Path(tmp);scanner=root/"clamscan.exe";scanner.touch();(root/"freshclam.exe").touch()
            cache=managed_database(create=True)
            old=cache.parent/"freshclam-attempt.json"
            now=int(time.time())
            record_attempt(old,now,FAILURE_INTERVAL)
            state=cache.parent/"freshclam-attempt-2.json"
            def killed(*args,**kwargs):
                work=cache/"tmp.0123456789";work.mkdir();(work/"daily.cvd").write_bytes(b"partial")
                raise KeyboardInterrupt
            with patch("shared.clam_worker.windows_job"),patch("shared.clam_worker.subprocess.run",side_effect=killed):
                with self.assertRaises(KeyboardInterrupt):freshclam(["update",str(scanner)])
            self.assertFalse(old.exists())
            a,b=attempt_state(state)
            self.assertEqual(b-a,RETRY_INTERVAL)
            self.assertEqual(managed_database(),cache)
            (cache/"tmp.other").mkdir()
            with self.assertRaises(ValueError):managed_database()
            (cache/"tmp.other").rmdir()
            with patch("shared.clam_worker.windows_job"),patch("shared.clam_worker.time.time",return_value=b),\
                    patch("shared.clam_worker.subprocess.run",return_value=subprocess.CompletedProcess([],5)) as child:
                self.assertEqual(freshclam(["update",str(scanner)]),5)
                child.assert_called_once()
            self.assertFalse((cache/"tmp.0123456789").exists())
            a,b=attempt_state(state)
            self.assertEqual(b-a,MANUAL_INTERVAL)

    @unittest.skipUnless(os.name=="nt","Windows worker post-update fixture")
    def test_successful_update_keeps_versioned_signatures_and_guard(self):
        # Reproduce the exact directory structure seen in the physical pilot.
        # No network or genuine signatures: these are ordinary test files.
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{"LOCALAPPDATA":tmp}):
            root=Path(tmp); scanner=root/"clamscan.exe"; scanner.touch()
            (root/"freshclam.exe").touch()
            names=("main.cvd","daily.cvd","bytecode.cvd","freshclam.dat",
                   "main-63.cvd.sign","daily-28217.cvd.sign","bytecode-339.cvd.sign")
            def simulated_download(*args,**kwargs):
                cache=managed_database()
                for name in names:
                    (cache/name).write_bytes(b"harmless fixture")
                return subprocess.CompletedProcess([],0)
            with patch("shared.clam_worker.windows_job"),patch("shared.clam_worker.subprocess.run",side_effect=simulated_download) as child:
                self.assertEqual(freshclam(["update",str(scanner)]),0)
                cache=managed_database()
                self.assertEqual({p.name for p in cache.iterdir()},set(names))
                self.assertEqual((cache/"daily-28217.cvd.sign").read_bytes(),b"harmless fixture")
                a,b=attempt_state(cache.parent/"freshclam-attempt-2.json")
                self.assertEqual(b-a,MANUAL_INTERVAL)
                self.assertEqual(freshclam(["update",str(scanner)]),COOLDOWN_EXIT)
                child.assert_called_once()
                (cache/"daily-7.cvd.sign").write_bytes(b"x"*(128*1024+1))
                with self.assertRaisesRegex(ValueError,"invalid_detached_signature_size"):
                    managed_database()
                self.assertEqual(freshclam(["update",str(scanner)]),CACHE_INVALID_EXIT)
                child.assert_called_once()

    @unittest.skipUnless(os.name=="nt","Windows subprocess integration")
    def test_local_fixture_subprocess_result_and_limits(self):
        # No network or vendor signatures. This fixture exercises the actual
        # parent process/result path with synthetic recent headers.
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);cache=root/"db";cache.mkdir()
            header=f"ClamAV-VDB:date:123:10:1:abc:abc:builder:{int(time.time())}".encode().ljust(512,b" ")+b"x"
            def fixture(code,timeout=10,limit=1024*1024):
                command=[sys.executable,"-I","-c",code]
                with patch("shared.clam_update.managed_database",return_value=cache),patch("shared.clam_update.worker_command",return_value=(command,str(root))),patch("shared.clam_update.OUTPUT_LIMIT",limit):
                    return update_database("fixture",timeout=timeout)
            code="from pathlib import Path; p=Path("+repr(str(cache))+"); d="+repr(header)+"; (p/'main.cvd').write_bytes(d); (p/'daily.cvd').write_bytes(d)"
            self.assertEqual(fixture(code).state,"updated")
            self.assertEqual(fixture("pass").state,"current")
            self.assertEqual(fixture("raise SystemExit(17)").state,"limited")
            self.assertEqual(fixture("import time; time.sleep(2)",timeout=.2).state,"timeout")
            self.assertEqual(fixture("print('x'*8192)",limit=1024).state,"output_limit")
