"""Network integration regression: no public network, no real threat data."""
import hashlib,json,os,queue,socket,ssl,subprocess,sys,tempfile,threading,time,unittest
from datetime import datetime,timezone,timedelta
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from unittest.mock import Mock,patch
from shared.feed_transport import https_url,_global,_fetch,download,DownloadError
from shared.feed_update import update_feed,base_url
from shared.bundles import CONTEXT
from shared.feeds import FeedStore
from shared.cert_feed import (parse_domains,CertSnapshot,inspect_with_cert,inspect_message_with_cert,fetch_cert,FRESH_SECONDS,SOURCE)
from shared.url_ai import UrlModel,FEATURES
from desktop.cert_session import CertSession
from desktop.i18n import STRINGS,NETWORK_PL,NETWORK_EN
try:
    from cryptography.hazmat.primitives import serialization,hashes
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography import x509
    from cryptography.x509.oid import NameOID
except ImportError:
    Ed25519PrivateKey=None

class TransportTests(unittest.TestCase):
    def test_allowed_url(self):
        self.assertEqual(https_url("https://UPDATES.example.org/data/"),"https://updates.example.org/data/")
        self.assertEqual(base_url("https://updates.example.org/"),"https://updates.example.org/")
    def test_disallowed_url(self):
        for raw in ("http://example.org/a","https://user@example.org/","https://example.org:443/","https://example.org/a?x=1",
                    "https://example.org/#x","https://example.org/a/../","https://example.org/a/./","https://example.org/%2f",
                    "https://example.org//x","https://127.1/","https://[::1]/","https://127.0.0.1/","https://printer.local/",
                    "https://localhost/","https://example.org\\a","https://example.org/\n","https://example.org./",
                    "https://example.org/white space","https://bücher.example.org/","file:///tmp/x"):
            with self.subTest(raw=raw),self.assertRaises(DownloadError):https_url(raw)
        with self.assertRaises(DownloadError):base_url("https://example.org/base")
    def test_global_addresses(self):
        for ip in ("127.0.0.1","10.0.0.1","192.168.10.1","169.254.169.254","100.64.0.1","::1","fc00::1","fe80::1","224.0.0.1","ff02::1","::ffff:127.0.0.1"):
            self.assertFalse(_global(ip),ip)
        self.assertTrue(_global("8.8.8.8"))
        self.assertTrue(_global("2606:4700:4700::1111"))
    def test_private_dns_never_connect(self):
        from shared.feed_transport import _connect
        with patch("shared.feed_transport.socket.getaddrinfo",return_value=[(socket.AF_INET,socket.SOCK_STREAM,6,"",("127.0.0.1",443))]),patch("shared.feed_transport.socket.socket") as sock:
            with self.assertRaises(DownloadError):_connect("example.org",ssl.create_default_context())
            sock.assert_not_called()
    def test_worker_stopped_before_spawn(self):
        stop=threading.Event();stop.set()
        with patch("shared.feed_transport.subprocess.Popen") as pop:
            with self.assertRaisesRegex(DownloadError,"cancelled"):download("https://example.org/test",10,stop=stop)
            pop.assert_not_called()
    def test_wall_timeout_kills_worker(self):
        process=Mock()
        process.poll.return_value=None
        now=iter([0.,26.])
        with patch("shared.feed_transport.subprocess.Popen",return_value=process),patch("shared.feed_transport.time.monotonic",side_effect=lambda:next(now)):
            with self.assertRaisesRegex(DownloadError,"timeout"):download("https://example.org/test",10)
        process.kill.assert_called_once()
        process.communicate.assert_called_once()
    def test_worker_protocol(self):
        proc=Mock();proc.returncode=0;proc.poll.return_value=0;proc.communicate.return_value=(b"abc",None)
        with patch("shared.feed_transport.subprocess.Popen",return_value=proc) as pop:
            self.assertEqual(download("https://example.org/data",3),b"abc")
            cmd=pop.call_args.args[0]
            self.assertIn("-I",cmd)
            self.assertEqual(cmd[-2:],["https://example.org/data","3"])
            with self.assertRaises(DownloadError):download("https://example.org/data",2)
    def test_child_rejects_bad_url(self):
        import shared.feed_transport as tr
        result=subprocess.run([sys.executable,"-I",tr.__file__,"http://127.0.0.1/", "32"],capture_output=True,timeout=10)
        self.assertEqual(result.returncode,2)
        self.assertEqual(result.stdout,b"")
        self.assertEqual(result.stderr,b"")

