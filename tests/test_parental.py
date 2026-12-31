"""The Parental Control page against a scripted service; no pipe, no elevation."""
import os
import tempfile
import time
import tkinter as tk
import unittest
from unittest.mock import patch

from desktop import i18n_parental
from desktop.i18n import LANGUAGES
from shared import parental


class FakeService:
    """The subset of the service's protocol that the page uses."""
    def __init__(self):
        self.pin, self.fails, self.version = "2468", 0, parental.SERVICE_VERSION
        self.rules = {"S-1-kid": "on=0\nadult=0\nai=0\n" + "".join(f"day{i}=0,1440,1440\n" for i in range(7))}
        self.locked, self.bonus, self.log = 0, 0, []

    def __call__(self, request):
        command, _, rest = request.partition("\n")
        self.log.append(command)
        if command == "HELLO":
            return "OK\n" + ("1" if self.pin else "0") + "\n0" + ("\n" + self.version if self.version else "")
        pin, _, rest = rest.partition("\n")
        if pin != self.pin:
            self.fails += 1
            return "ERR\nwait\n60" if self.fails > 4 else "ERR\npin"
        if command == "LIST":
            on = int("on=1" in self.rules["S-1-kid"])
            return f"OK\nS-1-admin\tJacek\t1\t0\nS-1-kid\tZosia\t0\t{on}"
        sid, _, rest = rest.partition("\n")
        if command == "GET":
            return "OK\n" + self.rules.get(sid, "on=0\nadult=0\nai=0\n" + "".join(f"day{i}=0,1440,1440\n" for i in range(7)))
        if command == "SET":
            if sid == "S-1-admin" and "on=1" in rest:
                return "ERR\nadmin"
            self.rules[sid] = rest + "\n"
            return "OK"
        if command == "INFO":
            on = int("on=1" in self.rules.get(sid, ""))
            return f"OK\n{on}\n{1 - self.locked}\n{4500 + self.bonus * 60}\n{3 if self.locked else 0}\n2700\n120\n480\n1200\n{self.locked}\n0"
        if command == "ADD":
            self.bonus += int(rest)
            return "OK"
        if command == "LOCK":
            self.locked = int(rest)
            return "OK"
        if command == "REPORT":
            return "OK\nday\t2026-12-30\t5400\napp\trobloxplayerbeta.exe\t3000\napp\tchrome.exe\t1800\napp\tx.exe\t10\nday\t2026-12-31\t2700\napp\tchrome.exe\t2700"
        return "ERR"


class RulesTests(unittest.TestCase):
    def test_rules_round_trip(self):
        rules = parental.Rules.parse("on=1\nadult=1\nai=0\n".splitlines() + [f"day{i}=60,120,{i * 30}" for i in range(7)] + ["app=0,a,b.exe", "site=x.pl"])
        self.assertEqual((rules.on, rules.adult, rules.ai, rules.days[2], rules.apps, rules.sites), (True, True, False, [60, 120, 60], [["a,b.exe", 0]], ["x.pl"]))
        self.assertEqual(parental.Rules.parse(list(rules.lines())), rules)
        fresh = parental.Rules.parse(["on=0"] + [f"day{i}=0,1440,1440" for i in range(7)])
        self.assertEqual(fresh.days[0], [480, 1200, 120])

    def test_sites_and_programs(self):
        for text, expected in (("https://www.TikTok.com/@a?b", "tiktok.com"), ("*.a-b.pl", "a-b.pl"), ("pl", ""), ("1.2.3.4", ""), ("a b.pl", ""), ("x..pl", ""), ("-a.pl", "")):
            self.assertEqual(parental.clean_site(text), expected, text)
        for text, expected in (("Roblox", "robloxplayerbeta.exe"), (r"C:\Gry\Gra.EXE", "gra.exe"), ("moja gra", "moja gra.exe"), ("explorer.exe", ""), ("ParentalControl", ""), ("a|b", ""), ("", "")):
            self.assertEqual(parental.clean_exe(text), expected, text)

    def test_versions_and_errors(self):
        self.assertTrue(parental.older("") and parental.older("0.1.1") and not parental.older(parental.SERVICE_VERSION) and not parental.older("9.0.0"))
        def dead(_request):
            raise OSError
        for service, code in ((dead, "offline"), (lambda _r: "ERR\nwait\n60", "wait"), (lambda _r: "ERR", "other")):
            with self.assertRaises(parental.ParentalError) as caught:
                parental.ask("LIST", "1", exchange=service)
            self.assertEqual(caught.exception.code, code)
        self.assertRegex(parental.SETUP_SHA256, r"^[0-9a-f]{64}$")
        self.assertIn(parental.SERVICE_VERSION, parental.SETUP_URL)

    def test_every_text_has_every_language(self):
        self.assertEqual(set(i18n_parental.LANGS) | {"en"}, set(LANGUAGES))
        for row in i18n_parental.ROWS:
            self.assertEqual(len(row), 14, row[0])
            self.assertTrue(all(x.strip() for x in row), row[0])
        import re
        from pathlib import Path
        source = (Path(__file__).resolve().parents[1] / "desktop/parental_page.py").read_text(encoding="utf-8")
        for key in re.findall(r'(?:pt|pc_text|pc_button|pc_check)\((?:card, |line, |tips, )?"((?:[^"\\]|\\.)+)"', source):
            if key not in ("✕",):
                self.assertIn(key.replace("\\n", "\n"), i18n_parental.TEXTS)


