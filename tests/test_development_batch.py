"""Regression coverage for the unreleased scam/file/UI batch, no live samples."""
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch, Mock
from dataclasses import replace
from shared.scam_catalog import SCENARIOS
from shared.scam import inspect_message, MAX_MESSAGE, PATTERNS, STRONG, REVIEW, ACTIONS
from shared.scanner import scan_file
from shared.file_signals import inspect_name_header,SHORTCUT_PREFIX,zip_header_like,script_like,internet_shortcut_like
from shared.process_monitor import ProcessTracker,ProcessInfo,ProcessSnapshot,remote_message_warning
from desktop.i18n import SCAM_PL,SCAM_EN,STRINGS
from desktop.scam_dialog import input_length,input_valid

class ScamCatalogTests(unittest.TestCase):
    def test_catalog_unique_and_all_references(self):
        self.assertEqual(len(SCENARIOS),20)
        self.assertEqual(len({s.code for s in SCENARIOS}),20)
        scenarios={s.code for s in SCENARIOS}
        for n,r,o in STRONG+REVIEW:
            self.assertTrue(set(r+o)<=set(PATTERNS),n)
            self.assertTrue(any(n in v for v in ACTIONS.values()),n)
        for key in scenarios:
            self.assertIn(key,ACTIONS)
            for d in (SCAM_PL,SCAM_EN):
                self.assertTrue(d["scam_"+key])
                self.assertTrue(d["scam_action_"+key])
        self.assertEqual(SCAM_PL.keys(),SCAM_EN.keys())

    def test_all_scenarios_positive_negative_and_privacy(self):
        with patch("socket.socket",side_effect=AssertionError),patch("socket.getaddrinfo",side_effect=AssertionError):
            for s in SCENARIOS:
                for t in (s.positive_pl,s.positive_en):
                    with self.subTest(scenario=s.code):
                        r=inspect_message(t+" prywatny-fixture-872634")
                        self.assertEqual(r["status"],"strong_signals")
                        self.assertIn(s.code,r["patterns"])
                        self.assertIn(s.code,r["actions"])
                        self.assertNotIn("872634",json.dumps(r))
                        self.assertFalse(r["network_used"])
                self.assertEqual(inspect_message(s.ordinary)["status"],"no_pattern")

    def test_review_alone_and_multiple_action_categories(self):
        r=inspect_message("Faktura: nowy rachunek.")
        self.assertEqual(r["status"],"review")
        self.assertIn("invoice_redirect",r["actions"])
        r=inspect_message("Podaj pilnie kod BLIK. Faktura: nowy rachunek.")
        self.assertEqual(r["status"],"strong_signals")
        self.assertIn("family",r["actions"])
        self.assertIn("invoice_redirect",r["actions"])
        self.assertEqual(len(r["actions"]),len(set(r["actions"])))

    def test_action_missing_before(self):
        self.assertIn("credential",inspect_message("Podaj hasło.")["actions"])
        self.assertIn("coercion",inspect_message("Przelej pieniądze, nie dzwoń.")["actions"])
    def test_context_variants(self):
        for phrase in ("Zatwierdź kod BLIK pilnie.","Scan the QR code and pay now.","Zainstaluj aplikację bankową z pliku APK."):
            self.assertEqual(inspect_message(phrase)["status"],"strong_signals")

    def test_message_utf16_limit_not_truncation(self):
        self.assertEqual(input_length("😀"),2)
        self.assertTrue(input_valid("😀"*4096))
        self.assertFalse(input_valid("😀"*4097))
        self.assertTrue(input_valid("a"*MAX_MESSAGE))
        self.assertFalse(input_valid("a"*(MAX_MESSAGE+1)))
        self.assertFalse(input_valid(" \n\t\ufeff"))
        self.assertTrue(input_valid("Witaj\nPodaj kod BLIK."))

def zip_fixture():
    out=io.BytesIO()
    with zipfile.ZipFile(out,"w") as z:z.writestr("harmless.txt","example")
    return out.getvalue()

