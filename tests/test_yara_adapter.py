"""Protocol/adapter tests with synthetic ASCII rules, harmless bytes and mocks.
Real YARA tests run only when the pinned optional backend is installed."""
import hashlib
import importlib.util
import io
import json
import struct
import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock,patch
from shared import yara_adapter as a,yara_worker as worker
from shared.scanner import StopScan

SOURCE=b'rule Paker_Test { strings: $text = "harmless synthetic marker" condition: $text }'
SAMPLE=b"harmless synthetic marker"

class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
    def test_validation(self):
        self.assertEqual(a.validate_source(SOURCE),SOURCE)
        for source in (b"",b"\x00",b"\xff",b'a'* (a.MAX_SOURCE+1),b'include "x"',b'import "pe"'):
            with self.assertRaises(a.YaraError):a.validate_source(source)
        for source in ("rule test",None):
            with self.assertRaises(a.YaraError):a.validate_source(source)
    def test_rule_file_bounded(self):
        path=self.root/"fixture.yar";path.write_bytes(SOURCE)
        self.assertEqual(a.read_source(path),SOURCE)
        path.write_bytes(b'x'*(a.MAX_SOURCE+1))
        with self.assertRaisesRegex(a.YaraError,"rule_size"):a.read_source(path)
        path=self.root/"fixture.txt";path.write_bytes(SOURCE)
        with self.assertRaisesRegex(a.YaraError,"rule_format"):a.read_source(path)
    def test_rule_symlink(self):
        path=self.root/"fixture.yar";path.write_bytes(SOURCE)
        link=self.root/"link.yar"
        try:link.symlink_to(path)
        except (OSError,NotImplementedError):self.skipTest("symlink not available")
        with self.assertRaisesRegex(a.YaraError,"rule_read"):a.read_source(link)
    def test_reply_validation(self):
        self.assertEqual(a.decode_reply(b'{"status":"ready"}',"compile"),{"status":"ready"})
        self.assertEqual(a.decode_reply(b'{"status":"match","rules":["Test"],"bounded":false}',"scan")["rules"],["Test"])
        for bad in (b"",b"\xff",b"[]",b"{}",b'{"status":"ready"}',
          b'{"status":"match","rules":["bad name"],"bounded":false}',
          b'{"status":"match","rules":[],"bounded":false}',
          b'{"status":"no_match","rules":["Test"],"bounded":false}',
          b'{"status":"match","rules":["A","A"],"bounded":false}',
          b'{"status":"match","rules":["A"],"bounded":true}',
          b'{"status":"match","rules":["A"],"bounded":false,"sample":"leak"}',
          b'{"status":"match","status":"no_match","rules":[],"bounded":false}',
          b"x"*(a.MAX_REPLY+1)):
            with self.assertRaisesRegex(a.YaraError,"worker_reply"):a.decode_reply(bad,"scan")
        with self.assertRaisesRegex(a.YaraError,"unavailable"):a.decode_reply(b'{"status":"unavailable"}',"compile")
    def test_engine_freezes_source_and_review(self):
        with patch.object(a,"run_worker",side_effect=[{"status":"ready"},{"status":"match","rules":["Paker_Test"],"bounded":False}]) as call:
            eng=a.YaraEngine(SOURCE)
            r=eng.scan(SAMPLE)
        self.assertEqual(eng.sha256,hashlib.sha256(SOURCE).hexdigest())
        self.assertEqual(r.state,"review")
        self.assertIn("Paker_Test",r.detail)
        self.assertNotIn(SAMPLE.decode(),r.detail)
        self.assertEqual(call.call_args.args,("scan",SOURCE,SAMPLE,None))
    def test_no_match_unknown_and_failure_incomplete(self):
        with patch.object(a,"run_worker",side_effect=[{"status":"ready"},{"status":"no_match","rules":[],"bounded":False},a.YaraError("worker_timeout")]):
            e=a.YaraEngine(SOURCE)
            self.assertEqual(e.scan(SAMPLE).state,"unknown")
            result=e.scan(SAMPLE)
            self.assertEqual((result.state,result.code),("incomplete","yara_worker_timeout"))
    def test_compile_error_refuses_activation(self):
        with patch.object(a,"run_worker",side_effect=a.YaraError("compile_error")):
            with self.assertRaisesRegex(a.YaraError,"compile_error"):a.YaraEngine(SOURCE)
    def test_size_cap(self):
        with patch.object(a,"run_worker",return_value={"status":"ready"}) as run:
            e=a.YaraEngine(SOURCE)
            with patch.object(a,"MAX_YARA_BYTES",4):
                self.assertEqual(e.scan(b"12345").code,"yara_size_limit")
            run.assert_called_once()
    def test_cancel_before_start(self):
        ev=threading.Event();ev.set()
        with patch.object(a.subprocess,"Popen") as popen:
            with self.assertRaises(StopScan):a.run_worker("scan",SOURCE,SAMPLE,ev)
            popen.assert_not_called()
    def fake_child(self,text):
        # Subprocess API tested against a synthetic worker, never a fake production install.
        script=self.root/"yara_worker.py";script.write_text(text)
        return patch.object(a,"__file__",str(self.root/"yara_adapter.py"))
    def test_child_protocol(self):
        script='import sys,struct,json\nr=sys.stdin.buffer.read()\na,b=struct.unpack("!II",r[:8])\nassert a+b==len(r)-8 and r[8+a:]==b"harmless synthetic marker"\nprint(json.dumps({"status":"match","rules":["Fixture"],"bounded":False}))\n'
        with self.fake_child(script):
            result=a.run_worker("scan",SOURCE,SAMPLE)
        self.assertEqual(result["rules"],["Fixture"])
    def test_child_timeout_and_kill(self):
        with self.fake_child("import time\ntime.sleep(10)\n"),patch.object(a,"WALL_SECONDS",.25):
            with self.assertRaisesRegex(a.YaraError,"worker_timeout"):a.run_worker("scan",SOURCE,SAMPLE)
    def test_child_output_limit(self):
        with self.fake_child("import sys\nsys.stdin.buffer.read()\nprint('x'*9000)\n"):
            with self.assertRaisesRegex(a.YaraError,"worker_reply"):a.run_worker("scan",SOURCE,SAMPLE)
    def test_child_bad_exit(self):
        with self.fake_child("import sys\nsys.stdin.buffer.read()\nsys.exit(4)\n"):
            with self.assertRaisesRegex(a.YaraError,"worker_error"):a.run_worker("scan",SOURCE,SAMPLE)

