"""Desktop state and CLI separation tests, no graphical UI or real rules."""
import queue
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import Mock,patch
from desktop.app import App
from desktop.auto_setup import SetupOptions
from desktop.evidence_text import evidence_text
from desktop.i18n import STRINGS,DETECTION_PL,DETECTION_EN
from shared.scanner import Evidence
from shared.yara_adapter import YaraError

def fake():
    w=App.__new__(App)
    w.clam_update_stop=None;w.clam_connecting=False
    w.closing=w.running=w.isolation_busy=w.yara_busy=w.feed_busy=False
    w.monitor_window=None
    w.yara=Mock(sha256="0"*64)
    w.root=Mock()
    w.tr=lambda key:STRINGS["pl"].get(key,key)
    w.pending=queue.Queue(maxsize=128)
    w.update_status=Mock()
    w.auto_options=SetupOptions();w.store=Mock();w.starter_yara_failed=False
    return w

class YaraStateTests(unittest.TestCase):
    @patch("desktop.app.threading.Thread")
    @patch("desktop.app.messagebox")
    @patch("desktop.app.filedialog")
    def test_explicit_consent(self,file,box,thread):
        app=fake()
        old=app.yara
        file.askopenfilename.return_value="fixture.yar"
        box.askyesno.return_value=False
        app.load_yara()
        thread.assert_not_called()
        self.assertIs(app.yara,old)

    @patch("desktop.app.YaraEngine")
    @patch("desktop.app.threading.Thread")
    @patch("desktop.app.messagebox")
    @patch("desktop.app.filedialog")
    def test_failed_compile_keeps_previous(self,file,box,thread,engine):
        app=fake()
        old=app.yara
        file.askopenfilename.return_value="fixture.yar"
        box.askyesno.return_value=True
        engine.from_file.side_effect=YaraError("compile_error")
        app.load_yara()
        self.assertTrue(app.yara_busy)
        thread.call_args.kwargs["target"]()
        app.poll()
        self.assertIs(app.yara,old)
        self.assertFalse(app.yara_busy)
        box.showwarning.assert_called_once()

    @patch("desktop.app.YaraEngine")
    @patch("desktop.app.threading.Thread")
    @patch("desktop.app.messagebox")
    @patch("desktop.app.filedialog")
    def test_success_only_after_compile(self,file,box,thread,engine):
        app=fake()
        old=app.yara
        new=Mock(sha256="1"*64)
        file.askopenfilename.return_value="fixture.yar"
        box.askyesno.return_value=True
        engine.from_file.return_value=new
        app.load_yara()
        self.assertIs(app.yara,old)
        thread.call_args.kwargs["target"]()
        app.poll()
        self.assertIs(app.yara,new)
        self.assertFalse(app.yara_busy)
        box.showinfo.assert_called_once()

    def test_unload_only_when_idle(self):
        app=fake()
        old=app.yara
        app.running=True
        app.unload_yara()
        self.assertIs(app.yara,old)
        app.running=False
        app.unload_yara()
        self.assertIsNone(app.yara)

    def test_localized_evidence(self):
        self.assertEqual(set(DETECTION_PL),set(DETECTION_EN))
        for lang,d in (("pl",DETECTION_PL),("en",DETECTION_EN)):
            for k,v in d.items():self.assertEqual(STRINGS[lang][k],v)
            tr=lambda k:STRINGS[lang].get(k,k)
            e=Evidence("Paker File","review","executable_disguised","PE-like")
            rendered=evidence_text(tr,e)
            self.assertIn(d["evidence_executable_disguised"],rendered)
            self.assertIn("PE-like",rendered)
        self.assertIn("nie werdykt",DETECTION_PL["evidence_yara_no_match"])

    def test_cli_separate_mode_rejects_yara(self):
        result=subprocess.run([sys.executable,"-m","shared","--scam-stdin","--yara-rules","fixture.yar"],
                              cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,input="harmless",timeout=10)
        self.assertEqual(result.returncode,2,result.stderr)
        self.assertIn("separate analysis mode",result.stderr)
