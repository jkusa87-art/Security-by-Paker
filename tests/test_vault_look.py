"""Rendered checks of the separate vault window and its start. Fictitious data only."""
import json
import os
from pathlib import Path
import sys
import tempfile
import tkinter as tk
from tkinter import ttk
import unittest
from unittest.mock import Mock, patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from desktop.app import App
from desktop.i18n import LANGUAGES, STRINGS
from desktop.vault_app import saved_dark
from desktop.vault_window import VaultWindow
from desktop.verdicts import checked_count, group
from shared.scanner import Evidence, Result


def buttons(widget):
    for child in widget.winfo_children():
        if isinstance(child, ttk.Button):
            yield child
        yield from buttons(child)


class VaultLook(unittest.TestCase):
    def test_every_button_is_visible_at_the_smallest_size(self):
        for language in LANGUAGES:
            try:
                root = tk.Tk()
            except tk.TclError:
                self.skipTest("no display")
            try:
                tr = lambda key: STRINGS[language].get(key, STRINGS["en"].get(key, key))
                window = VaultWindow(root, tr, standalone=True, dark=language == "de")
                width, height = root.minsize()
                root.geometry(f"{width}x{height}+0+0")
                root.after(120, root.quit)
                root.mainloop()
                found = list(buttons(root))
                self.assertEqual(len(found), 9)
                for button in found:
                    with self.subTest(language=language, text=button.cget("text")):
                        parent = button.master
                        self.assertGreaterEqual(button.winfo_height(), button.winfo_reqheight())
                        self.assertGreaterEqual(button.winfo_width(), button.winfo_reqwidth())
                        self.assertLessEqual(button.winfo_y() + button.winfo_height(), parent.winfo_height())
                        while parent is not root:
                            self.assertLessEqual(parent.winfo_y() + parent.winfo_height(), parent.master.winfo_height())
                            parent = parent.master
                self.assertTrue(window.status.winfo_ismapped() and window.timer.winfo_ismapped())
                window.lock()
            finally:
                try:
                    root.destroy()
                except tk.TclError:
                    pass

    def test_theme_is_read_from_the_settings(self):
        with tempfile.TemporaryDirectory() as temp, patch.dict(os.environ, {"APPDATA": temp}):
            self.assertIsNone(saved_dark())
            path = Path(temp) / "Security-by-Paker" / "preferences.json"
            path.parent.mkdir()
            for theme, expected in (("dark", True), ("light", False), ("system", None), ([], None)):
                path.write_text(json.dumps({"theme": theme}) if theme != [] else "[]", encoding="utf-8")
                self.assertIs(saved_dark(), expected)


class VaultStart(unittest.TestCase):
    def app(self):
        app = App.__new__(App)
        app.root, app.closing, app.running, app.lang = Mock(), False, True, "pl"
        app.vault_failed = Mock()
        return app

    def test_opens_during_a_scan_and_may_take_the_foreground(self):
        app = self.app()
        process = Mock(pid=41)
        process.poll.return_value = None
        with patch("desktop.app.subprocess.Popen", return_value=process), \
                patch("desktop.app.windows.allow_foreground") as allow:
            app.launch_vault()
        allow.assert_called_once_with(41)
        app.root.after.assert_called_once()
        app.vault_failed.assert_not_called()

    def test_reports_a_failed_start_only(self):
        for code, reports in ((0, 0), (1, 1), (3221225477, 1)):
            app = self.app()
            app.watch_vault(Mock(poll=Mock(return_value=code)))
            self.assertEqual(app.vault_failed.call_count, reports)
        app = self.app()
        with patch("desktop.app.subprocess.Popen", side_effect=OSError):
            app.launch_vault()
        app.vault_failed.assert_called_once()


class CheckedCount(unittest.TestCase):
    def test_total_matches_the_groups_and_never_drops_when_cancelled(self):
        def result(state, digest=True, code="x"):
            return Result("f", state, sha256="a" * 64 if digest else None, evidence=[Evidence("Paker", state, code)])
        results = [result("unknown")] * 5 + [result("no_detections")] * 3 + [result("review")] + \
                  [result("incomplete", False)] * 2 + [result("incomplete")] * 2
        running = checked_count(results)
        self.assertEqual(running, 9)
        results.append(result("cancelled"))
        self.assertEqual(checked_count(results), running)
        groups = [group(r) for r in results]
        self.assertEqual(running, groups.count("ok") + groups.count("attention"))


if __name__ == "__main__":
    unittest.main()
