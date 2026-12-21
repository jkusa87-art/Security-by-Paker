"""Harmless process metadata fixtures; no process control or file scanning."""
import os
from unittest.mock import Mock
import threading
import unittest
from unittest.mock import patch
from shared.process_monitor import (
    ProcessInfo, ProcessSnapshot, ProcessTracker, ProcessMonitorError,
    assess, local_windows_path, under, windows_snapshot, remote_message_warning, MAX_CONTEXT_AGE,
    prioritized_entries, select_findings, verify_process_image, scan_observed_image,
)

LOCATIONS=dict(windows_dir=r"C:\Windows", temporary_dirs=(r"C:\Users\test\AppData\Local\Temp",r"C:\Windows\Temp"),
               downloads_dir=r"C:\Users\test\Downloads")


class ProcessReviewTests(unittest.TestCase):
    def test_remote_support_name_even_without_path(self):
        self.assertEqual(assess(ProcessInfo(10,"AnyDesk.exe"),**LOCATIONS),("remote_support",))
        self.assertEqual(assess(ProcessInfo(10,"not-anydesk.exe"),**LOCATIONS),())
        self.assertEqual(assess(ProcessInfo(10,"QuickAssist.EXE"),**LOCATIONS),("remote_support",))

    def test_location_exact_components(self):
        self.assertEqual(assess(ProcessInfo(1,"setup.exe",r"C:\Users\test\Downloads\setup.exe",1),**LOCATIONS),
                         ("downloads_location",))
        self.assertEqual(assess(ProcessInfo(1,"setup.exe",r"C:\Users\test\Downloads-old\setup.exe",1),**LOCATIONS),())
        self.assertEqual(assess(ProcessInfo(1,"setup.exe",r"C:\Windows\Temp\setup.exe",1),**LOCATIONS),("temporary_location",))
        self.assertEqual(assess(ProcessInfo(1,"setup.exe",r"C:\Windows\Tempest\setup.exe",1),**LOCATIONS),())

    def test_system_name_location_no_trust(self):
        self.assertEqual(assess(ProcessInfo(1,"lsass.exe",r"C:\Windows\System32\lsass.exe",1),**LOCATIONS),())
        self.assertEqual(assess(ProcessInfo(1,"lsass.exe",r"C:\Windows\System32-old\lsass.exe",1),**LOCATIONS),
                         ("system_name_location",))
        self.assertEqual(assess(ProcessInfo(1,"svchost.exe",r"C:\Windows\SysWOW64\svchost.exe",1),**LOCATIONS),())
        self.assertEqual(assess(ProcessInfo(1,"cmd.exe",r"C:\Windows\System32\cmd.exe",1),**LOCATIONS),())

    def test_refuse_nonstandard_paths_for_hints(self):
        for p in (None,"relative.exe",r"\\server\share\app.exe",r"\\?\C:\app.exe",r"C:app.exe",r"C:\app.exe:stream","C:\x00invalid"):
            self.assertIsNone(local_windows_path(p))
        self.assertFalse(under(local_windows_path(r"C:\other.exe"),"C:\\"))
        self.assertEqual(local_windows_path(r"C:\Temp\..\Normal\app.exe"),r"c:\normal\app.exe")
        self.assertEqual(assess(ProcessInfo(2,"lsass.exe",r"D:\not-lsass.exe",1),**LOCATIONS),())

    def test_first_observation_and_pid_reuse(self):
        t=ProcessTracker(LOCATIONS)
        initial=ProcessInfo(3,"app.exe",r"C:\apps\app.exe",100)
        one=t.observe(ProcessSnapshot((initial,)))
        self.assertFalse(one.findings[0].newly_observed)
        two=t.observe(ProcessSnapshot((initial,ProcessInfo(4,"AnyDesk.exe",r"C:\apps\AnyDesk.exe",101))))
        self.assertEqual(two.flagged,1)
        self.assertTrue(two.findings[0].newly_observed)
        self.assertFalse(two.findings[1].newly_observed)
        reused=ProcessInfo(3,"app.exe",r"C:\apps\app.exe",999)
        self.assertTrue(t.observe(ProcessSnapshot((reused,))).findings[0].newly_observed)

    def test_limited_access_and_mismatch_are_not_verified(self):
        t=ProcessTracker(LOCATIONS)
        r=t.observe(ProcessSnapshot((ProcessInfo(10,"AnyDesk.exe"),ProcessInfo(11,"other.exe",r"C:\other2.exe",2)),True,True))
        self.assertEqual((r.observed,r.flagged,r.limited),(2,1,2))
        self.assertTrue(r.truncated)
        self.assertTrue(r.query_limited)
        self.assertFalse(r.findings[0].newly_observed)

    def test_cap_and_no_history(self):
        t=ProcessTracker(LOCATIONS)
        with patch("shared.process_monitor.MAX_PROCESSES",2):
            r=t.observe(ProcessSnapshot(tuple(ProcessInfo(i,"app.exe",r"C:\app.exe",i+1) for i in range(5))))
            self.assertEqual(r.observed,2)
            self.assertTrue(r.truncated)
            self.assertEqual(len(t.previous),2)
            t.observe(ProcessSnapshot(()))
            self.assertEqual(t.previous,set())

    @unittest.skipUnless(os.name=="nt","Windows native integration")
    def test_native_snapshot_includes_own_process(self):
        # Only metadata of a disposable CI Python process; no logging of names.
        with patch("shared.process_monitor.MAX_QUERY_SECONDS",10.0):
            report=windows_snapshot()
        own=[p for p in report.entries if p.pid==os.getpid()]
        self.assertEqual(len(own),1)
        self.assertIsNotNone(own[0].path)
        self.assertGreater(own[0].created,0)
        self.assertTrue(verify_process_image(own[0]))
        self.assertFalse(ProcessTracker().observe(ProcessSnapshot(tuple(own))).findings[0].limited)

    @unittest.skipUnless(os.name=="nt","Windows native integration")
    def test_stop_before_snapshot(self):
        stop=threading.Event();stop.set()
        with self.assertRaisesRegex(ProcessMonitorError,"cancelled"):
            windows_snapshot(stop)

    @unittest.skipIf(os.name=="nt","Non-Windows behavior")
    def test_other_platform_is_unsupported(self):
        with self.assertRaisesRegex(ProcessMonitorError,"unsupported"):
            windows_snapshot()

    def test_explicit_message_context_only_recent_and_relevant(self):
        from shared.scam import inspect_message
        t=ProcessTracker(LOCATIONS)
        with patch("shared.process_monitor.time.monotonic",return_value=100):
            r=t.observe(ProcessSnapshot((ProcessInfo(5,"AnyDesk.exe"),)))
        suspect=inspect_message("Pilnie zainstaluj AnyDesk, pracownik banku musi sprawdzić konto")
        self.assertTrue(remote_message_warning(suspect,r,101))
        self.assertFalse(remote_message_warning(suspect,r,100+MAX_CONTEXT_AGE+1))
        self.assertFalse(remote_message_warning(suspect,r,99))
        self.assertFalse(remote_message_warning(suspect,None,101))
        self.assertFalse(remote_message_warning(inspect_message("Czy jutro będzie padać?"),r,101))
        self.assertFalse(remote_message_warning(inspect_message("Mam AnyDesk"),r,101))


