"""These tests use disposable synthetic keys only."""
import base64
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

try:
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import ec
except ImportError:
    tool = None
else:
    from dev import provision_android_feed_key as tool


@unittest.skipIf(tool is None, "cryptography unavailable")
class KeyProvisioningTests(unittest.TestCase):
    def test_encrypted_recoverable_public_pin(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "fixture"
            pw = "disposable-fixture-password-42"
            result = tool.provision(out, pw)
            pem = (out / tool.PRIVATE_NAME).read_bytes()
            self.assertTrue(pem.startswith(b"-----BEGIN ENCRYPTED PRIVATE KEY-----"))
            with self.assertRaises((ValueError, TypeError)):
                serialization.load_pem_private_key(pem, password=None)
            with self.assertRaises(ValueError):
                serialization.load_pem_private_key(pem, password=b"wrong")
            restored = serialization.load_pem_private_key(pem, password=pw.encode())
            self.assertIsInstance(restored.curve, ec.SECP256R1)
            spki = restored.public_key().public_bytes(
                serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
            self.assertEqual(spki, (out / tool.PUBLIC_NAME).read_bytes())
            self.assertEqual(base64.b64decode(result["spkiBase64"]), spki)
            self.assertEqual(hashlib.sha256(spki).hexdigest(), result["spkiSha256"])
            self.assertEqual(json.loads((out / tool.METADATA_NAME).read_text()), result)
            self.assertNotIn("PRIVATE KEY", (out / tool.METADATA_NAME).read_text())
            with self.assertRaises(FileExistsError):
                tool.provision(out, pw)
            self.assertEqual((out / tool.PRIVATE_NAME).read_bytes(), pem)

    def test_noninteractive_provisioning_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "fixture"
            result = subprocess.run(
                [sys.executable, "-m", "dev.provision_android_feed_key", "--output-dir", str(out)],
                cwd=tool.ROOT, input="CREATE FEED KEY\n", capture_output=True, text=True, timeout=10,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("interactive offline terminal required", result.stderr)
            self.assertFalse(out.exists())

    def test_short_passphrase_no_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "fixture"
            with self.assertRaises(ValueError):
                tool.provision(out, "short")
            self.assertFalse(out.exists())

    def test_repo_and_existing_directory_refused(self):
        with self.assertRaises(ValueError):
            tool.provision(tool.ROOT / "MUST-NOT-CREATE", "disposable-fixture-password-42")
        self.assertFalse((tool.ROOT / "MUST-NOT-CREATE").exists())
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileExistsError):
                tool.provision(Path(tmp), "disposable-fixture-password-42")


if __name__ == "__main__":
    unittest.main()