@unittest.skipIf(Ed25519PrivateKey is None,"cryptography missing")
class LocalTLSTests(unittest.TestCase):
    """Real loopback TLS/HTTP with ephemeral certificate; no production bypass."""
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        cls.base=Path(cls.tmp.name)
        key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
        name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,"fixture.example.org")])
        now=datetime.now(timezone.utc)
        cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
              .serial_number(x509.random_serial_number()).not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=1))
              .add_extension(x509.SubjectAlternativeName([x509.DNSName("fixture.example.org")]),False)
              .add_extension(x509.BasicConstraints(ca=True,path_length=None),True).sign(key,hashes.SHA256()))
        cls.crt=cls.base/"test.crt";cls.key=cls.base/"test.key"
        cls.crt.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
        cls.key.write_bytes(key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
        cls.requests=[]
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*args):pass
            def do_GET(self):
                cls.requests.append((self.path,dict(self.headers)))
                if self.path=="/redirect":
                    self.send_response(301);self.send_header("Location","https://evil.example.org/");self.end_headers();return
                self.send_response(200)
                if self.path=="/chunked":
                    self.send_header("Transfer-Encoding","chunked");self.end_headers();self.wfile.write(b"3\r\nabc\r\n0\r\n\r\n");return
                if self.path=="/no-length":
                    self.end_headers();self.wfile.write(b"abc");return
                if self.path=="/ambiguous":
                    self.send_header("Transfer-Encoding","chunked")
                if self.path=="/gzip":
                    self.send_header("Content-Encoding","gzip")
                if self.path=="/duplicate":
                    self.send_header("Content-Length","3")
                self.send_header("Content-Length","5" if self.path=="/short" else "3")
                self.end_headers()
                self.wfile.write(b"abc")
        cls.server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.load_cert_chain(cls.crt,cls.key)
        cls.server.socket=ctx.wrap_socket(cls.server.socket,server_side=True)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join(timeout=3);cls.tmp.cleanup()
    def fetch(self,path,limit=10,*,trust=True,host="fixture.example.org"):
        ctx=ssl.create_default_context(cafile=str(self.crt)) if trust else ssl.create_default_context()
        port=self.server.server_port
        # The test alone supplies a loopback socket; production _connect is
        # separately checked to reject private DNS answers.
        def loopback(hostname,context):
            raw=socket.create_connection(("127.0.0.1",port),timeout=2)
            try:return context.wrap_socket(raw,server_hostname=hostname)
            except Exception:
                raw.close();raise
        with patch("shared.feed_transport._connect",side_effect=loopback),patch("shared.feed_transport.ssl.create_default_context",return_value=ctx):
            return _fetch("https://"+host+path,limit)
    def test_tls_content_length(self):
        self.assertEqual(self.fetch("/valid"),b"abc")
        path,headers=self.requests[-1]
        self.assertEqual(path,"/valid")
        self.assertEqual(headers["Accept-Encoding"],"identity")
        self.assertNotIn("Cookie",headers)
        self.assertNotIn("Authorization",headers)
    def test_real_chunked(self):
        self.assertEqual(self.fetch("/chunked"),b"abc")
    def test_redirect_refused(self):
        before=len(self.requests)
        with self.assertRaises(DownloadError):self.fetch("/redirect")
        self.assertEqual(len(self.requests),before+1)
    def test_framing_limits(self):
        for path,limit in (("/short",10),("/valid",2),("/no-length",10),("/ambiguous",10),("/duplicate",10),("/gzip",10),("/chunked",2)):
            with self.subTest(path=path),self.assertRaises((DownloadError, OSError)):self.fetch(path,limit)
    def test_untrusted_certificate_and_wrong_host(self):
        with self.assertRaises(ssl.SSLError):self.fetch("/valid",trust=False)
        with self.assertRaises(ssl.SSLError):self.fetch("/valid",host="other.example.org")

