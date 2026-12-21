"""Offline unit tests; only reserved example domains and documentation IP."""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
from shared.url_ai import (parse_url, inspect_url, load_model, UrlModel, FEATURES,
                           MODEL_PATH, MODEL_SHA256, MAX_URL)
from desktop.i18n import STRINGS,URL_KEYS

class UrlTests(unittest.TestCase):
    def test_feature_dimension(self):
        p=parse_url("https://example.org/a?b=c#d")
        self.assertEqual(len(p.features),len(FEATURES))
        self.assertTrue(all(math.isfinite(x) for x in p.features))
    def test_normalization(self):
        a=parse_url("HTTPS://EXAMPLE.ORG./")
        self.assertEqual(a.canonical,"https://example.org/")
        self.assertEqual(a.domain,"example.org")
    def test_format_invariance(self):
        urls=["https://example.org","https://www.example.org/","http://example.org/path?x=3#top",
              "https://example.org:443/","https://EXAMPLE.ORG./"]
        model=load_model()
        scores=[model.predict(parse_url(u).features) for u in urls]
        for s in scores: self.assertAlmostEqual(s,scores[0],places=12)
    def test_separate_domains(self):
        self.assertEqual(parse_url("https://a.example.co.uk/").domain,"example.co.uk")
        self.assertEqual(parse_url("https://www.example.co.uk/").domain,"example.co.uk")
    def test_flags(self):
        p=parse_url("https://user:pass@192.0.2.1:8080/a")
        self.assertEqual(set(p.observations),{"credentials","ip_literal","explicit_port"})
    def test_idna(self):
        self.assertIn("host_punycode",parse_url("https://bücher.example").observations)
    def test_ipv6(self):
        self.assertIn("ip_literal",parse_url("https://[2001:db8::1]/").observations)
    def test_no_network(self):
        with patch("socket.getaddrinfo",side_effect=AssertionError), patch("socket.socket",side_effect=AssertionError):
            result=inspect_url("https://example.org")
            self.assertFalse(result["network_used"])
    def test_privacy(self):
        result=inspect_url("https://uniqueuser:uniquepass@example.org/?secret=1234")
        raw=json.dumps(result)
        for t in ("uniqueuser","uniquepass","example.org","secret","1234"):
            self.assertNotIn(t,raw)
        self.assertEqual(result["verdict"],"not_a_safety_verdict")
    def test_invalid_urls(self):
        for s in ("", "example.org", "file:///etc/passwd","data:text/plain,a","https://",
                  "https://exa mple.org","https://example.org\\path","https://example.org\n",
                  "https://example.org/\u202e","https://0x7f000001/","https://127.1/",
                  "https://0177.0.0.1/","https://example.org:99999","https://a@b@example.org/",
                  "https://%61.example.org/","https://example..org","https://example.org/"+("a"*MAX_URL)):
            with self.subTest(s=s[:64]),self.assertRaises(ValueError): parse_url(s)
    def test_integrity(self):
        data=MODEL_PATH.read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(),MODEL_SHA256)
        with self.assertRaises(ValueError): UrlModel.from_bytes(data+b" ",MODEL_SHA256)
    def test_non_numeric_model(self):
        m=json.loads(MODEL_PATH.read_bytes());m["weights"][0]=True
        data=json.dumps(m).encode()
        with self.assertRaises(ValueError): UrlModel.from_bytes(data,hashlib.sha256(data).hexdigest())
    def test_duplicate_keys(self):
        data=b'{"schema":"one","schema":"two"}'
        with self.assertRaises(ValueError): UrlModel.from_bytes(data,hashlib.sha256(data).hexdigest())
    def test_not_safe_on_low_signal(self):
        m=UrlModel(tuple([0.0]*len(FEATURES)),-10,0.2,0.5)
        r=inspect_url("https://example.org",m)
        self.assertEqual(r["status"],"low_signal")
        self.assertEqual(r["verdict"],"not_a_safety_verdict")
        r=inspect_url("https://user@example.org",m)
        self.assertEqual(r["status"],"review")
    def test_cli_no_raw_url_echo(self):
        p=subprocess.run([sys.executable,"-m","shared","--url-stdin"],input="https://example.org/?private=abc\n",
                         cwd=Path(__file__).resolve().parents[1],text=True,capture_output=True,timeout=10)
        self.assertIn(p.returncode,(1,2))
        self.assertNotIn("private",p.stdout+p.stderr)
        self.assertEqual(json.loads(p.stdout)["verdict"],"not_a_safety_verdict")
    def test_cli_invalid(self):
        p=subprocess.run([sys.executable,"-m","shared","--url-stdin"],input="file:///secret\n",
                         cwd=Path(__file__).resolve().parents[1],text=True,capture_output=True,timeout=10)
        self.assertEqual(p.returncode,2)
        self.assertNotIn("secret",p.stdout+p.stderr)
    def test_locales(self):
        for d in STRINGS.values():
            self.assertTrue(all(k in d and d[k] for k in URL_KEYS))

if __name__=="__main__": unittest.main()
