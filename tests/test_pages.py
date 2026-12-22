import os
from pathlib import Path
import tempfile
import time
import tkinter as tk
import unittest
from unittest.mock import patch
from desktop.i18n import LANGUAGES, STRINGS
from desktop.pages_copy import KEYS, PAGES
from desktop.session_store import History, KnownFiles
from desktop.verdicts import as_url, check_text, group, overview, unverified_reason
from shared.cert_feed import inspect_message_with_cert, inspect_with_cert
from shared.scanner import Evidence, Result


def result(state, *evidence, sha="a" * 64):
    return Result("x", state, 1, sha, [Evidence(*e) for e in evidence])


class VerdictTests(unittest.TestCase):
    def test_groups(self):
        self.assertEqual(group(result("detected")), "attention")
        self.assertEqual(group(result("review")), "attention")
        self.assertEqual(group(result("review"), ["a" * 64]), "ok")
        self.assertEqual(group(result("detected"), ["a" * 64]), "attention")
        self.assertEqual(group(result("incomplete", ("ClamAV", "incomplete", "clam_db_stale"))), "ok")
        self.assertEqual(group(result("incomplete", ("ClamAV", "incomplete", "engine_encrypted"))), "unchecked")
        self.assertEqual(group(Result("x", "skipped")), "unchecked")

    def test_overview_is_never_green_without_an_engine(self):
        self.assertEqual(overview()[:3], ("review", "down", "s_nodb"))
        self.assertEqual(overview(last=True)[2], "s_nodb")
        self.assertEqual(overview(engine=True)[2], "s_old")
        self.assertEqual(overview(engine=True, fresh=True)[0], "success")
        self.assertEqual(overview(defender=True, last=True)[2], "s_clean")
        self.assertEqual(overview(defender=True, last=True, pending=1)[0], "review")
        self.assertEqual(overview(defender=True, pending=1, danger=True)[0], "danger")

    def test_reason_for_unverified_files_is_true(self):
        old, none, off = (result("incomplete", ("ClamAV", "incomplete", "clam_db_stale")),
                          result("incomplete", ("ClamAV", "incomplete", "clam_db_missing")),
                          result("unknown", ("ClamAV", "unknown", "engine_disabled")))
        self.assertEqual(unverified_reason([old, off]), "s_old")
        self.assertEqual(unverified_reason([none]), "r_ok_weak")
        self.assertEqual(unverified_reason([off]), "r_ok_weak")
        self.assertEqual(unverified_reason([old], interrupted=True), "r_cut_text")

    def test_links(self):
        self.assertEqual(as_url("example.org/a"), "https://example.org/a")
        self.assertEqual(as_url(" http://example.org "), "http://example.org")
        for text in ("Cześć", "two words.pl here", "", "3.50"):
            self.assertIsNone(as_url(text), text)

    def test_text_check(self):
        def check(text):
            words = {**STRINGS["pl"], **PAGES["pl"]}
            return check_text(words.__getitem__, text, inspect_with_cert, inspect_message_with_cert)
        self.assertEqual(check("mshta https://x.test/captcha")[0], "danger")
        tone, _title, reasons, advice = check("Hej, wyślij mi pilnie kod BLIK, zaraz oddam")
        self.assertEqual(tone, "danger")
        self.assertTrue(reasons and advice)
        self.assertEqual(check("Spotkajmy się jutro o 15:00.")[0], "neutral")
        self.assertIn(check("https://example.org/")[0], ("neutral", "review"))
        with self.assertRaises(ValueError):
            check("   ")


class CopyTests(unittest.TestCase):
    def test_every_language_is_complete(self):
        import re
        self.assertEqual(set(PAGES), set(LANGUAGES))
        for lang, texts in PAGES.items():
            for key in KEYS:
                self.assertTrue(texts[key].strip(), (lang, key))
                self.assertEqual(sorted(re.findall(r"{\w+}", texts[key])), sorted(re.findall(r"{\w+}", PAGES["en"][key])), (lang, key))


