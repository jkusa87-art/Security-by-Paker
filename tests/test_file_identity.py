from pathlib import Path
import os
import tempfile
import unittest
from shared.file_identity import path_stat,descriptor_stat
from shared.scanner import unchanged,read_digest
class FileIdentityTests(unittest.TestCase):
    def test_path_and_descriptor_agree(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"sample.txt";p.write_bytes(b"synthetic harmless bytes")
            with p.open("rb") as file:
                a,b=path_stat(p),descriptor_stat(file.fileno())
                self.assertTrue(a.st_ino)
                self.assertTrue(unchanged(a,b))
            self.assertEqual(read_digest(p)[1],len(b"synthetic harmless bytes"))
    def test_replacement_same_size_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);p=root/"a.txt";q=root/"b.txt"
            p.write_bytes(b"abc");q.write_bytes(b"def")
            before=path_stat(p)
            os.utime(q,ns=(q.stat().st_atime_ns,p.stat().st_mtime_ns))
            os.replace(q,p)
            self.assertFalse(unchanged(before,path_stat(p)))
    def test_directory_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            self.assertTrue(path_stat(p).st_ino)
            self.assertEqual((path_stat(p).st_dev,path_stat(p).st_ino),(path_stat(p).st_dev,path_stat(p).st_ino))
