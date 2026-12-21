"""Non-runnable, synthetic headers and harmless files only."""
import hashlib
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch
from shared.file_signals import inspect_name_header,pe_like,elf_like,HEADER_LIMIT
from shared.scanner import Evidence,scan_file,scan_paths,MAX_YARA_BYTES
from shared.monitor import FolderMonitor


def pe_header():
    # A *nonrunnable* artificial header, no machine code or section content.
    h=bytearray(256);h[:2]=b"MZ";h[60:64]=(64).to_bytes(4,"little")
    h[64:68]=b"PE\0\0";h[70:72]=(1).to_bytes(2,"little")
    h[68:70]=(0x14c).to_bytes(2,"little");h[84:86]=(96).to_bytes(2,"little");h[88:90]=b"\x0b\x01"
    return bytes(h)


def elf_header():
    h=bytearray(64);h[:7]=b"\x7fELF\x02\x01\x01";h[16:18]=b"\x02\x00";h[18:20]=b"\x3e\x00";h[20:24]=b"\x01\x00\x00\x00";h[52:54]=b"\x40\x00"
    return bytes(h)

class FileSignalsTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
    def test_artificial_pe_disguised(self):
        self.assertTrue(pe_like(pe_header()))
        p=self.root/"fixture.PDF";p.write_bytes(pe_header())
        r=scan_file(p)
        self.assertEqual(r.state,"review")
        self.assertEqual(r.sha256,hashlib.sha256(pe_header()).hexdigest())
        self.assertTrue(any(x.code=="executable_disguised" and x.detail=="PE-like" for x in r.evidence))
        self.assertEqual(p.read_bytes(),pe_header())
    def test_artificial_elf_disguised(self):
        self.assertTrue(elf_like(elf_header()))
        self.assertEqual(inspect_name_header("fixture.jpg",elf_header()),[("executable_disguised","ELF-like")])
    def test_mz_prefix_only_not_flagged(self):
        self.assertFalse(pe_like(b"MZ"+b"x"*100))
        self.assertEqual(inspect_name_header("fixture.txt",b"MZ"+b"x"*100),[])
    def test_out_of_bounds_pe(self):
        h=bytearray(pe_header());h[60:64]=b"\xff"*4
        self.assertFalse(pe_like(h))
    def test_invalid_coff_optional(self):
        for offset,value in [(70,b"\x00\x00"),(84,b"\xff\xff"),(88,b"\xff\xff")]:
            h=bytearray(pe_header());h[offset:offset+2]=value
            self.assertFalse(pe_like(h))
    def test_invalid_elf(self):
        for offset,value in [(4,b"\x00"),(5,b"\x00"),(16,b"\x01\x00"),(52,b"\x00\x00")]:
            h=bytearray(elf_header());h[offset:offset+len(value)]=value
            self.assertFalse(elf_like(h))
    def test_double_extensions(self):
        self.assertIn(("double_extension","document_then_active"),inspect_name_header("invoice.PdF.ExE",b"fixture"))
        self.assertIn(("double_extension","document_then_active"),inspect_name_header("photo.jpg.lnk",b"fixture"))
        self.assertEqual(inspect_name_header("archive.tar.gz",b"fixture"),[])
        self.assertEqual(inspect_name_header("version.1.2.exe",b"fixture"),[])
    def test_bidi(self):
        self.assertIn(("bidi_filename","directional_control"),inspect_name_header("name\u202edoc.txt",b"fixture"))
        self.assertEqual(inspect_name_header("Zażółć.txt",b"fixture"),[])
    def test_normal_document_and_expected_pe(self):
        self.assertEqual(inspect_name_header("ordinary.pdf",b"%PDF-1.7 harmless"),[])
        self.assertEqual(inspect_name_header("fixture.exe",pe_header()),[])
    def test_header_check_bounded(self):
        p=self.root/"fixture.pdf"
        p.write_bytes(b"MZ"+b"\0"*(HEADER_LIMIT+30))
        with patch("shared.scanner.inspect_name_header",return_value=[]) as inspect:
            scan_file(p)
            self.assertEqual(len(inspect.call_args.args[1]),HEADER_LIMIT)
    def test_no_yara_match_not_clean(self):
        class Fake:
            def scan(self,data,stop):return Evidence("YARA","unknown","yara_no_match")
        p=self.root/"fixture.txt";p.write_bytes(b"harmless")
        self.assertEqual(scan_file(p,yara=Fake()).state,"unknown")
    def test_yara_exact_same_bytes(self):
        data=b"harmless\x00fixture"
        p=self.root/"fixture.txt";p.write_bytes(data)
        class Fake:
            def scan(inner,body,stop):
                self.assertEqual(body,data)
                return Evidence("YARA","review","yara_match","SyntheticRule")
        r=scan_file(p,yara=Fake())
        self.assertEqual(r.state,"review")
        self.assertEqual(r.sha256,hashlib.sha256(data).hexdigest())
    def test_yara_sample_limit(self):
        p=self.root/"fixture.txt";p.write_bytes(b"0123456789")
        class Fake:
            def scan(inner,*args):self.fail("oversized sample sent")
        with patch("shared.scanner.MAX_YARA_BYTES",5):
            r=scan_file(p,yara=Fake())
        self.assertEqual(r.state,"incomplete")
        self.assertTrue(any(e.code=="yara_size_limit" for e in r.evidence))
        self.assertEqual(MAX_YARA_BYTES,16*1024*1024)
    def test_changed_during_yara_invalidates_all(self):
        p=self.root/"fixture.txt";p.write_bytes(b"original")
        class Fake:
            def scan(inner,data,stop):
                p.write_bytes(b"edited source")
                return Evidence("YARA","review","yara_match")
        r=scan_file(p,yara=Fake())
        self.assertEqual(r.state,"incomplete")
        self.assertIsNone(r.sha256)
        self.assertEqual([e.code for e in r.evidence],["changed"])
    def test_scan_paths_propagates_yara(self):
        p=self.root/"fixture.txt";p.write_bytes(b"harmless")
        class Fake:
            def scan(inner,data,stop):return Evidence("YARA","review","yara_match")
        self.assertEqual(list(scan_paths([p],yara=Fake()))[0].state,"review")
    def test_monitor_uses_same_detection(self):
        p=self.root/"fixture.pdf.exe";p.write_bytes(b"harmless")
        events=[];m=FolderMonitor(self.root,stop=threading.Event())
        def emit(k,v):events.append((k,v))
        m.cycle(emit);m.cycle(emit)
        self.assertEqual([v.state for k,v in events if k=="result"],["review"])
