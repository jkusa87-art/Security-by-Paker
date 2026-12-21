"""State-only UI tests, not visual layout tests."""
import queue
import time
from dataclasses import replace
import threading
import unittest
from unittest.mock import Mock,patch
from desktop.i18n import PROCESS_EN,PROCESS_PL,STRINGS
from desktop.process_window import ProcessWindow
from shared.process_monitor import ProcessInfo,ProcessSnapshot,ProcessTracker


def fake():
    w=ProcessWindow.__new__(ProcessWindow)
    w.tr=PROCESS_PL.__getitem__
    w.stop=threading.Event()
    w.pending=queue.Queue(maxsize=1)
    w.thread=None
    w.closing=False
    w.completion=None
    w.rows=()
    w.last_report=None
    w.app=Mock()
    w.query=Mock(); w.query.get.return_value=""
    w.filter_mode="all"; w.order="review"
    for name in ("window","start_btn","stop_btn","phase","coverage","tree","notes","history","scan_btn"):
        setattr(w,name,Mock())
    w.tree.selection.return_value=()
    w.tree.get_children.return_value=()
    w.history.get_children.return_value=()
    return w


class ProcessWindowStateTests(unittest.TestCase):
    def test_no_collection_without_consent(self):
        w=fake()
        with patch("desktop.process_window.messagebox.askyesno",return_value=False),patch("desktop.process_window.threading.Thread") as thread:
            w.start()
        self.assertIsNone(w.thread)
        thread.assert_not_called()

    def test_stop_clears_and_suppresses_queued_snapshot(self):
        w=fake();w.thread=Mock();w.thread.is_alive.return_value=True
        r=ProcessTracker({}).observe(ProcessSnapshot((ProcessInfo(2,"AnyDesk.exe"),)))
        w.rows=r.findings
        w.pending.put(r)
        w.request_stop()
        self.assertTrue(w.stop.is_set())
        self.assertEqual(w.rows,())
        w.poll()
        self.assertTrue(w.pending.empty())
        w.tree.insert.assert_not_called()
        w.thread.is_alive.return_value=False
        w.poll()
        self.assertIsNone(w.thread)

    def test_failed_snapshot_not_left_active(self):
        w=fake();w.thread=Mock();w.thread.is_alive.return_value=False;w.completion="snapshot"
        w.poll()
        self.assertIsNone(w.thread)
        w.phase.configure.assert_called_with(text=PROCESS_PL["process_error_snapshot"])

    def test_report_and_selection(self):
        w=fake()
        r=ProcessTracker({}).observe(ProcessSnapshot((ProcessInfo(2,"AnyDesk.exe"),ProcessInfo(3,"a.exe",r"C:\\a.exe",1)),True,True))
        w.render(r)
        self.assertEqual(w.tree.insert.call_count,2)
        self.assertEqual(w.tree.insert.call_args_list[0].kwargs["tags"],("review",))
        self.assertIn(PROCESS_PL["process_truncated"],w.coverage.configure.call_args.kwargs["text"])
        w.tree.selection.return_value=("0",)
        w.detail()
        self.assertIn(PROCESS_PL["process_signal_remote_support"],w.notes.configure.call_args.kwargs["text"])

    def test_translations(self):
        self.assertEqual(set(PROCESS_PL),set(PROCESS_EN))
        for lang,d in (("pl",PROCESS_PL),("en",PROCESS_EN)):
            for k,v in d.items():self.assertEqual(STRINGS[lang][k],v)
            self.assertTrue(d["process_counts"].format(observed=2,flagged=1,limited=1))


    def test_scan_requires_fresh_and_consent(self):
        w=fake()
        w.thread=Mock(); w.thread.is_alive.return_value=True
        p=ProcessInfo(1,"a.exe",r"C:\a.exe",2)
        r=ProcessTracker({}).observe(ProcessSnapshot((p,)))
        w.render(r)
        w.tree.selection.return_value=("0",)
        with patch("desktop.process_window.messagebox.askyesno",return_value=False):
            w.scan_selected()
        w.app.start.assert_not_called()
        with patch("desktop.process_window.messagebox.askyesno",return_value=True):
            w.scan_selected()
        w.app.start.assert_called_once_with([p.path],process_image=p)
        w.last_report=replace(r,observed_at=time.monotonic()-100)
        w.app.start.reset_mock()
        w.scan_selected()
        w.app.start.assert_not_called()
        w.poll()
        w.scan_btn.configure.assert_called_with(state="disabled")
        w.phase.configure.assert_called_with(text=PROCESS_PL["process_stale"])

    def test_filter_summary_and_history(self):
        w=fake();w.filter_mode="review"
        r=ProcessTracker({}).observe(ProcessSnapshot((ProcessInfo(2,"AnyDesk.exe",r"C:\AnyDesk.exe",2),ProcessInfo(3,"a.exe",r"C:\a.exe",1))))
        w.render(r)
        self.assertEqual(len(w.rows),1)
        self.assertEqual(w.history.insert.call_count,1)
        self.assertIn(PROCESS_PL["process_visible_count"].format(count=1),w.coverage.configure.call_args.kwargs["text"])
        w.clear()
        w.history.delete.assert_called()
