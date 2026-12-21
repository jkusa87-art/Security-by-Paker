"""Store staging tests; actual MakeAppx runs separately on Windows."""
import tempfile
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

from dev import build_msix_preview as preview
from dev import build_msix_store as store


class StoreStagingTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.payload = self.root / "payload"
        self.stage = self.root / "stage"
        for name in (*preview.REQUIRED, "_internal/runtime.dll", "worker/_internal/runtime.dll"):
            path = self.payload / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(name.encode())
        self.data = dict(store.FIXTURE, name="Synthetic.Identity.Check",
                         publisher="CN=11111111-2222-3333-4444-555555555555",
                         publisher_display_name="Synthetic publisher")

    def test_exact_identity_and_unchanged_payload(self):
        store.stage_store(self.payload, self.stage, self.data)
        ns = {"p": preview.NS, "uap": preview.UAP, "rescap": preview.RESCAP}
        root = ET.parse(self.stage / "AppxManifest.xml").getroot()
        self.assertEqual(root.find("p:Identity", ns).attrib, {
            "Name": self.data["name"], "Publisher": self.data["publisher"],
            "Version": "1.0.0.0", "ProcessorArchitecture": "x64"})
        self.assertEqual(root.find("p:Properties/p:PublisherDisplayName", ns).text, self.data["publisher_display_name"])
        self.assertEqual(root.find("p:Properties/p:DisplayName", ns).text, store.APP)
        self.assertEqual(root.find("p:Applications/p:Application/uap:VisualElements", ns).get("DisplayName"), store.APP)
        self.assertEqual([(x.tag, x.attrib) for x in root.find("p:Capabilities", ns)],
                         [("{"+preview.RESCAP+"}Capability", {"Name": "runFullTrust"})])
        self.assertEqual(root.get("IgnorableNamespaces"), "uap rescap")
        for path in self.payload.rglob("*"):
            if path.is_file():
                self.assertEqual(path.read_bytes(), (self.stage / "App" / path.relative_to(self.payload)).read_bytes())
        preview.verify_template(preview.TEMPLATE)

    def test_reject_bad_fields(self):
        for key, values in {
            "product_name": ["Other app", ""],
            "name": ["x", "bad/name", preview.IDENTITY["Name"], store.FIXTURE["name"]],
            "publisher": ["CN=Preview", store.FIXTURE["publisher"], "CN=11111111-2222-3333-4444-555555555555, OID.2.25.311729368913984317654407730594956997722=1"],
            "version": ["0.20.0.0", "01.0.0.0", "1.0.0.1", "65536.0.0.0", "1.65536.0.0"],
            "publisher_display_name": ["", "CI fixture only", "test\npublisher"],
        }.items():
            for value in values:
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    store.stage_store(self.payload, self.stage, dict(self.data, **{key: value}))
                self.assertFalse(self.stage.exists())

    def test_missing_and_extra_fields(self):
        for data in ({}, dict(self.data, other="unexpected")):
            with self.assertRaises(ValueError):
                store.validate_identity(data)

    def test_fixture_only_separate(self):
        with self.assertRaises(ValueError):
            store.validate_identity(store.FIXTURE)
        with self.assertRaises(ValueError):
            store.validate_identity(self.data, fixture=True)
        store.stage_store(self.payload, self.stage, store.FIXTURE, fixture=True)
        self.assertIn("Paker CI fixture - not for Store", (self.stage / "AppxManifest.xml").read_text(encoding="utf-8"))

    def test_missing_worker_still_refused(self):
        (self.payload / "worker/PakerSecurityWorker.exe").unlink()
        with self.assertRaises(ValueError):
            store.stage_store(self.payload, self.stage, self.data)
