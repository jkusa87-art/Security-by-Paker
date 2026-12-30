"""CI only: switches scam site blocking on and off in a disposable Windows."""
from __future__ import annotations

import os
from pathlib import Path
import socket
import subprocess
import sys
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shared import site_guard as guard


def look(name):
    try:
        return sorted({a[4][0] for a in socket.getaddrinfo(name, 80, socket.AF_INET)})
    except OSError:
        return []


def main():
    if os.name != "nt" or os.environ.get("GITHUB_ACTIONS") != "true":
        raise SystemExit("Only for a disposable CI computer")
    computer = os.environ["COMPUTERNAME"] + ".local"
    assert guard.state() == "off", guard.state()
    assert guard.reachable(), "Filters are not reachable from this network"
    data = urllib.request.urlopen("https://hole.cert.pl/domains/v2/domains.txt", timeout=60).read().decode().split()
    before = {}
    for name in reversed(data[-400:]):
        found = look(name)
        if found:
            before[name] = found
        if len(before) == 25:
            break
    test, own = look("test.joindns4.eu"), look(computer)
    try:
        assert guard.switch(True) is None and guard.state() == "on"
        after = {name: look(name) for name in before}
        stopped = [n for n in before if not set(after[n]) & set(before[n])]
        print(f"Live warning-list sites: {len(before)}, blocked: {len(stopped)}")
        assert len(before) >= 10 and len(stopped) >= len(before) * .85, after
        assert look("test.joindns4.eu") != test, "The filter is not used"
        for name in ("allegro.pl", "olx.pl", "ipko.pl", "mbank.pl", "gov.pl", "inpost.pl", "pakersoft.com", "microsoft.com"):
            assert look(name), name + " must keep working"
        assert look(computer) == own, "Home network names changed"
        assert guard.switch(True) is None, "Switching on twice"
    finally:
        problem = guard.switch(False)
    assert problem is None and guard.state() == "off"
    assert look("test.joindns4.eu") == test, "The former state did not return"
    left = subprocess.run(["reg", "query", "HKLM\\" + guard.TABLE, "/s"], capture_output=True, text=True).stdout
    assert guard.COMMENT not in left
    print("Scam site blocking: on, effective, off, nothing left")


if __name__ == "__main__":
    main()
