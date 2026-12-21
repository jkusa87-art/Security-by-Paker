"""Closing the UI must wait for active work rather than ignore the X."""
import queue
import threading
import unittest
from unittest.mock import Mock, patch

from desktop.app import App


class ShutdownTests(unittest.TestCase):
    def app(self):
        app=App.__new__(App)
        app.root=Mock()
        app.root.grab_current.return_value=None
        app.tr=lambda s:s
        app.update_status=Mock()
        app.pending=queue.Queue()
        app.cert=Mock(busy=False)
        app.stop=threading.Event()
        app.closing=app.running=app.yara_busy=app.feed_busy=app.clam_connecting=app.isolation_busy=False
        app.monitor_window=app.process_window=app.feed_network_stop=app.clam_update_stop=None
        return app

    def test_idle_closes_immediately(self):
        app=self.app()
        app.close()
        self.assertTrue(app.closing)
        app.cert.disable.assert_called_once()
        app.root.destroy.assert_called_once()
        app.root.after.assert_not_called()

    def test_startup_close_waits_and_prevents_next_setup(self):
        app=self.app()
        app.begin_auto_setup=Mock()
        app.yara_busy=True
        app.close()
        app.root.destroy.assert_not_called()
        app.root.after.assert_called_once_with(200,app._finish_close)
        app.close() # repeated X doesn't schedule a second close
        app.root.after.assert_called_once()
        app.pending.put(("starter_yara",None))
        app.poll()
        app.begin_auto_setup.assert_not_called()
        self.assertFalse(app.yara_busy)
        app._finish_close()
        app.root.destroy.assert_called_once()

    @patch("desktop.app.messagebox")
    def test_no_yara_popup_during_close(self, box):
        app=self.app()
        app.yara_busy=True
        app.close()
        app.pending.put(("yara_ready",Mock(sha256="0"*64)))
        app.poll()
        box.showinfo.assert_not_called()
        app._finish_close()
        app.root.destroy.assert_called_once()

    def test_scan_and_network_are_cancelled_before_waiting(self):
        app=self.app()
        app.running=app.feed_busy=True
        app.feed_network_stop=threading.Event()
        app.clam_update_stop=threading.Event()
        app.cert.busy=True
        app.close()
        for stop in (app.stop,app.feed_network_stop,app.clam_update_stop):
            self.assertTrue(stop.is_set())
        app.root.destroy.assert_not_called()
        app.running=app.feed_busy=app.cert.busy=False
        app.clam_update_stop=None
        app._finish_close()
        app.root.destroy.assert_called_once()

    def test_local_import_and_modal_are_not_interrupted(self):
        app=self.app()
        app.feed_busy=True
        app.root.grab_current.return_value=object()
        app.close()
        app.root.destroy.assert_not_called()
        app.feed_busy=False
        app._finish_close()
        app.root.destroy.assert_not_called()
        app.root.grab_current.return_value=None
        app._finish_close()
        app.root.destroy.assert_called_once()

    def test_monitor_windows_get_graceful_close(self):
        app=self.app()
        app.monitor_window=Mock(closing=False)
        app.process_window=Mock(closing=False)
        app.close()
        app.monitor_window.close.assert_called_once()
        app.process_window.close.assert_called_once()
        app.root.destroy.assert_not_called()
        app.monitor_window=app.process_window=None
        app._finish_close()
        app.root.destroy.assert_called_once()

if __name__=="__main__":
    unittest.main()
