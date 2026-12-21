import hashlib,json,os,subprocess,sys,tempfile,unittest
from datetime import datetime,timezone,timedelta
from pathlib import Path
from unittest.mock import patch
from shared.bundles import CONTEXT
from shared.feeds import FeedStore, STATE, LOCK, parse_payload, bounded_bytes
from shared.scanner import scan_file,scan_paths,SkipFile
from desktop.feed_dialog import status_text, choose_import, import_selected
from desktop.i18n import STRINGS
try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
except ImportError:
    Ed25519PrivateKey=None

@unittest.skipIf(Ed25519PrivateKey is None,"optional Ed25519 backend missing")
class FeedTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.store=FeedStore(self.root/"state")
        self.private=Ed25519PrivateKey.generate()
        self.key=self.private.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
        self.pin=hashlib.sha256(self.key).hexdigest()
        self.now=datetime.now(timezone.utc).replace(microsecond=0)
        self.file=self.root/"fixture.txt"
        self.file.write_bytes(b"harmless feed fixture")
        self.digest=hashlib.sha256(self.file.read_bytes()).hexdigest()
        self.payload=(self.digest+"\tTestowy wskaźnik\n").encode()
    def package(self,seq=5,payload=None,start=None,end=None,private=None):
        payload=self.payload if payload is None else payload
        start=start or self.now-timedelta(days=1)
        end=end or self.now+timedelta(days=1)
        d={"format":"paker-indicators-v1","kind":"sha256-tsv","sequence":seq,
           "issued_utc":start.strftime("%Y-%m-%dT%H:%M:%SZ"),"expires_utc":end.strftime("%Y-%m-%dT%H:%M:%SZ"),
           "payload_size":len(payload),"payload_sha256":hashlib.sha256(payload).hexdigest()}
        m=json.dumps(d,separators=(",",":")).encode()
        return m,(private or self.private).sign(CONTEXT+m),payload
    def initial(self,package=None,**kw):
        args=dict(key=self.key,pin=self.pin,floor=5,now=self.now)
        args.update(kw)
        return self.store.install(*(self.package() if package is None else package),**args)
    def test_initial_and_reload(self):
        self.assertIsNone(self.store.load())
        feed=self.initial()
        self.assertEqual(feed.status(self.now),"active")
        self.assertEqual(feed.evidence(self.digest,self.now).state,"review")
        self.assertEqual(feed.evidence("0"*64,self.now).state,"unknown")
        loaded=self.store.load()
        self.assertEqual(loaded.info["sequence"],5)
        self.assertEqual(loaded.hashes,feed.hashes)
        with self.assertRaises(TypeError):loaded.hashes[self.digest]="changed"
    def test_wrong_digest_pin_no_directory(self):
        with self.assertRaises(ValueError):self.initial(pin="0"*64)
        self.assertFalse(self.store.root.exists())
    def test_first_floor(self):
        with self.assertRaises(ValueError):self.initial(floor=6)
        self.assertFalse(self.store.root.exists())
    def test_invalid_payload_no_directory(self):
        for p in (b"",b"not TSV",b"\xff",self.payload*2,(self.digest+"\tbad\u202e").encode()):
            with self.assertRaises(ValueError):self.initial(self.package(payload=p))
            self.assertFalse(self.store.root.exists())
    def test_future_and_expired_not_imported(self):
        for start,end in ((self.now+timedelta(days=1),self.now+timedelta(days=2)),(self.now-timedelta(days=2),self.now)):
            with self.assertRaises(ValueError):self.initial(self.package(start=start,end=end))
            self.assertFalse(self.store.root.exists())
    def test_tampered_signature_and_payload(self):
        m,s,p=self.package()
        for pack in ((m,b"\0"*64,p),(m,s,p+b"x")):
            with self.assertRaises(ValueError):self.initial(pack)
            self.assertFalse(self.store.root.exists())
    def test_rollback_replay_equivocation(self):
        self.initial()
        old=self.store.state.read_bytes()
        for package in (self.package(4),self.package(5),self.package(5,payload=(self.digest+"\tOther\n").encode())):
            with self.assertRaises(ValueError):self.store.install(*package,now=self.now)
            self.assertEqual(self.store.state.read_bytes(),old)
    def test_newer_wrong_key(self):
        self.initial()
        with self.assertRaises(ValueError):self.store.install(*self.package(6,private=Ed25519PrivateKey.generate()),now=self.now)
        with self.assertRaises(ValueError):self.store.install(*self.package(6),key=self.key,pin=self.pin,floor=5,now=self.now)
        self.assertEqual(self.store.load().info["sequence"],5)
    def test_newer_after_expiry(self):
        self.initial()
        next_day=self.now+timedelta(days=1)
        old=self.store.load()
        self.assertEqual(old.evidence(self.digest,next_day).code,"signed_feed_inactive")
        self.assertEqual(old.evidence(self.digest,self.now-timedelta(days=2)).state,"incomplete")
        with self.assertRaises(ValueError):self.store.install(*self.package(4,start=next_day-timedelta(hours=1),end=next_day+timedelta(days=1)),now=next_day)
        new=self.store.install(*self.package(6,start=next_day-timedelta(hours=1),end=next_day+timedelta(days=1)),now=next_day)
        self.assertEqual(new.status(next_day),"active")
        self.assertEqual(self.store.load().info["sequence"],6)
    def test_replacement_failure(self):
        self.initial()
        old=self.store.state.read_bytes()
        with patch("shared.feeds.os.replace",side_effect=OSError("test")):
            with self.assertRaises(OSError):self.store.install(*self.package(6),now=self.now)
        self.assertEqual(self.store.state.read_bytes(),old)
        self.assertEqual(list(self.store.root.iterdir()),[self.store.state])
    def test_lock_refused(self):
        self.initial()
        (self.store.root/LOCK).mkdir()
        with self.assertRaises(FileExistsError):self.store.install(*self.package(6),now=self.now)
        self.assertTrue((self.store.root/LOCK).exists())
        self.assertEqual(self.store.load().info["sequence"],5)
    def test_corrupt_store_rejected(self):
        self.initial()
        self.store.state.write_text('{"schema":1,"schema":1}')
        self.assertEqual(self.store.load().status(),"invalid")
        with self.assertRaises(ValueError):self.store.install(*self.package(6),now=self.now)
        with self.assertRaises(ValueError):self.initial()
    def test_missing_state_not_unconfigured(self):
        self.store.root.mkdir()
        self.assertEqual(self.store.load().status(),"invalid")
        with self.assertRaises(ValueError):self.initial()
    def test_linked_path_rejected(self):
        self.initial()
        target=self.root/"elsewhere"
        self.store.state.rename(target)
        try:self.store.state.symlink_to(target)
        except (OSError,NotImplementedError):self.skipTest("symlink unavailable")
        self.assertEqual(self.store.load().status(),"invalid")
        with self.assertRaises(SkipFile):self.store.install(*self.package(6),now=self.now)
        self.assertTrue(target.is_file())
    def test_scan_paths_and_invalid_state(self):
        feed=self.initial()
        r=list(scan_paths([self.file],signed_feed=feed))[0]
        self.assertEqual(r.state,"review")
        self.assertTrue(any(e.code=="signed_feed_match" for e in r.evidence))
        self.store.state.unlink()
        r=scan_file(self.file,signed_feed=self.store.load())
        self.assertEqual(r.state,"incomplete")
    def test_cli_selected_store(self):
        self.initial()
        cmd=[sys.executable,"-m","shared","--signed-feed-store",str(self.store.root),str(self.file)]
        out=subprocess.run(cmd,cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,timeout=10)
        self.assertEqual(out.returncode,1,out.stderr)
        self.assertIn("signed_feed_match",out.stdout)
        self.store.state.unlink()
        bad=subprocess.run(cmd,cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,timeout=10)
        self.assertEqual(bad.returncode,2)
        self.assertIn("signed_feed_invalid",bad.stdout)
    def test_monitor_uses_feed(self):
        from shared.monitor import FolderMonitor
        watch=self.root/"watch";watch.mkdir()
        f=watch/"fixture.txt";f.write_bytes(self.file.read_bytes())
        mon=FolderMonitor(watch,signed_feed=self.initial())
        events=[]
        for _ in range(2):mon.cycle(lambda k,v:events.append((k,v)))
        results=[v for k,v in events if k=="result"]
        self.assertEqual(len(results),1)
        self.assertEqual(results[0].state,"review")
        self.assertTrue(any(e.code=="signed_feed_match" for e in results[0].evidence))
    def test_status_both_languages(self):
        feed=self.initial()
        for lang in ("pl","en"):
            tr=lambda k: STRINGS[lang][k]
            self.assertIn("5",status_text(tr,feed))
            self.assertIn(self.pin[:12],status_text(tr,feed))
    def test_import_choice_no_file_writes(self):
        tr=lambda k: STRINGS["pl"][k]
        with patch("desktop.feed_dialog.messagebox.askyesno",return_value=False):
            self.assertIsNone(choose_import(None,tr,self.store))
        self.assertFalse(self.store.root.exists())
    def test_import_selected(self):
        p=self.package()
        paths=[]
        for i,b in enumerate(p):
            f=self.root/str(i);f.write_bytes(b);paths.append(str(f))
        keyfile=self.root/"key";keyfile.write_bytes(self.key)
        feed=import_selected(self.store,(paths,dict(key=str(keyfile),pin=self.pin,floor=5)))
        self.assertEqual(feed.info["sequence"],5)