class ProcessDevelopmentTests(unittest.TestCase):
    def test_rotation(self):
        rows=[ProcessInfo(i,"app.exe") for i in range(1,6)]+[ProcessInfo(90,"AnyDesk.exe")]
        self.assertEqual([p.pid for p in prioritized_entries(rows,0)],[90,1,2,3,4,5])
        self.assertEqual([p.pid for p in prioritized_entries(rows,2)],[90,3,4,5,1,2])

    def test_partial_identity_not_new(self):
        t=ProcessTracker({})
        t.observe(ProcessSnapshot((ProcessInfo(3,"app.exe"),)))
        known=ProcessInfo(3,"app.exe",r"C:\app.exe",1)
        self.assertFalse(t.observe(ProcessSnapshot((known,))).findings[0].newly_observed)
        t.observe(ProcessSnapshot((),True))
        self.assertFalse(t.observe(ProcessSnapshot((known,))).findings[0].newly_observed)

    def test_startup_and_document_hints(self):
        loc=dict(startup_dirs=(r"C:\Startup",))
        self.assertEqual(assess(ProcessInfo(1,"invoice.pdf.exe",r"C:\Startup\invoice.pdf.exe",1),**loc),
                         ("document_like_executable","startup_location"))
        self.assertEqual(assess(ProcessInfo(1,"invoice.pdf",r"C:\Startup-old\invoice.pdf",1),**loc),())

    def test_timeline_bounded_and_no_paths(self):
        with patch("shared.process_monitor.MAX_REVIEW_EVENTS",2):
            t=ProcessTracker({})
        for i in range(1,4):
            r=t.observe(ProcessSnapshot((ProcessInfo(i,"AnyDesk.exe",r"C:\AnyDesk.exe",i),)))
        self.assertEqual([e.pid for e in r.events],[3,2])
        self.assertFalse(hasattr(r.events[0],"path"))
        self.assertEqual(t.observe(ProcessSnapshot((ProcessInfo(3,"AnyDesk.exe",r"C:\AnyDesk.exe",3),))).events,r.events)

    def test_filter_and_sort(self):
        t=ProcessTracker({})
        r=t.observe(ProcessSnapshot((ProcessInfo(9,"a.exe",r"C:\a.exe",1),ProcessInfo(2,"AnyDesk.exe"))))
        self.assertEqual([f.process.pid for f in select_findings(r,"","all","pid")],[2,9])
        self.assertEqual([f.process.pid for f in select_findings(r,"any","review")],[2])
        self.assertEqual([f.process.pid for f in select_findings(r,"9")],[9])
        self.assertEqual([f.process.pid for f in select_findings(r,"","limited")],[2])
        self.assertEqual(r.observed,2)

    def test_verify_identity(self):
        p=ProcessInfo(1,"a.exe",r"C:\a.exe",2)
        self.assertTrue(verify_process_image(p,lambda *_:p))
        for changed in (None,ProcessInfo(2,p.name,p.path,p.created),ProcessInfo(1,p.name,p.path,3),ProcessInfo(1,p.name,r"D:\a.exe",2)):
            self.assertFalse(verify_process_image(p,lambda *_:changed))

    def test_single_file_scan_revalidates(self):
        from shared.scanner import Result, StopScan
        p=ProcessInfo(1,"a.exe",r"C:\a.exe",2)
        with patch("shared.process_monitor.fixed_local_image",return_value=True),patch("shared.process_monitor.verify_process_image",side_effect=[True,True]) as verify,patch("shared.scanner.scan_file",return_value=Result(p.path,"no_detection")) as scan:
            self.assertEqual(scan_observed_image(p).state,"no_detection")
            self.assertEqual(verify.call_count,2)
            self.assertEqual(scan.call_args.args[0],p.path)
            self.assertEqual(scan.call_count,1)
        with patch("shared.process_monitor.fixed_local_image",return_value=True),patch("shared.process_monitor.verify_process_image",side_effect=[True,False]),patch("shared.scanner.scan_file",return_value=Result(p.path,"no_detection")):
            self.assertEqual(scan_observed_image(p).state,"incomplete")
        with patch("shared.process_monitor.fixed_local_image",return_value=True),patch("shared.process_monitor.verify_process_image",return_value=False),patch("shared.scanner.scan_file") as scan:
            self.assertEqual(scan_observed_image(p).state,"incomplete")
            scan.assert_not_called()
        stopped=threading.Event();stopped.set()
        with self.assertRaises(StopScan):
            scan_observed_image(p,stop=stopped)
