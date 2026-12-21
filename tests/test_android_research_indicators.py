"""Reproducible research snapshots with binary-distribution licence."""
import json
from pathlib import Path
import tempfile
import shutil
import unittest
from unittest.mock import patch
from dev import export_android_indicators as exporter

class ResearchIndicators(unittest.TestCase):
    def test_exact_published_counts_and_generated_source(self):
        rows=exporter.checked_rows()
        self.assertEqual(len(rows),49)
        self.assertEqual(exporter.generate(check=True),49)
        self.assertEqual(rows["162f8c6bafe0c343c37f173344c4f6880eaec0aea7b491565db874366b161784"],"ESET Research: NGate")
        self.assertIn("ESET spol. s r.o.",exporter.LICENSE.read_text())

    def test_reject_modified_snapshot_without_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"data"
            shutil.copytree(exporter.DATA,root)
            file=root/"ngate.sha256"
            file.write_bytes(file.read_bytes()+b"0"*64+b"\n")
            with patch.object(exporter,"DATA",root):
                with self.assertRaisesRegex(ValueError,"source_blob_pin"):
                    exporter.checked_rows()

    def test_reject_unknown_source_even_if_manifest_edited(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"data"
            shutil.copytree(exporter.DATA,root)
            manifest=root/"sources.json"
            index=json.loads(manifest.read_text())
            index["sources"][0]["path"]="other/samples.sha256"
            manifest.write_text(json.dumps(index))
            with patch.object(exporter,"DATA",root):
                with self.assertRaisesRegex(ValueError,"source_not_reviewed"):
                    exporter.checked_rows()
