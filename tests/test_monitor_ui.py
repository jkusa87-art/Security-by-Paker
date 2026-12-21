"""State-only tests of monitor UI with mock widgets, not a rendered Tk test."""
from pathlib import Path
from unittest.mock import Mock,patch
import queue,threading,unittest
from desktop.i18n import MONITOR_PL,MONITOR_EN,STRINGS
from desktop.monitor_window import MonitorWindow
from shared.monitor import Progress
from shared.scanner import Result

def fake():
    w=MonitorWindow.__new__(MonitorWindow)
    w.tr=STRINGS["pl"].__getitem__
    w.stop=threading.Event()
    w.pending=queue.Queue(maxsize=128)
    w.thread=None
    w.closing=False
    w.folder=Path("test-folder")
    w.app=Mock()
    w.app.feed=None
    w.total=w.alerts=w.incomplete=0
    w.recent=[]
    for a in ("window","start_btn","stop_btn","choose_btn","phase","coverage",
              "counts","tree","notes","path_label","feed_label"):
        setattr(w,a,Mock())
    return w

class MonitorStateTests(unittest.TestCase):
    def test_explicit_consent(self):
        w=fake()
        with patch("desktop.monitor_window.messagebox.askyesno",return_value=False),patch("desktop.monitor_window.threading.Thread") as thread:
            w.start()
            thread.assert_not_called()
        self.assertIsNone(w.thread)

    def test_bounded_history_and_counts(self):
        w=fake()
        w.render_result(Result("review.txt","review"))
        w.render_result(Result("unknown.txt","unknown"))
        for i in range(250):w.render_result(Result(f"{i}.txt","no_detections"))
        self.assertEqual(len(w.recent),250)
        self.assertEqual((w.total,w.alerts,w.incomplete),(252,1,1))
        self.assertEqual([x.args[0] for x in w.tree.delete.call_args_list],["1","2"])

    def test_stop_waits_until_worker_completed(self):
        w=fake()
        w.thread=Mock()
        w.thread.is_alive.return_value=True
        w.close()
        self.assertTrue(w.stop.is_set())
        w.poll()
        w.window.destroy.assert_not_called()
        w.thread.is_alive.return_value=False
        w.completion=None
        w.poll()
        w.window.destroy.assert_called_once()
        self.assertIsNone(w.app.monitor_window)

    def test_failed_coverage_not_active(self):
        w=fake()
        w.thread=Mock()
        w.thread.is_alive.return_value=False
        w.completion="entry_limit"
        w.pending.put(("progress",Progress(2,1,0,0)))
        w.poll()
        w.phase.configure.assert_called_with(text=MONITOR_PL["monitor_error_entry_limit"])
        w.coverage.configure.assert_called_with(text=MONITOR_PL["monitor_not_current"])
        self.assertIsNone(w.thread)

    def test_translations(self):
        self.assertEqual(set(MONITOR_PL),set(MONITOR_EN))
        for lang,d in (("pl",MONITOR_PL),("en",MONITOR_EN)):
            for k,v in d.items():self.assertEqual(STRINGS[lang][k],v)
            self.assertTrue(d["monitor_progress"].format(files=1,pending=2,waiting=3,omitted=4,retrying=5))
            self.assertTrue(d["monitor_counts"].format(total=1,alerts=2,incomplete=3))