class FileHintTests(unittest.TestCase):
    def assert_hint(self,name,data,code):
        self.assertIn(code,[c for c,d in inspect_name_header(name,data)])
    def test_new_document_and_active_extensions(self):
        for name in ("photo.heic.exe","picture.tiff.msc","reading.epub.appref-ms","lesson.pdf.chm","audio.flac.jar"):
            self.assert_hint(name,b"fixture","double_extension")
    def test_invisible_character_hint(self):
        self.assert_hint("invoice\u200b.pdf.exe",b"fixture","invisible_filename")
        self.assertEqual(inspect_name_header("family👩‍👩‍👦.txt",b"fixture"),[])
    def test_padded_hint(self):
        self.assert_hint("invoice.pdf      .exe",b"fixture","padded_extension")
        self.assertEqual(inspect_name_header("my report .pdf",b"fixture"),[])
    def test_trailing_dot_or_space(self):
        self.assert_hint("file.pdf.exe. ",b"fixture","trailing_extension")
        self.assertEqual(inspect_name_header("report.pdf. ",b"fixture"),[])
    def test_visual_separator(self):
        self.assert_hint("invoice\uff0epdf\uff0eexe",b"fixture","lookalike_extension")
        self.assertEqual(inspect_name_header("nice\uff0ename.txt",b"fixture"),[])
    def test_shell_link_fixture(self):
        h=SHORTCUT_PREFIX+b"\0"*56
        self.assert_hint("document.pdf",h,"shortcut_disguised")
        self.assertEqual(inspect_name_header("document.pdf",SHORTCUT_PREFIX),[])
    def test_internet_shortcut_utf16_and_bom(self):
        h="[InternetShortcut]\r\nURL=https://example.invalid\r\n"
        for b in (h.encode("utf-16"),h.encode("utf-8-sig"),h.encode("utf-8")):
            self.assert_hint("document.pdf",b,"shortcut_disguised")
        self.assertFalse(internet_shortcut_like(b"[InternetShortcut]\ncomment=not a URL"))
    def test_script_known_interpreter_only(self):
        h=b"#!/usr/bin/env python3\n# non-executable comment fixture"
        self.assert_hint("document.txt",h,"script_disguised")
        self.assertFalse(script_like(b"#! ordinary text"))
        self.assertFalse(script_like(b"#!/bin/unknown"))
        self.assertEqual(inspect_name_header("document.py",h),[])
    def test_zip_type_mismatch_not_normal_office(self):
        z=zip_fixture()
        self.assertTrue(zip_header_like(z))
        self.assert_hint("document.pdf",z,"archive_disguised")
        for name in ("document.docx","document.odt","document.epub","archive.zip"):
            self.assertEqual(inspect_name_header(name,z),[])
        self.assertFalse(zip_header_like(b"PK\x03\x04"+b"x"*27))
    def test_full_scan_and_localization(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"document.pdf";p.write_bytes(zip_fixture())
            data=p.read_bytes()
            r=scan_file(p)
            self.assertEqual(r.state,"review")
            self.assertIn("archive_disguised",[e.code for e in r.evidence])
            self.assertEqual(p.read_bytes(),data)
        for code in ("invisible_filename","lookalike_extension","padded_extension","trailing_extension","shortcut_disguised","script_disguised","archive_disguised"):
            self.assertNotEqual(STRINGS["en"]["evidence_"+code],STRINGS["pl"]["evidence_"+code])

class ProcessBatchTests(unittest.TestCase):
    def test_same_process_metadata_recovery_does_not_repeat_history(self):
        t=ProcessTracker({})
        p=ProcessInfo(1,"AnyDesk.exe",r"C:\\AnyDesk.exe",1)
        a=t.observe(ProcessSnapshot((p,)))
        t.observe(ProcessSnapshot((ProcessInfo(1,"AnyDesk.exe"),),query_limited=True))
        b=t.observe(ProcessSnapshot((p,)))
        self.assertEqual(a.events,b.events)
        c=t.observe(ProcessSnapshot((replace(p,created=2),)))
        self.assertEqual(len(c.events),2)
    def test_context_requires_real_pattern(self):
        t=ProcessTracker({})
        r=t.observe(ProcessSnapshot((ProcessInfo(1,"AnyDesk.exe"),)))
        self.assertFalse(remote_message_warning(inspect_message("AnyDesk i pieniądze"),r))
        self.assertTrue(remote_message_warning(inspect_message("Zainstaluj AnyDesk"),r))