class WorkerTests(unittest.TestCase):
    def invoke(self,source,data,mode="scan",fake=None):
        input_stream=SimpleNamespace(buffer=io.BytesIO(struct.pack("!II",len(source),len(data))+source+data))
        out=io.StringIO()
        with patch.object(worker,"limits"),patch.object(worker.sys,"argv",["worker",mode]),patch.object(worker.sys,"stdin",input_stream),patch.object(worker.sys,"stdout",out),patch.dict(worker.sys.modules,{"yara":fake}):
            worker.main()
        return json.loads(out.getvalue())
    def fake_engine(self,names):
        class Timeout(Exception):pass
        mock=Mock()
        def match(*,data,timeout,callback,which_callbacks):
            assert data==SAMPLE and timeout==3 and which_callbacks==7
            for name in names:
                if callback({"rule":name,"strings":[SAMPLE],"meta":{"secret":"do not emit"}})==1:break
        mock.match.side_effect=match
        compiler=Mock(return_value=mock)
        return SimpleNamespace(__version__="4.5.4",compile=compiler,CALLBACK_MATCHES=7,CALLBACK_CONTINUE=0,CALLBACK_ABORT=1,TimeoutError=Timeout)
    def test_compiler_flags_and_privacy(self):
        fake=self.fake_engine(["Rule1","Rule2"])
        p=self.invoke(SOURCE,SAMPLE,fake=fake)
        fake.compile.assert_called_once_with(source=SOURCE.decode(),includes=False,error_on_warning=True)
        self.assertEqual(p,{"status":"match","rules":["Rule1","Rule2"],"bounded":False})
    def test_worker_truncates(self):
        fake=self.fake_engine([f"Rule{i}" for i in range(30)])
        p=self.invoke(SOURCE,SAMPLE,fake=fake)
        self.assertEqual(len(p["rules"]),12)
        self.assertTrue(p["bounded"])
    def test_worker_does_not_import_for_forbidden_source(self):
        fake=self.fake_engine([])
        self.assertEqual(self.invoke(b'import "pe"',SAMPLE,fake=fake)["status"],"invalid_input")
        fake.compile.assert_not_called()
    def test_compile_and_version(self):
        fake=self.fake_engine([])
        self.assertEqual(self.invoke(SOURCE,b"",mode="compile",fake=fake),{"status":"ready"})
        fake.__version__="1.0"
        self.assertEqual(self.invoke(SOURCE,b"",mode="compile",fake=fake)["status"],"version_mismatch")

class RealBackendTests(unittest.TestCase):
    def test_actual_child_availability_or_real_match(self):
        # Always exercise real subprocess. On unavailable systems confirm refusal.
        try:engine=a.YaraEngine(SOURCE)
        except a.YaraError as exc:
            self.assertIn(str(exc),("unavailable","version_mismatch"))
            return
        self.assertEqual(engine.scan(SAMPLE).state,"review")
        self.assertEqual(engine.scan(b"benign unrelated bytes").state,"unknown")

    @unittest.skipUnless(importlib.util.find_spec("yara"),"real YARA package not installed")
    def test_real_pinned_backend(self):
        # CI pinned package must actually compile and match.
        engine=a.YaraEngine(SOURCE)
        self.assertEqual(engine.scan(SAMPLE).code,"yara_match")
        self.assertEqual(engine.scan(b"unrelated").code,"yara_no_match")