class PageTests(unittest.TestCase):
    def test_pin_rules_and_all_views(self):
        try:
            root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        errors, service = [], FakeService()
        root.report_callback_exception = lambda kind, value, trace: errors.append(value)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"APPDATA": tmp, "LOCALAPPDATA": tmp, "XDG_DATA_HOME": tmp}), \
                patch("shared.parental.available", return_value=True), patch("shared.parental.installed", return_value="x"), \
                patch("shared.parental.exchange", service):
            from desktop.app import App
            app = App(root, automatic_setup=False)
            app.lang = "pl"
            app.refresh()

            def settle():
                deadline = time.monotonic() + 5
                root.update()
                while app.pc_calls and time.monotonic() < deadline:
                    root.update()
                    time.sleep(.01)
                root.update()
                self.assertEqual((app.pc_calls, errors), (0, []))
            app.tabs.select(app.parental_tab)
            settle()
            self.assertEqual(app.pc_stage, "pin")
            app.pc_login("0000")
            settle()
            self.assertEqual((app.pc_stage, app.pc_pin, app.pc_message), ("pin", "", "Zły PIN."))
            app.pc_login("2468")
            settle()
            self.assertEqual((app.pc_stage, app.pc_view, app.pc_accounts[app.pc_sel][1]), ("open", "Time", "Zosia"))
            app.pc_rules.on = True
            app.pc_rules.apps = [["robloxplayerbeta.exe", 30]]
            app.pc_show("Websites")
            settle()
            app.pc_sites.insert("end", "https://www.tiktok.com/x youtube.com")
            app.pc_save()
            settle()
            self.assertIn("site=tiktok.com\nsite=youtube.com", service.rules["S-1-kid"])
            self.assertIn("app=30,robloxplayerbeta.exe", service.rules["S-1-kid"])
            with patch("desktop.parental_page.messagebox.showinfo") as info:
                app.pc_sites.insert("end", "\nnie-strona")
                app.pc_save()
                app.pc_show("Report")
                self.assertEqual((info.call_count, app.pc_view), (2, "Websites"))
                app.pc_sites.delete("1.0", "end")
            for lang in ("pl", "de", "zh"):
                app.lang = lang
                app.refresh()
                for view in ("Today", "Time", "Games and apps", "Websites", "Report"):
                    app.pc_show(view)
                    settle()
            self.assertEqual(app.pc_report[0][0], "2026-12-31")
            app.pc_show("Today")
            settle()
            app.pc_minutes(15)
            settle()
            self.assertEqual(service.bonus, 15)
            app.pc_block(True)
            settle()
            self.assertEqual((service.locked, app.pc_number(1)), (1, 0))
            app.pc_choose(0)
            settle()
            app.pc_show("Time")
            settle()
            # Away for long: the PIN is asked again and not kept.
            app.tabs.select(app.start_tab)
            app.pc_left = time.monotonic() - 3600
            app.tabs.select(app.parental_tab)
            settle()
            self.assertEqual((app.pc_stage, app.pc_pin), ("pin", ""))
            service.version, app.pc_stage = "", None
            with patch("shared.parental.setup_path", return_value="x"):
                app.pc_look()
                settle()
            self.assertTrue(app.pc_old)
            service.pin = ""
            app.pc_look()
            settle()
            self.assertEqual(app.pc_stage, "nopin")
            with patch("shared.parental.installed", return_value=None):
                app.pc_look()
                settle()
                self.assertEqual(app.pc_stage, "off")
            app.closing = True
            root.destroy()
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
