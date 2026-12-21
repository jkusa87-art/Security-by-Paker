"""Offline publication guard: never use a real publisher's key or live feed."""
import hashlib
import unittest
from pathlib import Path
import tempfile
from unittest.mock import patch
from dev.sign_android_feed import main
from dev.sign_android_feed import (
    check_digest, check_transition, envelope, read_bounded, verify_existing,
    MAX_SEQUENCE, MAX_ENVELOPE,
)
try:
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.exceptions import InvalidSignature
except ImportError:
    ec = None

PAYLOAD=b"c"*64+b"\tFixture review\n"

def digest(data):
    return hashlib.sha256(data).hexdigest()

class PublicationInputTests(unittest.TestCase):
    def test_exact_review_pin(self):
        check_digest(PAYLOAD,digest(PAYLOAD).upper(),"reviewed")
        for value in ("", "f"*64, " "*64, digest(PAYLOAD)+"\n"):
            with self.assertRaises(ValueError):
                check_digest(PAYLOAD,value,"reviewed")
        with self.assertRaises(ValueError):
            check_digest(PAYLOAD+b"x",digest(PAYLOAD),"reviewed")

    def test_bounded_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"test"
            p.write_bytes(b"abc")
            self.assertEqual(read_bounded(p,3),b"abc")
            with self.assertRaises(ValueError):read_bounded(p,2)
            p.write_bytes(b"")
            with self.assertRaises(ValueError):read_bounded(p,3)

    def test_initial_must_be_one(self):
        check_transition(1,1800000000,None,initial=True)
        for seq in (0,2,MAX_SEQUENCE+1):
            with self.assertRaises(ValueError):
                check_transition(seq,1800000000,None,initial=True)
        with self.assertRaises(ValueError):
            check_transition(1,1800000000,None,initial=False)

@unittest.skipIf(ec is None, "cryptography unavailable")
class PublicationSignatureTests(unittest.TestCase):
    def setUp(self):
        self.key=ec.generate_private_key(ec.SECP256R1())
        self.raw=envelope(PAYLOAD,self.key,7,1700000000,1700003600)

    def verify(self,raw):
        return verify_existing(raw,self.key.public_key(),digest(raw))

    def test_expired_predecessor_preserves_floor(self):
        old=self.verify(self.raw)
        self.assertEqual(old.sequence,7)
        self.assertEqual(old.payload_sha256,digest(PAYLOAD))
        check_transition(8,1800000000,old,initial=False)
        for seq in (1,6,7,9):
            with self.assertRaises(ValueError):
                check_transition(seq,1800000000,old,initial=False)
        with self.assertRaises(ValueError):
            check_transition(8,1699999999,old,initial=False)
        with self.assertRaises(ValueError):
            check_transition(1,1800000000,old,initial=True)

    def test_wrong_predecessor_identity(self):
        with self.assertRaises(ValueError):
            verify_existing(self.raw,self.key.public_key(),"f"*64)
        other=ec.generate_private_key(ec.SECP256R1())
        with self.assertRaises(InvalidSignature):
            verify_existing(self.raw,other.public_key(),digest(self.raw))

    def test_modified_bytes_rejected_even_with_matching_digest(self):
        raw=bytearray(self.raw)
        raw[33]^=1
        with self.assertRaises(InvalidSignature):self.verify(bytes(raw))
        for malformed in (self.raw[:-1],self.raw+b"x",b"x"*MAX_ENVELOPE+b"x",b""):
            with self.assertRaises(ValueError):self.verify(malformed)

    def test_cli_initial_and_update(self):
        from cryptography.hazmat.primitives import serialization
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            tsv=root/"reviewed.tsv"
            tsv.write_bytes(PAYLOAD)
            pem=root/"fixture-key.pem"
            pem.write_bytes(self.key.private_bytes(serialization.Encoding.PEM,
                serialization.PrivateFormat.PKCS8,serialization.BestAvailableEncryption(b"fixture-only")))
            spki=self.key.public_key().public_bytes(serialization.Encoding.DER,
                serialization.PublicFormat.SubjectPublicKeyInfo)
            args=["sign_android_feed.py","--reviewed-tsv",str(tsv),
                  "--reviewed-tsv-sha256",digest(PAYLOAD),"--encrypted-key",str(pem),
                  "--expected-spki-sha256",digest(spki)]
            first=root/"first.phf"
            next_file=root/"next.phf"
            def invoke(extra):
                with patch("sys.argv",args+extra),patch("getpass.getpass",return_value="fixture-only"):
                    main()
            first_args=["--initial","--sequence","1","--output",str(first)]
            invoke(first_args)
            self.assertEqual(self.verify(first.read_bytes()).sequence,1)
            original=first.read_bytes()
            with self.assertRaises(FileExistsError):invoke(first_args)
            self.assertEqual(first.read_bytes(),original)
            next_args=["--previous-feed",str(first),"--previous-feed-sha256",digest(original),
                       "--sequence","2","--output",str(next_file)]
            invoke(next_args)
            self.assertEqual(self.verify(next_file.read_bytes()).sequence,2)
            invalid=root/"invalid.phf"
            with self.assertRaises(ValueError):
                invoke(["--previous-feed",str(first),"--previous-feed-sha256",digest(original),
                        "--sequence","1","--output",str(invalid)])
            self.assertFalse(invalid.exists())

    def test_next_envelope(self):
        old=self.verify(self.raw)
        updated=PAYLOAD.replace(b"Fixture",b"Reviewed")
        check_transition(8,1800000000,old,initial=False)
        new=self.verify(envelope(updated,self.key,8,1800000000,1800003600))
        self.assertEqual(new.sequence,8)
        self.assertEqual(new.payload_sha256,digest(updated))

if __name__=="__main__":
    unittest.main()