class CertTests(unittest.TestCase):
    def setUp(self):
        self.snapshot=CertSnapshot(parse_domains(b"bad.example.org\r\nwww.other.example.org\nXN--BCHER-KVA.example.org\n"),time.monotonic())
        self.model=UrlModel(tuple([0.0]*len(FEATURES)),-10,.2,.5)
    def test_exact_and_subdomains(self):
        for u in ("https://bad.example.org/","https://WWW.bad.example.org./x","https://x.www.other.example.org/","https://xn--bcher-kva.example.org/"):
            r=inspect_with_cert(u,self.snapshot,enabled=True,model=self.model)
            self.assertEqual(r["cert_list"],"match");self.assertEqual(r["status"],"high_signal")
            self.assertLess(r["score"],.2)
    def test_no_parent_suffix_or_userinfo_match(self):
        for u in ("https://example.org/","https://notbad.example.org/","https://bad.example.org.example.com/","https://bad.example.org@normal.example.org/","https://other.example.org/"):
            self.assertEqual(inspect_with_cert(u,self.snapshot,enabled=True,model=self.model)["cert_list"],"no_match")
    def test_unsupported_host(self):
        for u in ("https://bücher.example.org/","https://192.0.2.1/"):
            self.assertEqual(inspect_with_cert(u,self.snapshot,enabled=True,model=self.model)["cert_list"],"not_applicable")
    def test_stale_and_off_and_unavailable(self):
        u="https://bad.example.org/"
        stale=CertSnapshot(self.snapshot.domains,time.monotonic()-FRESH_SECONDS)
        for enabled,snap,expected in ((False,self.snapshot,"off"),(True,None,"unavailable"),(True,stale,"stale")):
            r=inspect_with_cert(u,snap,enabled=enabled,model=self.model)
            self.assertEqual(r["cert_list"],expected)
            self.assertEqual(r["status"],"low_signal")
    def test_domain_list_strict(self):
        for p in (b"",b"\xff",b"https://example.org\n",b"*.example.org\n",b"192.0.2.1\n",
                  b"example.org:443\n",b"example..org\n",b"example.org\tbad\n",b"example.org\n\n",
                  "bücher.example.org\n".encode(),b"<html>"):
            with self.subTest(payload=p),self.assertRaises(ValueError):parse_domains(p)
        with patch("shared.cert_feed.MAX_DOMAINS",1):
            with self.assertRaises(ValueError):parse_domains(b"a.example.org\nb.example.org\n")
    def test_message_link_and_no_raw_echo(self):
        with patch("socket.getaddrinfo",side_effect=AssertionError),patch("socket.socket",side_effect=AssertionError):
            r=inspect_message_with_cert("Zobacz https://bad.example.org/?private=secret oraz https://example.org.",self.snapshot,enabled=True)
        self.assertEqual(r["status"],"strong_signals")
        self.assertEqual((r["cert_matches"],r["cert_checked"]),(1,2))
        self.assertNotIn("bad.example.org",json.dumps(r))
        self.assertNotIn("secret",json.dumps(r))
        self.assertFalse(r["network_used"])
    def test_message_limit_and_no_upload(self):
        raw=" ".join("https://example.org/" for _ in range(20))+" https://bad.example.org/"
        r=inspect_message_with_cert(raw,self.snapshot,enabled=True)
        self.assertTrue(r["cert_truncated"]);self.assertEqual(r["cert_checked"],20)
        self.assertEqual(r["cert_matches"],0)
    def test_fetch_only_fixed_source(self):
        with patch("shared.cert_feed.download",return_value=b"bad.example.org\n") as get:
            r=fetch_cert()
            self.assertEqual(r.domains,frozenset({"bad.example.org"}))
            self.assertEqual(get.call_args.args[0],SOURCE)

