"""Publisher format and production-policy contracts; Java tests verify actual signatures."""
import struct
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from dev.sign_android_feed import envelope, validate_payload, MAX_PAYLOAD
try:
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec
except ImportError:
    ec = None
ROOT=Path(__file__).resolve().parents[1]
APP=ROOT/"android/app/src/main"
JAVA=APP/"java/io/github/jkusa87art/security"
VALID=b"a"*64+b"\tFixture review\n"

class SignedFeedContract(unittest.TestCase):
    def test_strict_payload(self):
        validate_payload(VALID)
        for raw in (b"", VALID+VALID, VALID[:-1], VALID.replace(b"a",b"A"), VALID.replace(b"review",b"\x00"), b"x"*(MAX_PAYLOAD+1), VALID.replace(b"review","\u202e".encode())):
            with self.subTest(length=len(raw)),self.assertRaises(ValueError):validate_payload(raw)
    @unittest.skipIf(ec is None,"cryptography unavailable")
    def test_real_publisher_signature(self):
        key=ec.generate_private_key(ec.SECP256R1())
        raw=envelope(VALID,key,7,1800000000,1800003600)
        self.assertEqual(struct.unpack(">IqqqI",raw[:32]),(0x50484631,7,1800000000,1800003600,len(VALID)))
        end=32+len(VALID)
        self.assertEqual(struct.unpack(">H",raw[end:end+2])[0],len(raw)-end-2)
        key.public_key().verify(raw[end+2:],raw[:end],ec.ECDSA(hashes.SHA256()))
        for seq,issued,expires in ((0,1,2),(1,3,2),(1,1,14*86400+2)):
            with self.assertRaises(ValueError):envelope(VALID,key,seq,issued,expires)
    def test_gate_and_transport(self):
        policy=(JAVA/"SignedFeedPolicy.java").read_text()
        self.assertIn('PUBLIC_SPKI_BASE64=""',policy)
        download=(JAVA/"SignedFeedDownload.java").read_text()
        for item in ('!SignedFeedPolicy.configured()','setInstanceFollowRedirects(false)','Proxy.NO_PROXY','setRequestMethod("GET")','SignedHashFeed.readBounded','30_000'):
            self.assertIn(item,download)
        self.assertNotIn('setDoOutput',download)
    def test_localization_and_wiring(self):
        def keys(locale):return {e.get("name") for e in ET.parse(APP/"res"/locale/"signed_feed.xml").getroot()}
        self.assertEqual(keys("values"),keys("values-pl"))
        src=(JAVA/"MainActivity.java").read_text()
        for item in ("signedFeed=new SignedFeedView","signedFeed.activeHashes()","signedFeed.start()","signedFeed.hide()","signedFeed.close()"):
            self.assertIn(item,src)
        view=(JAVA/"SignedFeedView.java").read_text()
        self.assertIn('enabled=preferences.edit().putBoolean("enabled",true).commit()',view)
        self.assertIn('snapshot.active(now())?snapshot.hashes:Collections.emptyMap()',view)
