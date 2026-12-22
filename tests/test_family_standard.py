"""Paker program standard: languages, scanning during setup, banner."""
import json
from pathlib import Path
import string
import tempfile
import threading
import unittest
from unittest.mock import Mock
from unittest.mock import patch

from desktop import banner
from desktop.app import App
from desktop.i18n import LANGUAGES, STRINGS
from desktop.i18n_family import KEYS, TEXTS
from desktop.i18n_tools import KEYS as TOOL_KEYS, TEXTS as TOOL_TEXTS
from desktop.ui_copy import UI_STRINGS
from shared.system_language import from_windows

ROOT = Path(__file__).resolve().parents[1]


def fields(text):
    return sorted(x[1] for x in string.Formatter().parse(text) if x[1])


class Standard(unittest.TestCase):
    def test_windows_language_identifiers(self):
        for identifier, code in ((0x0415, "pl"), (0x0409, "en"), (0x0809, "en"), (0x0407, "de"), (0x0C07, "de"),
                                 (0x0416, "pt"), (0x0816, "pt"), (0x0422, "uk"), (0x0804, "zh"), (0x041D, "en")):
            self.assertEqual(from_windows(identifier), code)

    def test_main_screens_are_translated(self):
        self.assertEqual(set(TEXTS), set(LANGUAGES) - {"pl", "en"})
        self.assertEqual(set(TOOL_TEXTS), set(TEXTS))
        self.assertEqual(len(TOOL_KEYS), len(set(TOOL_KEYS)))
        self.assertFalse(set(TOOL_KEYS) & set(KEYS))
        text = lambda lang, key: STRINGS[lang].get(key) or UI_STRINGS[lang].get(key)
        for lang in TEXTS:
            for key in KEYS + TOOL_KEYS:
                self.assertEqual(fields(text(lang, key)), fields(text("en", key)), (lang, key))
                if len(text("en", key)) > 20:
                    self.assertNotEqual(text(lang, key), text("en", key), (lang, key))

    def test_advanced_tools_have_no_english_leftovers(self):
        groups = ("vault_", "monitor_", "process_", "isolation_", "feed_", "yara_", "clam_", "evidence_")
        unused = {"process_scam_context"}
        for lang in TOOL_TEXTS:
            for catalogue in (STRINGS, UI_STRINGS):
                for key, english in catalogue["en"].items():
                    if key.startswith(groups) and key not in unused and len(english) > 20:
                        self.assertNotEqual(catalogue[lang][key], english, (lang, key))

    def test_database_setup_does_not_block_scanning(self):
        app = App.__new__(App)
        app.closing = app.running = app.isolation_busy = app.yara_busy = app.feed_busy = app.clam_connecting = False
        app.monitor_window = None
        app.clam_update_stop = threading.Event()
        self.assertTrue(app.busy())
        self.assertFalse(app.scan_blocked())

    def test_scan_stops_a_refresh_and_starts_afterwards(self):
        app = App.__new__(App)
        app.closing = app.running = app.isolation_busy = app.yara_busy = app.feed_busy = app.clam_connecting = False
        app.monitor_window = None
        app.clam = Mock()
        app.clam.last_database_status.state = "recent_header"
        stop = app.clam_update_stop = threading.Event()
        later = []
        app.root = type("Root", (), {"after": lambda self, delay, action: later.append(action)})()
        self.assertTrue(app.start(["x"]))
        self.assertTrue(stop.is_set() and app.update_yielded and len(later) == 1)
        self.assertFalse(app.running)

    def test_pictures_for_every_language_and_theme(self):
        folder = ROOT / "shared/assets/bar"
        for code in LANGUAGES:
            self.assertTrue((folder / f"flag-{code}.png").is_file() and (folder / f"menu-{code}.png").is_file())
        for mode in ("light", "dark"):
            for kind in ("system", "light", "dark", "settings"):
                self.assertTrue((folder / f"{kind}-{mode}.png").is_file())


class Banner(unittest.TestCase):
    def test_shipped_list(self):
        items = banner.parse((banner.BUNDLED / "banners.json").read_text(encoding="utf-8"), "windows")
        self.assertGreater(len(items), 10)
        self.assertNotIn("security", [i["id"] for i in items])
        for item in items:
            self.assertTrue((banner.BUNDLED / (item["id"] + ".png")).is_file(), item["id"])
            self.assertEqual(set(item["titles"]), set(LANGUAGES))
        self.assertEqual(set(banner.SEE), set(LANGUAGES))

    def test_only_own_addresses(self):
        good = {"id": "a", "titles": {"en": "A"}, "text": {"en": "b"}, "url": "https://pakersoft.com/", "icon": "banner/a.png"}
        for change in ({"url": "https://pakersoft.com.evil.example/"}, {"url": "http://pakersoft.com/"}, {"id": "../a"},
                       {"id": "security"}, {"platforms": ["android"]}, {"titles": {}}):
            self.assertEqual(banner.parse(json.dumps({"banners": [{**good, **change}]}), "windows"), [])
        self.assertEqual(banner.parse(json.dumps({"banners": [{**good, "icon": "https://evil.example/a.png"}]}), "windows")[0]["icon"], "")
        self.assertEqual(banner.parse(json.dumps({"banners": [{**good, "icon": "https://jkusa87-art.github.io/img/a.png?v=2"}]}), "windows")[0]["icon"], "img/a.png")

    def test_failed_refresh_keeps_the_shipped_list(self):
        with tempfile.TemporaryDirectory() as folder:
            feed = banner.Feed(folder)
            for answer in (b"not json", b'{"banners":[]}'):
                with patch.object(banner, "download", return_value=answer):
                    self.assertFalse(feed.refresh())
            self.assertGreater(len(feed.items()), 10)


if __name__ == "__main__":
    unittest.main()
