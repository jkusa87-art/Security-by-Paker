"""Unit checks for fixed subprocess selection, not actual Windows build."""
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
import tempfile
import sys
import os
from shared.worker_launch import worker_command,child_environment,vault_command
from shared import feed_transport,yara_adapter
class PackagedLaunch(TestCase):
    def test_source_launch(self):
        with patch("shared.worker_launch.frozen",return_value=False):
            cmd,cwd=worker_command("feed",Path("/tmp/paker/feed_transport.py"),["https://example.org/","15"])
            self.assertEqual(cmd,[sys.executable,"-I",str(Path("/tmp/paker/feed_transport.py")),"https://example.org/","15"])
            self.assertEqual(Path(cwd),Path("/tmp/paker"))
            self.assertEqual(vault_command("pl")[0][-3:],["-m","desktop.vault_app","pl"])
    def test_frozen_fixed_worker(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp).resolve()
            executable=root/"AI-Security-by-Paker.exe"
            worker=root/"worker"/"PakerSecurityWorker.exe"
            worker.parent.mkdir();worker.touch()
            with patch("shared.worker_launch.frozen",return_value=True),patch.object(sys,"executable",str(executable)):
                for kind,args in (("yara",["compile"]),("feed",["https://example.org/","16"])):
                    cmd,cwd=worker_command(kind,Path("/arbitrary/source.py"),args)
                    self.assertEqual(cmd,[str(worker),kind]+args)
                    self.assertEqual(Path(cwd),worker.parent)
                self.assertEqual(vault_command("pl"),([str(executable),"--vault","pl"],str(root)))
                self.assertEqual(child_environment()["PYINSTALLER_RESET_ENVIRONMENT"],"1")
                with self.assertRaises(ValueError):worker_command("shell",Path("shell.py"),[])
    def test_missing_worker_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            with patch("shared.worker_launch.frozen",return_value=True),patch.object(sys,"executable",str(Path(temp)/"app.exe")):
                with self.assertRaises(feed_transport.DownloadError):feed_transport.download("https://example.org/",15)
                with self.assertRaisesRegex(yara_adapter.YaraError,"worker_error"):
                    yara_adapter.run_worker("compile",b"rule Test { condition: true }")
