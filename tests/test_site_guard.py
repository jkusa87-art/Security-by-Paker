import json
from pathlib import Path
import tempfile
import time
import unittest

from desktop.site_guard_session import SiteGuardSession
from shared import site_guard as guard

ON = {guard.RULE.lower(): {"Name": ["."], "GenericDNSServers": ";".join(guard.SERVERS)}}


class SiteGuardTests(unittest.TestCase):
    def test_state(self):
        self.assertEqual(guard.decide({}, {}), "off")
        self.assertEqual(guard.decide(ON, {}), "on")
        self.assertEqual(guard.decide(ON, {"x": {}}), "other")
        self.assertEqual(guard.decide({"{vpn}": {"Name": ["."]}}, {}), "other")
        self.assertEqual(guard.decide({"{vpn}": {"Name": [".firma.pl"]}}, {}), "off")
        self.assertEqual(guard.decide({guard.RULE.lower(): {"Name": ["."], "GenericDNSServers": "1.2.3.4"}}, {}), "off")

    def test_script_touches_only_own_rules(self):
        on, off = guard.script(True), guard.script(False)
        for text in (on, off):
            self.assertEqual(text.count("Remove-Item"), 1)
            self.assertNotIn("Set-DnsClientServerAddress", text)
        self.assertNotIn("New-Item", off)
        for name in (*guard.SERVERS, *guard.LOCAL):
            self.assertIn(name, on)

    def test_installer_removes_the_same_rules(self):
        text = (Path(__file__).resolve().parents[1] / "installer/preview.nsi").read_text(encoding="utf-8-sig")
        for value in (guard.RULE, guard.LOCAL_RULE, guard.TABLE):
            self.assertIn(value, text)

    def test_switch(self):
        world = {"state": "off", "runs": []}

        def run(result):
            def do(command):
                world["runs"].append(command)
                world["state"] = result
            return do
        current = lambda: world["state"]
        self.assertEqual(guard.switch(True, run=run("on"), current=current, check=lambda: False), "d_net")
        self.assertEqual(world["runs"], [])
        self.assertEqual(guard.switch(True, run=run("off"), current=current, check=lambda: True), "d_fail")
        self.assertIsNone(guard.switch(True, run=run("on"), current=current, check=lambda: True))
        self.assertIsNone(guard.switch(False, run=run("off"), current=current, check=lambda: False))
        world["state"] = "other"
        self.assertEqual(guard.switch(True, run=run("on"), current=current, check=lambda: True), "d_other")

    def test_network(self):
        def ask(quad9, dns4eu):
            return lambda server, name: quad9 if server == "9.9.9.9" else dns4eu
        self.assertTrue(guard.reachable(ask((3, False), None)))
        self.assertTrue(guard.reachable(ask(None, (0, True))))
        self.assertFalse(guard.reachable(ask(None, None)))
        self.assertFalse(guard.reachable(ask((0, True), (0, True))))  # the network answers by itself

    def test_browsers_with_own_dns(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder, mode in (("Google/Chrome", "automatic"), ("Microsoft/Edge", "secure")):
                path = root / folder / "User Data"
                path.mkdir(parents=True)
                (path / "Local State").write_text(json.dumps({"dns_over_https": {"mode": mode}}), encoding="utf-8")
            profile = root / "Mozilla/Firefox/Profiles/a.default"
            profile.mkdir(parents=True)
            (profile / "prefs.js").write_text('user_pref("network.trr.mode", 5);', encoding="utf-8")
            self.assertEqual(guard.bypassing(root, root), ["Edge"])
            (profile / "prefs.js").write_text('user_pref("network.trr.mode", 3);', encoding="utf-8")
            self.assertEqual(guard.bypassing(root, root), ["Edge", "Firefox"])
            self.assertEqual(guard.bypassing(root / "none", root / "none"), [])

    def test_session(self):
        class Fake:
            now = "off"
            def state(self): return self.now
            def switch(self, enabled):
                self.now = "on" if enabled else "off"
            def reachable(self): return False
            def bypassing(self): return ["Edge"]
        session = SiteGuardSession(Fake())

        def finish():
            for _ in range(200):
                done, problem = session.tick()
                if done:
                    return problem
                time.sleep(.01)
            self.fail("no result")
        session.change(True)
        self.assertTrue(session.busy)
        self.assertIsNone(finish())
        self.assertEqual(session.state, "on")
        finish()
        self.assertEqual(session.note(str), "d_down")
        session.answers = True
        self.assertEqual(session.note(lambda key: "{name}!"), "Edge!")


if __name__ == "__main__":
    unittest.main()
