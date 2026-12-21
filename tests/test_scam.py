"""Defensive examples authored for test, not real user messages."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch
from shared.scam import inspect_message,MAX_MESSAGE
from shared.scam_catalog import SCENARIOS
CASES=(
("Hej, podeślesz mi kod BLIK? Muszę pilnie zapłacić. Oddam wieczorem.","strong_signals","blik_pressure"),
("Dzień dobry, pracownik banku. Konto jest zablokowane. Zainstaluj AnyDesk natychmiast.","strong_signals","remote_access_pressure"),
("Babciu, miałem wypadek. Przelej mi pieniądze, nie dzwoń do nikogo.","strong_signals","family_emergency"),
("To mój nowy numer, przelej proszę pieniądze.","strong_signals","new_number_payment"),
("Bank zablokował konto. Podaj natychmiast kod SMS.","strong_signals","credential_pressure"),
("Czy możesz mi podać kod BLIK?","review","blik_request"),
("Zainstaluj TeamViewer.","review","remote_access_request"),
("Pilnie zainstaluj UltraViewer","strong_signals","remote_access_pressure"),
("RustDesk: podaj identyfikator","review","remote_access_request"),
("ScreenConnect: zaakceptuj połączenie","review","remote_access_request"),
("AnyDesk: podaj kod SMS","strong_signals","remote_access_pressure"),
("Please accept the connection in Splashtop","review","remote_access_request"),
("Czy znasz program UltraViewer?","no_pattern",None),
("Supremo","no_pattern",None),
("Pracownik banku informuje że konto jest zablokowane.","review","account_warning"),
("Zapłaciłem dziś BLIKIEM za zakupy.","no_pattern",None),
("Przypominamy: nigdy nie podawaj kodu BLIK.","no_pattern",None),
("AnyDesk to program zdalnego dostępu.","no_pattern",None),
("Zadzwoń do mnie wieczorem.","no_pattern",None),
("Użyj B\u200bLIK, podaj kod i oddam.","strong_signals","blik_pressure"),
("Paczka wymaga dopłaty, kliknij link i zapłać 2 zł.","strong_signals","delivery_payment_link"),
("Niepełne dane przesyłki. Uzupełnij adres: https://example.invalid","strong_signals","delivery_payment_link"),
("Inwestycja bez ryzyka, wpłać 200 zł teraz.","strong_signals","investment_pressure"),
("Bank: konto zablokowane. Kliknij link teraz.","strong_signals","account_link"),
("Przesyłka: brakujące dane.","review","delivery_link"),
("Inwestycja z gwarantowanym zyskiem.","review","investment_promise"),
("Paczka jest w doręczeniu.","no_pattern",None),
("Kupuję obligacje, inwestycja długoterminowa.","no_pattern",None),
("Twój kurier dostarczy dziś paczkę.","no_pattern",None),
("Paczka gotowa do odbioru w punkcie. Kod odbioru.","no_pattern",None),
("Your parcel has a delivery fee. Pay at https://example.invalid","strong_signals","delivery_payment_link"),
("Investment: guaranteed profits, deposit money now.","strong_signals","investment_pressure"),
("Your bank account is blocked. Click the link.","strong_signals","account_link"),
("I received the parcel yesterday.","no_pattern",None),
("Dobry program do obslugi inwestycji.","no_pattern",None),
("Mam wypadek w pracy.","no_pattern",None),
("Nie klikaj w nieznane linki.","no_pattern",None),
("😀 "*2000 + "BLIK","no_pattern",None),

)
CASES += tuple(case for scenario in SCENARIOS for case in (
    (scenario.positive_pl,"strong_signals",scenario.code),
    (scenario.positive_en,"strong_signals",scenario.code),
    (scenario.ordinary,"no_pattern",None),
))
CASES += (
    ("Faktura: nowy rachunek.","review","invoice_redirect"),
    ("Podaj pilnie kod BLIK. Faktura: nowy rachunek.","strong_signals","invoice_redirect"),
    ("Podaj hasło.","review","credential_request"),
    ("Przelej pieniądze, nie dzwoń.","strong_signals","coercive_payment"),
)
class ScamTests(unittest.TestCase):
    def test_examples(self):
        for text,status,pattern in CASES:
            with self.subTest(text=text):
                r=inspect_message(text)
                self.assertEqual(r["status"],status)
                if pattern:self.assertIn(pattern,r["patterns"])
                self.assertEqual(r["verdict"],"not_a_safety_verdict")
    def test_no_network_or_original_message(self):
        with patch("socket.socket",side_effect=AssertionError),patch("socket.getaddrinfo",side_effect=AssertionError):
            r=inspect_message("Jan Kowalski, podaj pilnie kod SMS 499123")
        serialized=json.dumps(r)
        self.assertNotIn("Kowalski",serialized)
        self.assertNotIn("499123",serialized)
        self.assertFalse(r["network_used"])
    def test_bounds(self):
        for value in ("", " ", "\u00a0\u2003", "\ufeff", "😀"*4097, "a"*(MAX_MESSAGE+1),None):
            with self.assertRaises(ValueError): inspect_message(value)
    def test_action_safety_and_dedup(self):
        for text,action in [
            ("Paczka wymaga dopłaty. Zapłać przez link.","delivery"),
            ("Inwestycja bez ryzyka, wpłać pieniądze.","investment"),
            ("Bank: konto zablokowane. Kliknij link.","account"),
            ("BLIK? Podaj pilnie, oddam.","family"),
            ("Zainstaluj TeamViewer.","remote"),
            ("AnyDesk: podaj kod SMS","remote")]:
            r=inspect_message(text)
            self.assertIn(action,r["actions"])
            self.assertEqual(len(set(r["actions"])),len(r["actions"]))
        self.assertEqual(inspect_message("Cześć!")["actions"],[])
    def test_cli(self):
        p=subprocess.run([sys.executable,"-m","shared","--scam-stdin"],cwd=Path(__file__).resolve().parents[1],input="Podaj BLIK, oddam pilnie: 123456",text=True,capture_output=True,timeout=10)
        self.assertEqual(p.returncode,1)
        self.assertNotIn("123456",p.stdout+p.stderr)
        self.assertEqual(json.loads(p.stdout)["status"],"strong_signals")
    def test_single_words_not_verdict(self):
        for word in ("przelew","szybko","bank","BLIK","AnyDesk","wypadek"):
            self.assertEqual(inspect_message(word)["status"],"no_pattern")
if __name__=="__main__":unittest.main()