class PayloadTests(unittest.TestCase):
    def test_crlf_and_comments(self):
        digest="a"*64
        self.assertEqual(parse_payload(("# comment\r\n"+digest+"\tlabel\r\n").encode())[digest],"label")
    def test_strict_labels(self):
        for label in (""," "," a","a ","a\x00b","a\u2028b","x"*161):
            with self.assertRaises(ValueError):parse_payload(("a"*64+"\t"+label).encode())
    def test_row_limit(self):
        with patch("shared.feeds.MAX_ROWS",1):
            with self.assertRaises(ValueError):parse_payload(("a"*64+"\tx\n"+"b"*64+"\ty").encode())
    def test_bounded_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"f";p.write_bytes(b"123")
            with self.assertRaises(ValueError):bounded_bytes(p,2)

class FeedUIStateTests(unittest.TestCase):
    def fake(self):
        import queue
        from desktop.app import App
        from unittest.mock import Mock
        w=App.__new__(App)
        w.clam_update_stop=None;w.clam_connecting=False
        w.root=Mock()
        w.closing=w.running=w.yara_busy=w.isolation_busy=w.feed_busy=False
        w.monitor_window=None
        w.feed_store=Mock()
        w.feed=None
        w.pending=queue.Queue(maxsize=128)
        w.tr=lambda k: STRINGS["pl"].get(k,k)
        w.update_status=Mock()
        return w
    def test_ui_cancel_and_busy(self):
        app=self.fake()
        with patch("desktop.app.choose_import",return_value=None) as choose,patch("desktop.app.threading.Thread") as thread:
            app.running=True
            app.load_feed()
            choose.assert_not_called()
            app.running=False
            app.load_feed()
            choose.assert_called_once()
            thread.assert_not_called()
            self.assertFalse(app.feed_busy)
    def test_ui_failed_import_reloads_state(self):
        from shared.feeds import FeedSnapshot
        app=self.fake()
        app.feed_store.load.return_value=FeedSnapshot()
        with patch("desktop.app.choose_import",return_value=([],{})),patch("desktop.app.threading.Thread") as thread,patch("desktop.app.import_selected",side_effect=ValueError("invalid_signature")),patch("desktop.app.messagebox") as box:
            app.load_feed()
            self.assertTrue(app.feed_busy)
            thread.call_args.kwargs["target"]()
            app.poll()
            self.assertFalse(app.feed_busy)
            self.assertEqual(app.feed.status(),"invalid")
            box.showwarning.assert_called_once()
    def test_cli_separate_mode(self):
        out=subprocess.run([sys.executable,"-m","shared","--scam-stdin","--signed-feed-store","test"],cwd=Path(__file__).resolve().parents[1],input="hi",capture_output=True,text=True,timeout=10)
        self.assertEqual(out.returncode,2)
        self.assertIn("separate analysis mode",out.stderr)
