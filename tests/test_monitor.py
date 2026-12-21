"""Only harmless temporary fixture files; no malware, no network uploads."""
import hashlib
import os
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from shared.monitor import FolderMonitor, MonitorError, MAX_PER_CYCLE, MAX_MONITOR_BYTES, Progress, offline
from shared.scanner import Evidence, Result, StopScan


class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/"watch"
        self.root.mkdir()
        self.stop=threading.Event()
        self.events=[]
        self.file=self.root/"sample.txt"

    def monitor(self, **kw):
        return FolderMonitor(self.root,stop=self.stop,**kw)

    def cycle(self,m):
        self.events=[]
        m.cycle(lambda kind,value:self.events.append((kind,value)))
        return [v for k,v in self.events if k=="result"]

    def progress(self):
        return [v for k,v in self.events if k=="progress"][-1]

    def test_existing_new_and_changed_read_only(self):
        content=b"harmless test fixture"
        self.file.write_bytes(content)
        digest=hashlib.sha256(content).hexdigest()
        m=self.monitor(hashes={digest:"Known harmless fixture"})
        self.assertEqual(self.cycle(m),[])
        self.assertEqual(self.progress().stabilizing,1)
        result=self.cycle(m)
        self.assertEqual(len(result),1)
        self.assertEqual(result[0].state,"review")
        self.assertEqual(result[0].sha256,digest)
        self.assertEqual(self.file.read_bytes(),content)
        self.assertEqual(self.cycle(m),[])
        new=self.root/"second.txt"
        new.write_bytes(b"new innocent text")
        self.file.write_bytes(b"changed")
        self.assertEqual(self.cycle(m),[])
        result=self.cycle(m)
        self.assertEqual({Path(r.path).name for r in result},{"sample.txt","second.txt"})
        self.assertTrue(all(r.state=="unknown" for r in result))
        self.assertEqual(self.file.read_bytes(),b"changed")
        self.assertEqual(new.read_bytes(),b"new innocent text")

    def test_delete_rename_replacement(self):
        self.file.write_text("test")
        m=self.monitor()
        self.cycle(m);self.cycle(m)
        renamed=self.root/"renamed.txt"
        self.file.rename(renamed)
        self.cycle(m)
        self.assertNotIn(self.file,m.done)
        result=self.cycle(m)
        self.assertEqual([x.path for x in result],[str(renamed)])
        renamed.unlink()
        self.cycle(m)
        self.assertEqual(m.done,{})
        self.assertEqual(m.previous,{})
        self.file.write_text("test")
        self.cycle(m)
        self.assertEqual(len(self.cycle(m)),1)

    def test_unstable_file_restarts_wait(self):
        self.file.write_text("a")
        m=self.monitor()
        self.cycle(m)
        self.file.write_text("ab")
        self.assertEqual(self.cycle(m),[])
        self.file.write_text("abc")
        self.assertEqual(self.cycle(m),[])
        self.assertEqual(len(self.cycle(m)),1)

    def test_changed_during_scanning_not_attached(self):
        self.file.write_text("ordinary")
        m=self.monitor()
        self.cycle(m)
        def change(path,*a,**kw):
            path.write_text("changed result")
            return Result(str(path),"no_detections",sha256="0"*64)
        with patch("shared.monitor.scan_file",side_effect=change):
            r=self.cycle(m)[0]
        self.assertEqual(r.state,"incomplete")
        self.assertIsNone(r.sha256)
        self.assertNotIn(self.file,m.done)
        self.assertEqual(self.cycle(m),[])
        self.assertEqual(self.cycle(m)[0].state,"unknown")

    def test_change_before_scan_discarded(self):
        self.file.write_text("one")
        m=self.monitor()
        self.cycle(m)
        original=m.snapshot
        def snapshot():
            s=original()
            self.file.write_text("two different")
            return s
        with patch.object(m,"snapshot",side_effect=snapshot),patch("shared.monitor.scan_file") as scan:
            self.assertEqual(self.cycle(m),[])
            scan.assert_not_called()
        self.assertNotIn(self.file,m.previous)

    def test_flat_directory_no_recursive_scan(self):
        sub=self.root/"nested"
        sub.mkdir()
        (sub/"child.txt").write_text("do not scan")
        self.file.write_text("scan only direct file")
        m=self.monitor()
        self.cycle(m)
        self.assertEqual(self.progress().omitted,1)
        self.assertEqual([r.path for r in self.cycle(m)],[str(self.file)])

    def test_link_skip(self):
        outside=Path(self.temp.name)/"outside"
        outside.write_text("outside")
        try:self.file.symlink_to(outside)
        except (OSError,NotImplementedError):self.skipTest("symlink not available")
        m=self.monitor()
        self.cycle(m);self.assertEqual(self.cycle(m),[])
        self.assertEqual(self.progress().omitted,1)
        self.assertEqual(outside.read_text(),"outside")
        alias=Path(self.temp.name)/"alias"
        alias.symlink_to(self.root,target_is_directory=True)
        with self.assertRaises((MonitorError,)):FolderMonitor(alias,stop=self.stop)

    def test_directory_replaced(self):
        m=self.monitor()
        self.root.rename(self.root.with_name("old"))
        self.root.mkdir()
        self.file.write_text("new root")
        with self.assertRaisesRegex(MonitorError,"root_changed"):self.cycle(m)

    def test_directory_removed(self):
        m=self.monitor()
        self.root.rmdir()
        with self.assertRaisesRegex(MonitorError,"root_changed"):self.cycle(m)

    def test_entry_limit_fails_closed(self):
        for i in range(4):(self.root/f"{i}.txt").write_text("fixture")
        m=self.monitor()
        with patch("shared.monitor.MAX_ENTRIES",3),patch("shared.monitor.scan_file") as scan:
            with self.assertRaisesRegex(MonitorError,"entry_limit"):self.cycle(m)
            scan.assert_not_called()

    def test_batch_limit_and_drain(self):
        for i in range(MAX_PER_CYCLE+3):(self.root/f"{i}.txt").write_text("fixture")
        m=self.monitor()
        self.assertEqual(self.cycle(m),[])
        self.assertEqual(len(self.cycle(m)),MAX_PER_CYCLE)
        self.assertEqual(self.progress().pending,3)
        self.assertEqual(len(self.cycle(m)),3)
        self.assertEqual(self.progress().pending,0)
        self.assertEqual(self.cycle(m),[])

    def test_size_cap(self):
        self.file.write_text("123456789")
        with patch("shared.monitor.MAX_MONITOR_BYTES",5):
            m=self.monitor()
            self.cycle(m)
            r=self.cycle(m)[0]
        self.assertEqual(r.state,"skipped")
        self.assertEqual(r.evidence[0].code,"size_limit")
        self.assertIsNone(r.sha256)
        self.assertEqual(MAX_MONITOR_BYTES,64*1024*1024)

    def test_cancel_before_scan(self):
        self.file.write_text("test")
        m=self.monitor()
        self.cycle(m)
        self.stop.set()
        with patch("shared.monitor.scan_file") as scan:
            with self.assertRaises(StopScan):self.cycle(m)
            scan.assert_not_called()

    def test_cancel_during_scan_suppresses_result(self):
        self.file.write_text("test")
        m=self.monitor()
        self.cycle(m)
        def cancel(path,*args,**kwargs):
            self.stop.set()
            return Result(str(path),"cancelled")
        with patch("shared.monitor.scan_file",side_effect=cancel):
            with self.assertRaises(StopScan):self.cycle(m)
        self.assertFalse(any(k=="result" for k,v in self.events))

    def test_run_thread_real_files_stops(self):
        self.file.write_text("hello")
        m=self.monitor()
        got=threading.Event()
        result=[]
        errors=[]
        def emit(k,v):
            if k=="result":
                result.append(v);got.set();self.stop.set()
        def run():
            try:m.run(emit)
            except Exception as exc:errors.append(exc)
        # Repeated real observations; reduce wait only for this unit test.
        with patch("shared.monitor.INTERVAL",.02):
            thread=threading.Thread(target=run,daemon=True)
            thread.start()
            try:self.assertTrue(got.wait(3))
            finally:self.stop.set();thread.join(3)
        self.assertFalse(thread.is_alive())
        self.assertFalse(errors)
        self.assertEqual(len(result),1)
        self.assertEqual(result[0].state,"unknown")

    def test_root_volume_rejected(self):
        with self.assertRaisesRegex(MonitorError,"root"):
            FolderMonitor(Path(self.root.anchor),stop=self.stop)

    def test_offline_flags(self):
        for value in (0x1000,0x40000,0x400000,0x401000):
            self.assertTrue(offline(SimpleNamespace(st_file_attributes=value)))
        self.assertFalse(offline(SimpleNamespace(st_file_attributes=0)))
        self.assertFalse(offline(SimpleNamespace()))

    def test_local_engine_config_frozen(self):
        hashes={"a"*64:"fixture"}
        m=self.monitor(hashes=hashes)
        hashes.clear()
        self.assertEqual(m.hashes,{"a"*64:"fixture"})

    def test_transient_failure_retries_bounded(self):
        self.file.write_text("test")
        m=self.monitor()
        self.cycle(m)
        fail=Result(str(self.file),"incomplete",evidence=[Evidence("Paker","incomplete","read_error")])
        with patch("shared.monitor.scan_file",return_value=fail) as scan, patch("shared.monitor.time.monotonic",return_value=100) as clock:
            self.assertEqual(len(self.cycle(m)),1)
            self.assertEqual(self.progress().retrying,1)
            self.assertNotIn(self.file,m.done)
            clock.return_value=129
            self.assertEqual(self.cycle(m),[])
            clock.return_value=130
            self.assertEqual(len(self.cycle(m)),1)
            clock.return_value=250
            self.assertEqual(len(self.cycle(m)),1)
            clock.return_value=1000
            self.assertEqual(self.cycle(m),[])
            self.assertEqual(scan.call_count,3)
            self.assertIn(self.file,m.done)
            self.assertFalse(m.retries)

    def test_read_error_then_success(self):
        self.file.write_text("test")
        m=self.monitor()
        self.cycle(m)
        fail=Result(str(self.file),"incomplete",evidence=[Evidence("ClamAV","incomplete","engine_error")])
        with patch("shared.monitor.scan_file",side_effect=[fail,Result(str(self.file),"unknown")]), patch("shared.monitor.time.monotonic",return_value=100) as clock:
            self.cycle(m)
            clock.return_value=130
            self.assertEqual(self.cycle(m)[0].state,"unknown")
        self.assertIn(self.file,m.done)
        self.assertEqual(m.retries,{})

    def test_permanent_limit_not_retried(self):
        self.file.write_text("test")
        m=self.monitor(); self.cycle(m)
        limit=Result(str(self.file),"incomplete",evidence=[Evidence("ClamAV","incomplete","clam_db_stale")])
        with patch("shared.monitor.scan_file",return_value=limit) as scan:
            self.cycle(m);self.cycle(m)
            self.assertEqual(scan.call_count,1)
        self.assertEqual(m.retries,{})

    def test_changed_fingerprint_drops_retry(self):
        self.file.write_text("test")
        m=self.monitor();self.cycle(m)
        fail=Result(str(self.file),"incomplete",evidence=[Evidence("Paker","incomplete","read_error")])
        with patch("shared.monitor.scan_file",return_value=fail):
            self.cycle(m)
        self.file.write_text("changed bytes")
        self.assertEqual(self.cycle(m),[])
        self.assertEqual(m.retries,{})
        self.assertEqual(self.cycle(m)[0].state,"unknown")
