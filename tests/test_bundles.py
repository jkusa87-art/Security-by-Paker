import hashlib,json,unittest
from datetime import datetime, timezone
from shared.bundles import verify_indicators,CONTEXT
try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
except ImportError:
    Ed25519PrivateKey=None

@unittest.skipIf(Ed25519PrivateKey is None,"optional Ed25519 test backend missing")
class BundleTests(unittest.TestCase):
    def setUp(self):
        self.private=Ed25519PrivateKey.generate()
        self.key=self.private.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
        self.fp=hashlib.sha256(self.key).hexdigest()
        self.payload=b"# harmless fixture\n"
        self.now=datetime(2026,12,20,tzinfo=timezone.utc)
        self.d={"format":"paker-indicators-v1","kind":"sha256-tsv","sequence":2,
                "issued_utc":"2026-12-19T00:00:00Z","expires_utc":"2026-12-21T00:00:00Z",
                "payload_size":len(self.payload),"payload_sha256":hashlib.sha256(self.payload).hexdigest()}
    def verify(self,**changes):
        m=json.dumps(self.d,separators=(",",":")).encode()
        args={"manifest":m,"signature":self.private.sign(CONTEXT+m),"key":self.key,"expected_key_sha256":self.fp,
              "payload":self.payload,"min_sequence":2,"now":self.now}
        args.update(changes)
        return verify_indicators(**args)
    def test_valid(self):
        self.assertEqual(self.verify()["status"],"verified_signature_and_payload")
        self.assertFalse(self.verify()["imported"])
    def test_tampered_signature(self):
        with self.assertRaises(ValueError):self.verify(signature=b"\0"*64)
    def test_mismatch_key(self):
        with self.assertRaises(ValueError):self.verify(expected_key_sha256="0"*64)
    def test_tampered_payload(self):
        with self.assertRaises(ValueError):self.verify(payload=b"!"*len(self.payload))
    def test_rollback(self):
        with self.assertRaises(ValueError):self.verify(min_sequence=3)
    def test_expired(self):
        with self.assertRaises(ValueError):self.verify(now=datetime(2026,12,21,tzinfo=timezone.utc))
    def test_future(self):
        with self.assertRaises(ValueError):self.verify(now=datetime(2026,12,18,tzinfo=timezone.utc))
    def test_wrong_kind(self):
        self.d["kind"]="binary-update"
        with self.assertRaises(ValueError):self.verify()
    def test_duplicate_key(self):
        m=b'{"format":"paker-indicators-v1","format":"duplicated"}'
        with self.assertRaises(ValueError):self.verify(manifest=m,signature=self.private.sign(CONTEXT+m))
    def test_long_lifetime(self):
        self.d["expires_utc"]="2027-12-21T00:00:00Z"
        with self.assertRaises(ValueError):self.verify()

    def test_cli_valid_and_tampered(self):
        import subprocess,sys,tempfile
        from pathlib import Path
        m=json.dumps(self.d,separators=(",",":")).encode()
        # Real-clock-compatible short lifetime independent of fixture now.
        from datetime import timedelta
        self.d["issued_utc"]=(datetime.now(timezone.utc)-timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.d["expires_utc"]=(datetime.now(timezone.utc)+timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        m=json.dumps(self.d,separators=(",",":")).encode()
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for name,data in (("manifest",m),("sig",self.private.sign(CONTEXT+m)),("key",self.key),("payload",self.payload)):
                (root/name).write_bytes(data)
            cmd=[sys.executable,"-m","shared","--verify-indicators",str(root/"manifest"),"--signature",str(root/"sig"),
                 "--public-key",str(root/"key"),"--payload",str(root/"payload"),"--key-sha256",self.fp,"--min-sequence","2"]
            ok=subprocess.run(cmd,cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,timeout=10)
            self.assertEqual(ok.returncode,0,ok.stderr)
            self.assertFalse(json.loads(ok.stdout)["imported"])
            (root/"payload").write_bytes(b"corrupted")
            bad=subprocess.run(cmd,cwd=Path(__file__).resolve().parents[1],capture_output=True,text=True,timeout=10)
            self.assertEqual(bad.returncode,2)
            self.assertEqual(json.loads(bad.stdout)["status"],"unverified")
