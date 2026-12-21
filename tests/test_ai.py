import hashlib
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

from shared.ai import (AI_LIMIT, MODEL_SHA256, DEMO_PATH, ProfileModel, demo_model,
                       features_from_counts, count_bytes)
from shared.scanner import scan_file, scan_paths, report, Evidence
from desktop.i18n import STRINGS


class LocalModelTests(unittest.TestCase):
    def setUp(self):
        self.model = demo_model()
        self.data = DEMO_PATH.read_bytes()
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "harmless.bin"
        self.path.write_bytes(bytes(range(256))*8)

    def tearDown(self):
        self.temp.cleanup()

    def altered(self,fn):
        doc=json.loads(self.data)
        fn(doc)
        data=json.dumps(doc).encode()
        return data,hashlib.sha256(data).hexdigest()

    def test_pinned_integrity(self):
        self.assertEqual(hashlib.sha256(self.data).hexdigest(),MODEL_SHA256)

    def test_corrupt_model_rejected(self):
        with self.assertRaises(ValueError): ProfileModel.from_bytes(self.data+b" ",MODEL_SHA256)

    def test_missing_expected_hash_rejected(self):
        with self.assertRaises(ValueError): ProfileModel.from_bytes(self.data,"")

    def test_bad_numeric_rejected(self):
        data,digest=self.altered(lambda d:d["weights"].__setitem__(0,float("nan")))
        with self.assertRaises(ValueError): ProfileModel.from_bytes(data,digest)

    def test_dimension_rejected(self):
        data,digest=self.altered(lambda d:d["weights"].pop())
        with self.assertRaises(ValueError): ProfileModel.from_bytes(data,digest)

    def test_unjustified_validation_claim_rejected(self):
        data,digest=self.altered(lambda d:d.update(validated_for_malware=True))
        with self.assertRaises(ValueError): ProfileModel.from_bytes(data,digest)

    def test_duplicate_key_rejected(self):
        data=b'{"format":"x","format":"y"}'
        with self.assertRaises(ValueError): ProfileModel.from_bytes(data,hashlib.sha256(data).hexdigest())

    def test_histogram_requires_nonnegative_ints(self):
        counts=[0]*256;counts[0]=-1
        with self.assertRaises(ValueError): features_from_counts(counts)

    def test_uniform_entropy(self):
        a=self.model.evaluate([8]*256,2048)
        self.assertEqual(a.entropy_bits,8.0)
        self.assertAlmostEqual(a.score,.996709,places=6)
        self.assertFalse(a.validated_for_malware)

    def test_zero_padding_profile(self):
        a=self.model.evaluate(count_bytes(bytes(128)),128)
        self.assertAlmostEqual(a.score,.000007,places=6)
        self.assertEqual(a.status,"experimental")

    def test_text_profile(self):
        b=b"ordinary harmless words 12345\n"*8
        self.assertAlmostEqual(self.model.evaluate(count_bytes(b),len(b)).score,.000013,places=6)

    def test_minimum_bytes(self):
        self.assertEqual(self.model.evaluate(count_bytes(b"abc"),3).code,"too_small")

    def test_limit_no_score(self):
        a=self.model.evaluate(None,AI_LIMIT+1)
        self.assertEqual(a.code,"size_limit")
        self.assertIsNone(a.score)

    def test_mismatch_rejected(self):
        self.assertEqual(self.model.evaluate([8]*256,2047).status,"incomplete")

    def test_ai_off_by_default(self):
        result=scan_file(self.path)
        self.assertIsNone(result.ai_analysis)
        self.assertEqual(result.state,"unknown")

    def test_high_ai_score_not_security_detection(self):
        r=scan_file(self.path,ai_model=self.model)
        self.assertEqual(r.state,"unknown")
        self.assertGreater(r.ai_analysis.score,.99)
        self.assertEqual(r.sha256,hashlib.sha256(self.path.read_bytes()).hexdigest())

    def test_real_engine_detection_not_overridden(self):
        class Engine:
            def scan(self,p,stop):
                return Evidence("ClamAV","detected","engine_match","test fixture")
        r=scan_file(self.path,clam=Engine(),ai_model=self.model)
        self.assertEqual(r.state,"detected")
        self.assertEqual(r.ai_analysis.status,"experimental")

    def test_list_match_not_overridden(self):
        r=scan_file(self.path,hashes={hashlib.sha256(self.path.read_bytes()).hexdigest():"test"},ai_model=self.model)
        self.assertEqual(r.state,"review")

    def test_changed_file_invalidates_analysis(self):
        class Engine:
            def scan(self,p,stop):
                p.write_bytes(b"mutated")
                return Evidence("ClamAV","no_detections","engine_no_match")
        r=scan_file(self.path,clam=Engine(),ai_model=self.model)
        self.assertEqual(r.state,"incomplete")
        self.assertIsNone(r.ai_analysis)

    def test_cancelled_before_analysis(self):
        stop=threading.Event(); stop.set()
        r=scan_file(self.path,stop=stop,ai_model=self.model)
        self.assertEqual(r.state,"cancelled")
        self.assertIsNone(r.ai_analysis)

    def test_report_contains_separate_analysis(self):
        r=json.loads(json.dumps(report(list(scan_paths([self.path],ai_model=self.model)))))
        self.assertEqual(r["results"][0]["state"],"unknown")
        a=r["results"][0]["ai_analysis"]
        self.assertEqual(a["task"],"synthetic-profile")
        self.assertFalse(a["validated_for_malware"])
        self.assertNotIn("verdict",a)

    def test_i18n_all_caveats(self):
        for strings in STRINGS.values():
            self.assertTrue(all(strings[k] for k in ("ai_lab","ai_warning","ai_score","ai_unavailable")))

    def test_large_file_skips_only_ai(self):
        with self.path.open("wb") as file: file.truncate(AI_LIMIT+1)
        r=scan_file(self.path,ai_model=self.model)
        self.assertEqual(r.state,"unknown")
        self.assertEqual(r.ai_analysis.code,"size_limit")
        self.assertIsNotNone(r.sha256)
