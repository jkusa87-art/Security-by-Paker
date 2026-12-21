import os
import queue
import threading
import unittest
from unittest.mock import Mock, patch

from desktop.app import App
from desktop.auto_setup import SetupOptions, provision_clam
from shared.clam_update import UpdateResult
from shared.starter_rules import RULES
from shared.yara_adapter import YaraEngine
import importlib.util


class AutomaticSetupTests(unittest.TestCase):
    def fake(self, options=None):
        app=App.__new__(App)
        app.auto_options=options or SetupOptions()
        app.root=Mock();app.store=Mock();app.update_status=Mock()
        app.tr=lambda s:s
        app.cert=Mock(enabled=False)
        app.pending=queue.Queue()
        app.ai_enabled=Mock()
        app.running=app.closing=app.isolation_busy=app.yara_busy=app.feed_busy=app.clam_connecting=False
        app.monitor_window=app.clam=app.clam_update_stop=app.yara=None
        app.clam_auto=Mock()
        return app

    def test_strict_preferences(self):
        self.assertIsNone(SetupOptions.from_preferences({"auto_protection_v1":{"network":"yes"}}).network)
        opts=SetupOptions.from_preferences({"auto_protection_v1":{"network":True,"yara":False,"cert":False}})
        self.assertTrue(opts.network)
        self.assertFalse(opts.yara);self.assertFalse(opts.cert)
        self.assertEqual(SetupOptions.from_preferences({"auto_protection_v1":opts.as_preferences()}),opts)

    @patch("desktop.app.demo_model")
    @patch("desktop.app.messagebox.askyesno",return_value=False)
    @patch("desktop.app.threading.Thread")
    def test_decline_starts_only_local_rules(self,thread,ask,model):
        app=self.fake()
        app.begin_auto_setup=Mock()
        with patch("desktop.app.os.name","nt"):
            app.initial_protection()
        self.assertIs(app.auto_options.network,False)
        app.cert.enable.assert_not_called()
        app.ai_enabled.set.assert_called_once_with(True)
        self.assertTrue(app.yara_busy)
        thread.assert_called_once()

    @patch("desktop.app.demo_model")
    @patch("desktop.app.threading.Thread")
    @patch("desktop.app.messagebox.askyesno")
    def test_saved_opt_in_reused_and_individual_opt_out_respected(self,ask,thread,model):
        app=self.fake(SetupOptions(network=True,cert=False,yara=False,ai=False))
        app.begin_auto_setup=Mock()
        with patch("desktop.app.os.name","nt"):app.initial_protection()
        ask.assert_not_called();thread.assert_not_called();app.cert.enable.assert_not_called()
        model.assert_not_called();app.begin_auto_setup.assert_called_once()

    def test_revoke_stops_network_and_persists(self):
        app=self.fake(SetupOptions(network=True))
        with patch("desktop.app.os.name","nt"):app.toggle_auto_setup()
        app.clam_auto.set.assert_called_once_with(False)
        app.cert.disable.assert_called_once()
        self.assertFalse(app.auto_options.network)
        app.store.assert_called_once()

    @patch("desktop.auto_setup.prepare",return_value="fixture/clamscan.exe")
    @patch("desktop.auto_setup.managed_database",return_value="fixture/db")
    @patch("desktop.auto_setup.update_database",return_value=UpdateResult("probe_ok"))
    @patch("desktop.auto_setup.ClamAV")
    def test_cached_install_without_network_only_probes(self,clam,updater,db,prepare):
        stop=threading.Event()
        engine,result=provision_clam(False,True,stop)
        self.assertIs(engine,clam.return_value)
        self.assertEqual(result.state,"off")
        prepare.assert_called_once_with(False,stop)
        updater.assert_called_once_with("fixture/clamscan.exe",stop,probe=True,timeout=30)

    @patch("desktop.auto_setup.prepare",return_value="fixture/clamscan.exe")
    @patch("desktop.auto_setup.managed_database",return_value="fixture/db")
    @patch("desktop.auto_setup.update_database",side_effect=[UpdateResult("probe_ok"),UpdateResult("current","fixture/db")])
    @patch("desktop.auto_setup.ClamAV")
    def test_opt_in_updates_managed_db(self,clam,updater,db,prepare):
        stop=threading.Event()
        engine,result=provision_clam(True,True,stop)
        self.assertIs(engine,clam.return_value)
        self.assertEqual(result.state,"current")
        prepare.assert_called_once_with(True,stop)
        self.assertEqual(updater.call_count,2)

    @patch("desktop.auto_setup.prepare",side_effect=ValueError("private path"))
    def test_error_does_not_activate_engine_or_expose_path(self,prepare):
        engine,result=provision_clam(True,True,threading.Event())
        self.assertIsNone(engine)
        self.assertEqual(result.state,"engine_setup_failed")

    @unittest.skipUnless(importlib.util.find_spec("yara"),"real YARA dependency missing")
    def test_real_bundled_rules_review_not_detection(self):
        engine=YaraEngine(RULES)
        self.assertEqual(engine.scan(b"ordinary document").state,"unknown")
        # Inert text fixture, never executed.
        self.assertEqual(engine.scan(b"powershell -encodedcommand -windowstyle hidden").state,"review")
