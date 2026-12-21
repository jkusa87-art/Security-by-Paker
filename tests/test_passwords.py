import unittest
from unittest.mock import patch
from shared.passwords import generate_password,GROUPS,ALPHABET

class PasswordTests(unittest.TestCase):
    def test_composition_and_length(self):
        for length in (16,24,128):
            for _ in range(10):
                value=generate_password(length)
                self.assertEqual(len(value),length)
                self.assertTrue(all(c in ALPHABET for c in value))
                self.assertTrue(all(any(c in group for c in value) for group in GROUPS))
    def test_invalid_length(self):
        for n in (False,0,15,129,24.0,"24"):
            with self.assertRaises(ValueError):generate_password(n)
    def test_csprng_interface(self):
        with patch("shared.passwords.secrets.choice",side_effect=list("A"*16+"Aa0!"*4)) as rng:
            self.assertEqual(generate_password(16),"Aa0!"*4)
            self.assertEqual(rng.call_count,32)