@unittest.skipIf(Ed25519PrivateKey is None,"cryptography missing")
class SignedRemoteTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.store=FeedStore(Path(self.tmp.name)/"store")
        self.key=Ed25519PrivateKey.generate()
        self.pub=self.key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
        self.pin=hashlib.sha256(self.pub).hexdigest()
        self.now=datetime.now(timezone.utc).replace(microsecond=0)
        self.base="https://updates.example.org/"
        self.old=self.package(5)
    def package(self,seq,payload=None,start=None,end=None):
        data=payload if payload is not None else (hashlib.sha256(b"benign").hexdigest()+"\tfixture\n").encode()
        d={"format":"paker-indicators-v1","kind":"sha256-tsv","sequence":seq,
           "issued_utc":(start or self.now-timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "expires_utc":(end or self.now+timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "payload_size":len(data),"payload_sha256":hashlib.sha256(data).hexdigest()}
        m=json.dumps(d).encode();return m,self.key.sign(CONTEXT+m),data
    def install(self):
        self.store.install(*self.old,key=self.pub,pin=self.pin,floor=5,now=self.now)
    def test_unconfigured_never_network(self):
        with patch("shared.feed_update.download") as get:
            with self.assertRaises(ValueError):update_feed(self.store,self.base,now=self.now)
            get.assert_not_called()
    def test_update_verified(self):
        self.install();new=self.package(6)
        with patch("shared.feed_update.download",side_effect=new) as get:
            result=update_feed(self.store,self.base,now=self.now)
        self.assertEqual(result.status,"updated");self.assertEqual(self.store.load().info["sequence"],6)
        self.assertEqual([x.args[0] for x in get.call_args_list],[self.base+"manifest.json",self.base+"manifest.sig",self.base+"indicators.tsv"])
        self.assertEqual(get.call_args_list[-1].args[1],len(new[2]))
    def test_unchanged_no_payload_no_write(self):
        self.install();old=self.store.state.read_bytes()
        with patch("shared.feed_update.download",side_effect=self.old[:2]) as get:
            result=update_feed(self.store,self.base,now=self.now)
        self.assertEqual(result.status,"unchanged");self.assertEqual(get.call_count,2);self.assertEqual(self.store.state.read_bytes(),old)
    def test_invalid_signature_never_payload(self):
        self.install();new=self.package(6)
        with patch("shared.feed_update.download",side_effect=(new[0],b"0"*64)) as get:
            with self.assertRaises(ValueError):update_feed(self.store,self.base,now=self.now)
        self.assertEqual(get.call_count,2);self.assertEqual(self.store.load().info["sequence"],5)
    def test_rollback_expired_and_equivocation(self):
        self.install()
        for pack in (self.package(4),self.package(6,end=self.now,start=self.now-timedelta(days=1)),self.package(5,payload=b"b"*64+b"\tx\n")):
            with patch("shared.feed_update.download",side_effect=pack[:2]) as get:
                with self.assertRaises(ValueError):update_feed(self.store,self.base,now=self.now)
                self.assertEqual(get.call_count,2)
        self.assertEqual(self.store.load().info["sequence"],5)
    def test_tampered_payload_and_transport_failure(self):
        self.install();old=self.store.state.read_bytes();m,s,p=self.package(6)
        for side in ((m,s,b"x"*len(p)),(m,s,DownloadError("failure"))):
            with patch("shared.feed_update.download",side_effect=side):
                with self.assertRaises(ValueError):update_feed(self.store,self.base,now=self.now)
            self.assertEqual(self.store.state.read_bytes(),old)
    def test_local_pin_change_refused(self):
        self.install();p=self.package(6)
        with self.assertRaises(ValueError):self.store.install(*p,expected_pin="0"*64,now=self.now)
        self.assertEqual(self.store.load().info["sequence"],5)
    def test_cancel_before_network(self):
        self.install();stop=threading.Event();stop.set()
        with patch("shared.feed_update.download") as get:
            with self.assertRaises(DownloadError):update_feed(self.store,self.base,now=self.now,stop=stop)
            get.assert_not_called()
    def test_invalid_store_cli_no_network(self):
        result=subprocess.run([sys.executable,"-m","shared","--update-signed-feed",self.base,"--signed-feed-store",str(self.store.root)],cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,timeout=10)
        self.assertEqual(result.returncode,2)
        self.assertIn("update_failed",result.stdout)
        self.assertNotIn(self.base,result.stdout+result.stderr)

class SessionTests(unittest.TestCase):
    def test_off_no_download_and_replacement(self):
        session=CertSession()
        a=CertSnapshot(frozenset({"a.example.org"}),time.monotonic())
        b=CertSnapshot(frozenset({"b.example.org"}),time.monotonic())
        with patch("desktop.cert_session.fetch_cert",side_effect=[a,b]) as fetch:
            session.tick();fetch.assert_not_called()
            session.enable();session._thread.join(timeout=2);session.tick()
            self.assertEqual(session.snapshot,a)
            session.next_due=0;session.tick();session._thread.join(timeout=2);session.tick()
            self.assertEqual(session.snapshot,b);self.assertNotIn("a.example.org",session.snapshot.domains)
            session.disable();session.tick();self.assertIsNone(session.snapshot);self.assertEqual(fetch.call_count,2)
    def test_disable_discards_inflight(self):
        session=CertSession();started=threading.Event()
        a=CertSnapshot(frozenset({"a.example.org"}),time.monotonic())
        def run(*,stop):
            started.set();stop.wait(timeout=2);return a
        with patch("desktop.cert_session.fetch_cert",side_effect=run):
            session.enable();self.assertTrue(started.wait(timeout=2));session.disable();session._thread.join(timeout=2);session.tick()
            self.assertIsNone(session.snapshot);self.assertEqual(session.status(),"off")
    def test_failed_refresh_marks_failure(self):
        session=CertSession();a=CertSnapshot(frozenset({"a.example.org"}),time.monotonic()-FRESH_SECONDS)
        with patch("desktop.cert_session.fetch_cert",side_effect=[a,DownloadError("failure")]):
            session.enable();session._thread.join(timeout=2);session.tick()
            session.next_due=0;session.tick();session._thread.join(timeout=2);session.tick()
            self.assertTrue(session.failed)
            self.assertEqual(session.status(),"stale")
    def test_locales(self):
        self.assertEqual(set(NETWORK_PL),set(NETWORK_EN))
        for lang,d in (("pl",NETWORK_PL),("en",NETWORK_EN)):
            for k,v in d.items():self.assertEqual(STRINGS[lang][k],v)

class NetworkUIStateTests(unittest.TestCase):
    def fake(self):
        from desktop.app import App
        from desktop.auto_setup import SetupOptions
        app=App.__new__(App)
        app.clam_update_stop=None;app.clam_connecting=False
        app.root=Mock()
        app.running=app.isolation_busy=app.yara_busy=app.feed_busy=app.closing=False
        app.monitor_window=None
        app.feed_store=Mock()
        app.feed_store.load.return_value=Mock(info={"sequence":5,"expires_utc":"2026-12-21T00:00:00Z","key_sha256":"a"*64},hashes={},status=Mock(return_value="active"))
        app.feed_network_stop=None
        app.cert=Mock(enabled=False)
        app.pending=queue.Queue()
        app.tr=lambda k: STRINGS["pl"].get(k,k)
        app.update_status=Mock();app.cert_status=Mock()
        app.auto_options=SetupOptions();app.store=Mock()
        return app
    def test_explicit_warning_list_consent(self):
        app=self.fake()
        with patch("desktop.app.messagebox.askyesno",return_value=False):
            app.toggle_cert();app.cert.enable.assert_not_called()
        with patch("desktop.app.messagebox.askyesno",return_value=True):
            app.toggle_cert();app.cert.enable.assert_called_once()
        app.cert.enabled=True
        app.toggle_cert();app.cert.disable.assert_called_once()
    def test_signed_requires_local_pin(self):
        app=self.fake();app.feed_store.load.return_value=None
        with patch("desktop.app.messagebox.showwarning") as notice,patch("desktop.app.simpledialog.askstring") as ask,patch("desktop.app.threading.Thread") as thread:
            app.update_remote_feed();notice.assert_called_once();ask.assert_not_called();thread.assert_not_called()
    def test_signed_explicit_consent(self):
        app=self.fake()
        with patch("desktop.app.simpledialog.askstring",return_value="https://updates.example.org/"),patch("desktop.app.messagebox.askyesno",return_value=False),patch("desktop.app.threading.Thread") as thread:
            app.update_remote_feed();thread.assert_not_called()
            self.assertFalse(app.feed_busy)
    def test_signed_worker_and_cancel(self):
        app=self.fake()
        with patch("desktop.app.simpledialog.askstring",return_value="https://updates.example.org/"),patch("desktop.app.messagebox.askyesno",return_value=True),patch("desktop.app.threading.Thread") as thread,patch("desktop.app.update_feed",side_effect=DownloadError("cancelled")),patch("desktop.app.messagebox.showwarning") as warn:
            app.update_remote_feed()
            self.assertTrue(app.feed_busy)
            app.cancel_feed_update()
            self.assertTrue(app.feed_network_stop.is_set())
            thread.call_args.kwargs["target"]()
            app.poll()
            self.assertFalse(app.feed_busy)
            self.assertIsNone(app.feed_network_stop)
            warn.assert_called_once()
    def test_cli_separation(self):
        p=subprocess.run([sys.executable,"-m","shared","--update-signed-feed","https://updates.example.org/","--signed-feed-store","test","--url-stdin"],cwd=Path(__file__).resolve().parents[1],input="https://example.org/",capture_output=True,text=True,timeout=10)
        self.assertEqual(p.returncode,2)
        self.assertIn("requires --signed-feed-store alone",p.stderr)
