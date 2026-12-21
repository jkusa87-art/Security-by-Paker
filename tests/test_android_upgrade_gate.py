import unittest
from pathlib import Path
from unittest.mock import patch
from dev.verify_android_upgrade import Apk, CHANNELS, inspect, validate

PIN = "a" * 64
OTHER = "b" * 64
PILOT = CHANNELS["pilot"]
OLD = Apk(PILOT, 21, PIN)
NEW = Apk(PILOT, 22, PIN)

class UpgradeGate(unittest.TestCase):
    def test_correct_upgrade(self):
        validate(OLD, NEW, "pilot", PIN)

    def test_wrong_cert(self):
        for old, new in [(OLD, Apk(PILOT,22,OTHER)), (Apk(PILOT,21,OTHER), NEW)]:
            with self.assertRaises(ValueError):
                validate(old, new, "pilot", PIN)

    def test_wrong_pin(self):
        for pin in ("", "not a fingerprint", OTHER):
            with self.assertRaises(ValueError):
                validate(OLD, NEW, "pilot", pin)

    def test_versions(self):
        for code in (20, 21):
            with self.assertRaises(ValueError):
                validate(OLD, Apk(PILOT, code, PIN), "pilot", PIN)

    def test_wrong_package(self):
        with self.assertRaises(ValueError):
            validate(OLD, NEW, "production", PIN)
        with self.assertRaises(ValueError):
            validate(OLD, Apk(CHANNELS["production"],22,PIN), "pilot", PIN)

    def test_verified_metadata(self):
        with patch("dev.verify_android_upgrade._run", side_effect=[
                f"Signer #1 certificate SHA-256 digest: {PIN}\n",
                f"package: name='{PILOT}' versionCode='22' versionName='test'\n"]):
            self.assertEqual(inspect(Path("/sdk"),Path("candidate.apk")),NEW)

    def test_multiple_signers_rejected(self):
        with patch("dev.verify_android_upgrade._run", return_value=
                   f"Signer #1 certificate SHA-256 digest: {PIN}\nSigner #2 certificate SHA-256 digest: {OTHER}\n"):
            with self.assertRaises(ValueError):
                inspect(Path("/sdk"), Path("candidate.apk"))

    def test_signature_failure_propagates(self):
        import subprocess
        with patch("dev.verify_android_upgrade._run", side_effect=subprocess.CalledProcessError(1,"apksigner")):
            with self.assertRaises(subprocess.CalledProcessError):
                inspect(Path("/sdk"),Path("candidate.apk"))