class StoreTests(unittest.TestCase):
    def test_history_and_known_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            history = History(tmp)
            for i in range(105):
                history.add("s_quick", i, 5, 0, 1)
            again = History(tmp)
            self.assertEqual((len(again.items), again.items[0]["time"]), (100, 104))
            known = KnownFiles(tmp)
            known.add("b" * 64)
            self.assertIn("b" * 64, KnownFiles(tmp))
            (Path(tmp) / "scan-history.json").write_text('[{"kind":"evil"},7]', encoding="utf-8")
            (Path(tmp) / "known-files.json").write_text("{broken", encoding="utf-8")
            self.assertEqual((History(tmp).items, len(KnownFiles(tmp))), ([], 0))


class WindowTests(unittest.TestCase):
    def test_scan_quarantine_and_languages_in_the_real_window(self):
        try:
            root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        from desktop.app import App
        import faulthandler
        faulthandler.dump_traceback_later(90, exit=True)
        self.addCleanup(faulthandler.cancel_dump_traceback_later)
        errors = []
        root.report_callback_exception = lambda kind, value, trace: errors.append(value)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"APPDATA": tmp, "LOCALAPPDATA": tmp, "XDG_DATA_HOME": tmp}), \
                patch("desktop.pages.messagebox.showwarning", side_effect=AssertionError("unexpected message")):
            app = App(root, automatic_setup=False)
            app.lang = "pl"
            app.defender_enabled.set(False)
            app.refresh()
            folder = Path(tmp).resolve() / "Pobrane"
            folder.mkdir()
            (folder / "umowa.txt").write_text("ordinary", encoding="utf-8")
            bad = folder / "faktura.pdf.exe"
            bad.write_bytes(b"MZ harmless" * 20)
            for name in list("abc"):
                (folder / (name + ".txt")).write_text(name, encoding="utf-8")

            def scan():
                self.assertTrue(app.start([folder], kind="s_quick"))
                deadline = time.monotonic() + 20
                while app.running and time.monotonic() < deadline:
                    root.update()
                    time.sleep(.01)
                self.assertFalse(app.running)
            scan()
            self.assertEqual(len(app.attention()), 1)
            self.assertEqual(app.history.items[0]["review"], 1)
            app.move_to_quarantine(app.attention()[0])
            self.assertFalse(bad.exists())
            self.assertEqual(app.attention(), [])
            app.quarantine.restore(app.quarantine.items()[0].id)
            scan()
            app.keep_file(app.attention()[0])
            scan()
            self.assertEqual(app.attention(), [])
            # A Defender finding is shown even for a file marked as known.
            threat = [("Trojan:Win32/Test", [str(bad)])]
            with patch("shared.windows_integration.defender_scan", return_value=("found", threat)):
                app.defender_tool = Path("MpCmdRun.exe")
                app.defender_enabled.set(True)
                scan()
            flagged = [app.results[i] for i in app.attention()]
            self.assertEqual([(r.state, Path(r.path).name) for r in flagged], [("detected", "faktura.pdf.exe")])
            self.assertEqual({r.state for r in app.results if r not in flagged}, {"no_detections"})
            app.defender_tool = None
            # Interrupted scan: say so, and do not count the unfinished file as a failure.
            app.results = [result("unknown", ("ClamAV", "unknown", "engine_disabled")),
                           result("cancelled", ("Paker", "cancelled", "cancelled"))]
            app.lang, app.phase, app.resolved = "pl", "cancelled", set()
            app.refresh()
            self.assertEqual(app.scan_title.cget("text"), "Skan przerwany")
            self.assertEqual(app.scan_note.cget("text"), "Sprawdzone pliki: 1")
            self.assertEqual(app.group_rows["ok"][2].cget("text"), PAGES["pl"]["r_cut_text"])
            self.assertFalse(app.group_rows["unchecked"][0].winfo_manager())
            app.phase = "finished"
            for lang in LANGUAGES:
                app.lang = lang
                app.refresh()
                for page in app.tabs.tabs():
                    app.tabs.select(page)
                    root.update()
            app.close()
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline:
                try:
                    root.update()
                except tk.TclError:
                    break
            self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
