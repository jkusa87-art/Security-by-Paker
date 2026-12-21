"""Only synthetic credentials. Never open a real password store."""
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from shared import vault as v
from desktop.i18n import STRINGS

MASTER="fictional-master-passphrase-only"
ENTRY={"title":"FIKCYJNY wpis","username":"sample-user","site":"https://example.invalid","password":"synthetic-secret-ONLY-123"}
ENTRIES=[ENTRY]
@unittest.skipUnless(v.backend_available(),"Optional cryptography backend unavailable")
class VaultTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.blob=v.encrypt_vault(ENTRIES,MASTER)

    def test_roundtrip(self):
        self.assertEqual(v.decrypt_vault(self.blob,MASTER),ENTRIES)
        self.assertEqual(v.decrypt_vault(v.encrypt_vault([],MASTER),MASTER),[])

    def test_encrypted_not_plain(self):
        self.assertTrue(self.blob.startswith(v.MAGIC))
        for value in [MASTER,*ENTRY.values()]:
            self.assertNotIn(value.encode("utf-8"),self.blob)

    def test_new_salt_and_nonce(self):
        other=v.encrypt_vault(ENTRIES,MASTER)
        first=self.blob
        self.assertNotEqual(first[len(v.MAGIC):len(v.MAGIC)+v.SALT_BYTES],other[len(v.MAGIC):len(v.MAGIC)+v.SALT_BYTES])
        self.assertNotEqual(first[v.HEADER_BYTES-v.NONCE_BYTES:v.HEADER_BYTES],other[v.HEADER_BYTES-v.NONCE_BYTES:v.HEADER_BYTES])

    def test_wrong_password(self):
        with self.assertRaisesRegex(v.VaultError,"authentication_failed"):
            v.decrypt_vault(self.blob,MASTER+"x")

    def test_exact_unicode_master(self):
        master="testowe-zażółć-gęślą-jaźń"
        blob=v.encrypt_vault(ENTRIES,master)
        self.assertEqual(v.decrypt_vault(blob,master),ENTRIES)
        with self.assertRaises(v.VaultError):v.decrypt_vault(blob,master+" ")

    def test_tamper(self):
        for offset in (len(v.MAGIC),v.HEADER_BYTES-1,v.HEADER_BYTES,len(self.blob)-1):
            with self.subTest(offset=offset):
                altered=bytearray(self.blob);altered[offset]^=1
                with self.assertRaisesRegex(v.VaultError,"authentication_failed"):
                    v.decrypt_vault(bytes(altered),MASTER)

    def test_truncation_and_append(self):
        for blob in (self.blob[:-1],self.blob+b"extra"):
            with self.assertRaises(v.VaultError):v.decrypt_vault(blob,MASTER)

    def test_header_bounds_no_kdf(self):
        with patch("shared.vault._backend",side_effect=AssertionError):
            for bad in (b"",b"X"*v.HEADER_BYTES,self.blob[:10],b"X"*(v.MAX_BLOB+1),
                        b"BAD"+self.blob[3:],bytearray(self.blob)):
                with self.assertRaisesRegex(v.VaultError,"invalid_container"):
                    v.decrypt_vault(bad,MASTER)

    def test_authenticated_invalid_schema(self):
        Argon2id,AESGCM,_,_=v._backend()
        # Test fixture only: create authenticated but schema-invalid payloads.
        for raw in (b'{"version":1,"version":1,"entries":[]}',
                    b'{"version":true,"entries":[]}',
                    b'{"version":2,"entries":[]}',
                    b'{"version":1,"entries":[{"title":"fake"}]}',
                    b'{"version":1,"entries":[],"extra":null}',b'not-json'):
            salt=os.urandom(v.SALT_BYTES); nonce=os.urandom(v.NONCE_BYTES)
            header=v.MAGIC+salt+nonce
            key=v._key(Argon2id,MASTER.encode(),salt)
            blob=header+AESGCM(key).encrypt(nonce,raw,header)
            with self.assertRaisesRegex(v.VaultError,"invalid_payload"):
                v.decrypt_vault(blob,MASTER)

    def test_exclusive_save_and_reload(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sample.pakervault"
            v.save_new_vault(p,ENTRIES,MASTER)
            original=p.read_bytes()
            self.assertEqual(v.read_vault(p,MASTER),ENTRIES)
            with self.assertRaisesRegex(v.VaultError,"destination_exists"):
                v.save_new_vault(p,[],MASTER)
            self.assertEqual(p.read_bytes(),original)
            self.assertEqual(list(Path(d).iterdir()),[p])
            if os.name!="nt":self.assertEqual(p.stat().st_mode & 0o777,0o600)

    def test_save_link_failure_no_existing_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sample.pakervault"
            with patch("shared.vault.os.link",side_effect=OSError("test")):
                with self.assertRaisesRegex(v.VaultError,"write_failed"):
                    v.save_new_vault(p,ENTRIES,MASTER)
            self.assertEqual(list(Path(d).iterdir()),[])

    def test_existing_link_refused(self):
        with tempfile.TemporaryDirectory() as d:
            real=Path(d)/"real.pakervault"
            real.write_bytes(self.blob)
            link=Path(d)/"link.pakervault"
            try:link.symlink_to(real)
            except (OSError,NotImplementedError):self.skipTest("symlinks unavailable")
            with self.assertRaises(v.VaultError):v.read_vault(link,MASTER)
            with self.assertRaises(v.VaultError):v.save_new_vault(link,[],MASTER)
            self.assertEqual(real.read_bytes(),self.blob)
            self.assertTrue(link.is_symlink())

    def test_read_limit_and_regular_files(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"large.pakervault"
            p.write_bytes(b"x"*(v.MAX_BLOB+1))
            for path in (p,Path(d)/"missing.pakervault",Path(d)):
                with patch("shared.vault._backend",side_effect=AssertionError):
                    with self.assertRaises(v.VaultError):v.read_vault(path,MASTER)

    def test_extension_refused(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sample.txt"
            with self.assertRaisesRegex(v.VaultError,"invalid_extension"):v.save_new_vault(p,ENTRIES,MASTER)
            self.assertFalse(p.exists())

    def test_no_network(self):
        with patch("socket.socket",side_effect=AssertionError),patch("socket.getaddrinfo",side_effect=AssertionError):
            self.assertEqual(v.decrypt_vault(v.encrypt_vault(ENTRIES,MASTER),MASTER),ENTRIES)

class VaultValidationTests(unittest.TestCase):
    def test_entry_bounds_and_schema(self):
        for value in ({}, [{}], [dict(ENTRY,password="")],[dict(ENTRY,title=" ")],
                      [dict(ENTRY,title="a"*257)],[dict(ENTRY,title="ą"*129)],
                      [dict(ENTRY,title="a\u202eb")],[dict(ENTRY,password="a\x00b")],
                      [dict(ENTRY,password="\ud800")],[dict(ENTRY,extra="!")],
                      [dict(ENTRY,password=3)],[ENTRY]*201):
            with self.subTest(value=type(value)):
                with self.assertRaises(v.VaultError):v.validate_entries(value)
        self.assertEqual(v.validate_entries(ENTRIES),ENTRIES)
        self.assertIsNot(v.validate_entries(ENTRIES)[0],ENTRY)

    def test_master_bounds(self):
        for value in ("short"," "*16,"a"*1025,None,16,"a"*15+"\ud800"):
            with patch("shared.vault._backend",side_effect=AssertionError):
                with self.assertRaisesRegex(v.VaultError,"invalid_master"):v.encrypt_vault(ENTRIES,value)

    def test_missing_backend_fails_closed(self):
        with patch("shared.vault._backend",side_effect=v.VaultUnavailable("crypto_unavailable")):
            self.assertFalse(v.backend_available())
            with self.assertRaises(v.VaultUnavailable):v.encrypt_vault(ENTRIES,MASTER)
            with tempfile.TemporaryDirectory() as d:
                p=Path(d)/"sample.pakervault"
                with self.assertRaises(v.VaultUnavailable):v.save_new_vault(p,ENTRIES,MASTER)
                self.assertFalse(p.exists())

    def test_localization(self):
        for language in ("pl","en"):
            for key in ("vault_preview","vault_warning","vault_open","vault_save","vault_lock","vault_master","vault_idle","vault_saved","vault_missing","vault_error"):
                self.assertTrue(STRINGS[language][key])
        self.assertIn("Menedżer haseł",STRINGS["pl"]["vault_preview"])
        self.assertIn("Password manager",STRINGS["en"]["vault_preview"])

if __name__=="__main__":unittest.main()
