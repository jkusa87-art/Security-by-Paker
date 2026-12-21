"""Encrypted incident copies: harmless, synthetic data only, temporary dirs."""
import hashlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from shared.isolation import (
    create_copy,recover_copy,verify_copy,eligible,IsolationError,ISOLATED_EXT,
    RECOVERED_EXT,MAGIC,MAX_SAMPLE,MAX_CONTAINER,HEADER_BYTES,
)
from shared.scanner import Result,scan_file
from shared.vault import backend_available

PASSWORD="synthetic fixture only: 12344"
WRONG="another fictional password"
DATA=b"Harmless Paker incident-copy test. Never execute recovered files.\x00\x01"

@unittest.skipUnless(backend_available(),"optional cryptography backend unavailable")
class IsolationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.source=self.root/"harmless.txt"
        self.source.write_bytes(DATA)
        self.sha=hashlib.sha256(DATA).hexdigest()
        self.result=scan_file(self.source,{self.sha:"Harmless synthetic indicator"})
        self.assertEqual(self.result.state,"review")
        self.container=self.root/("sample"+ISOLATED_EXT)
        self.recovered=self.root/("recovered"+RECOVERED_EXT)

    def save(self):
        return create_copy(self.result,self.container,PASSWORD)

    def check_code(self,code,func,*args):
        with self.assertRaisesRegex(IsolationError,"^"+code+"$"):func(*args)

    def test_roundtrip_original_and_copy_unchanged(self):
        a=self.save()
        self.assertEqual((a.size,a.sha256),(len(DATA),self.sha))
        blob=self.container.read_bytes()
        self.assertTrue(blob.startswith(MAGIC))
        self.assertNotIn(DATA,blob)
        self.assertNotIn(str(self.source).encode(),blob)
        self.assertNotIn(PASSWORD.encode(),blob)
        self.assertNotIn(self.sha.encode(),blob)
        b=recover_copy(self.container,self.recovered,PASSWORD)
        self.assertEqual(a,b)
        self.assertEqual(self.recovered.read_bytes(),DATA)
        self.assertEqual(self.container.read_bytes(),blob)
        self.assertEqual(self.source.read_bytes(),DATA)
        self.assertEqual(set(self.root.iterdir()),{self.source,self.container,self.recovered})

    def test_verify_without_plaintext_output(self):
        info=self.save()
        self.assertEqual(verify_copy(self.container,PASSWORD),info)
        self.check_code("authentication_failed",verify_copy,self.container,WRONG)
        self.assertEqual(set(self.root.iterdir()),{self.source,self.container})

    def test_randomized_container(self):
        self.save()
        second=self.root/("second"+ISOLATED_EXT)
        create_copy(self.result,second,PASSWORD)
        self.assertNotEqual(self.container.read_bytes(),second.read_bytes())

    def test_same_size_content_replaced(self):
        self.source.write_bytes(b"x"*len(DATA))
        self.check_code("source_changed",create_copy,self.result,self.container,PASSWORD)
        self.assertFalse(self.container.exists())
        self.assertEqual(self.source.read_bytes(),b"x"*len(DATA))

    def test_size_changed(self):
        self.source.write_bytes(DATA+b"x")
        self.check_code("source_changed",create_copy,self.result,self.container,PASSWORD)
        self.assertFalse(self.container.exists())

    def test_ineligible_results(self):
        for state in ("unknown","incomplete","cancelled","no_detections","skipped"):
            r=Result(str(self.source),state,size=len(DATA),sha256=self.sha)
            self.assertFalse(eligible(r))
            self.check_code("invalid_result",create_copy,r,self.container,PASSWORD)
        for size,digest in ((None,self.sha),(True,self.sha),(MAX_SAMPLE+1,self.sha),(len(DATA),"x")):
            r=Result(str(self.source),"review",size=size,sha256=digest)
            self.assertFalse(eligible(r))
        self.assertFalse(self.container.exists())

    def test_wrong_password_no_output(self):
        self.save()
        self.check_code("authentication_failed",recover_copy,self.container,self.recovered,WRONG)
        self.assertFalse(self.recovered.exists())

    def test_tampering_no_output(self):
        self.save()
        blob=self.container.read_bytes()
        for index in (len(MAGIC),HEADER_BYTES-1,HEADER_BYTES,len(blob)-1):
            changed=bytearray(blob)
            changed[index]^=1
            self.container.write_bytes(changed)
            self.check_code("authentication_failed",recover_copy,self.container,self.recovered,PASSWORD)
            self.assertFalse(self.recovered.exists())
        self.container.write_bytes(blob)

    def test_truncated_and_wrong_magic(self):
        self.save()
        blob=self.container.read_bytes()
        for changed in (blob[:10],b"X"+blob[1:]):
            self.container.write_bytes(changed)
            self.check_code("invalid_container",recover_copy,self.container,self.recovered,PASSWORD)
            self.assertFalse(self.recovered.exists())

    def test_no_overwrite_existing(self):
        self.container.write_bytes(b"existing container sentinel")
        self.check_code("destination_exists",create_copy,self.result,self.container,PASSWORD)
        self.assertEqual(self.container.read_bytes(),b"existing container sentinel")
        self.container.unlink()
        self.save()
        self.recovered.write_bytes(b"existing file sentinel")
        self.check_code("destination_exists",recover_copy,self.container,self.recovered,PASSWORD)
        self.assertEqual(self.recovered.read_bytes(),b"existing file sentinel")

    def test_recovery_requires_nonstandard_extension(self):
        self.save()
        target=self.root/"never-run.exe"
        self.check_code("invalid_extension",recover_copy,self.container,target,PASSWORD)
        self.assertFalse(target.exists())

    def test_copy_requires_extension(self):
        target=self.root/"unexpected.txt"
        self.check_code("invalid_extension",create_copy,self.result,target,PASSWORD)
        self.assertFalse(target.exists())

    def test_reject_weak_password(self):
        self.check_code("invalid_password",create_copy,self.result,self.container,"short")
        self.assertFalse(self.container.exists())

    def test_no_plaintext_fallback(self):
        from shared.vault import VaultUnavailable
        with patch("shared.isolation._backend",side_effect=VaultUnavailable("crypto_unavailable")):
            self.check_code("crypto_unavailable",create_copy,self.result,self.container,PASSWORD)
        self.assertFalse(self.container.exists())
        self.assertEqual(set(self.root.iterdir()),{self.source})

    def test_no_overwrite_race(self):
        real_link=os.link
        def conflict(src,dst,*a,**kw):
            Path(dst).write_bytes(b"created concurrently")
            return real_link(src,dst,*a,**kw)
        with patch("shared.isolation.os.link",side_effect=conflict):
            self.check_code("destination_exists",create_copy,self.result,self.container,PASSWORD)
        self.assertEqual(self.container.read_bytes(),b"created concurrently")
        self.assertEqual(set(self.root.iterdir()),{self.source,self.container})

    def test_write_error_temp_cleanup(self):
        with patch("shared.isolation.os.link",side_effect=OSError("test filesystem error")):
            self.check_code("write_failed",create_copy,self.result,self.container,PASSWORD)
        self.assertEqual(set(self.root.iterdir()),{self.source})
        self.save()
        with patch("shared.isolation.os.link",side_effect=OSError("test filesystem error")):
            self.check_code("write_failed",recover_copy,self.container,self.recovered,PASSWORD)
        self.assertEqual(set(self.root.iterdir()),{self.source,self.container})

    def test_link_source_and_container_refused(self):
        alias=self.root/"source-link.txt"
        try:alias.symlink_to(self.source)
        except (OSError,NotImplementedError):self.skipTest("symlinks unavailable")
        r=Result(str(alias),"review",len(DATA),self.sha)
        self.check_code("read_failed",create_copy,r,self.container,PASSWORD)
        self.save()
        link=self.root/("link"+ISOLATED_EXT)
        link.symlink_to(self.container)
        self.check_code("read_failed",recover_copy,link,self.recovered,PASSWORD)
        self.assertFalse(self.recovered.exists())

    def test_existing_link_destination_refused(self):
        try:self.container.symlink_to(self.source)
        except (OSError,NotImplementedError):self.skipTest("symlinks unavailable")
        self.check_code("destination_exists",create_copy,self.result,self.container,PASSWORD)
        self.assertTrue(self.container.is_symlink())
        self.assertEqual(self.source.read_bytes(),DATA)

    def test_oversize_container_no_allocation(self):
        with self.container.open("wb") as file:
            file.truncate(MAX_CONTAINER+1)
        self.check_code("size_limit",recover_copy,self.container,self.recovered,PASSWORD)
        self.assertFalse(self.recovered.exists())

    def test_empty_harmless_sample(self):
        self.source.write_bytes(b"")
        self.result=Result(str(self.source),"test",0,hashlib.sha256(b"").hexdigest())
        self.save()
        info=recover_copy(self.container,self.recovered,PASSWORD)
        self.assertEqual(info.size,0)
        self.assertEqual(self.recovered.read_bytes(),b"")
