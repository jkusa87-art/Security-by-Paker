"""Blocks known scam and malware sites in the whole Windows, by choice.

One Name Resolution Policy Table (NRPT) rule sends name lookups to protective
public DNS services; a second one leaves home network names alone. Network
adapters are never changed, so removing the two keys restores the former state.
GPL-3.0-only.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import secrets
import socket
import struct

# DNS4EU protective resolver first, Quad9 when it does not answer. Both filter.
SERVERS = ("86.54.11.1", "86.54.11.201", "9.9.9.9")
LOCAL = (".local", ".lan", ".home", ".home.arpa", ".internal", ".localdomain", ".intranet", ".fritz.box")
COMMENT = "PakerSecurity"
RULE = "{7d0c5f1e-3b52-4f0e-9c61-50414b455201}"
LOCAL_RULE = "{7d0c5f1e-3b52-4f0e-9c61-50414b455202}"
TABLE = r"SYSTEM\CurrentControlSet\Services\Dnscache\Parameters\DnsPolicyConfig"
POLICY = r"SOFTWARE\Policies\Microsoft\Windows NT\DNSClient\DnsPolicyConfig"


def packaged():
    """Microsoft Store build: Windows would not remove the rule with the app."""
    try:
        import ctypes
        size = ctypes.c_uint32(0)
        return ctypes.windll.kernel32.GetCurrentPackageFullName(ctypes.byref(size), None) != 15700
    except (AttributeError, OSError):
        return False


def supported():
    return os.name == "nt" and not packaged()


def script(enabled):
    """Fixed text only; nothing from the user or the network is inserted."""
    base = "HKLM:\\" + TABLE
    lines = ["$ErrorActionPreference='Stop'", f"$b='{base}'",
             f"foreach($k in '{RULE}','{LOCAL_RULE}'){{if(Test-Path \"$b\\$k\"){{Remove-Item \"$b\\$k\" -Recurse -Force}}}}"]
    if enabled:
        lines.append("if(!(Test-Path $b)){New-Item $b -Force|Out-Null}")
        for key, names, servers in ((LOCAL_RULE, LOCAL, ""), (RULE, (".",), ";".join(SERVERS))):
            listed = ",".join(f"'{n}'" for n in names)
            lines += [f"$k=\"$b\\{key}\"", "New-Item $k -Force|Out-Null",
                      f"New-ItemProperty $k -Name Name -PropertyType MultiString -Value @({listed})|Out-Null",
                      "New-ItemProperty $k -Name Version -PropertyType DWord -Value 2|Out-Null",
                      "New-ItemProperty $k -Name ConfigOptions -PropertyType DWord -Value 8|Out-Null",
                      f"New-ItemProperty $k -Name GenericDNSServers -PropertyType String -Value '{servers}'|Out-Null",
                      f"New-ItemProperty $k -Name Comment -PropertyType String -Value '{COMMENT}'|Out-Null"]
    lines.append("Clear-DnsClientCache")
    return ";".join(lines)


def _subkeys(path):
    import winreg
    found = {}
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as table:
            for i in range(1000):
                try:
                    name = winreg.EnumKey(table, i)
                except OSError:
                    break
                values = {}
                try:
                    with winreg.OpenKey(table, name) as key:
                        for value in ("Name", "GenericDNSServers"):
                            try:
                                values[value] = winreg.QueryValueEx(key, value)[0]
                            except OSError:
                                pass
                except OSError:
                    continue
                found[name.lower()] = values
    except OSError:
        pass
    return found


def decide(local, policy):
    """'on', 'off' or 'other' from the two rule tables."""
    if policy:
        return "other"  # Windows ignores local rules when a company sets its own
    mine = local.get(RULE.lower(), {})
    if mine.get("GenericDNSServers") == ";".join(SERVERS) and "." in (mine.get("Name") or ()):
        return "on"
    for key, values in local.items():
        if key != RULE.lower() and "." in (values.get("Name") or ()):
            return "other"  # typically a VPN that already directs every lookup
    return "off"


def state():
    return decide(_subkeys(TABLE), _subkeys(POLICY)) if supported() else "unsupported"


def query(server, name, timeout=2.5):
    """(code, has answers) of one plain DNS question, or None without a reply."""
    ident = secrets.token_bytes(2)
    question = b"".join(bytes([len(p)]) + p.encode("ascii") for p in name.split(".")) + b"\0\0\1\0\1"
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(timeout)
        try:
            s.connect((server, 53))
            s.send(ident + b"\1\0\0\1\0\0\0\0\0\0" + question)
            data = s.recv(4096)
        except OSError:
            return None
    if len(data) < 12 or data[:2] != ident or not data[2] & 0x80:
        return None
    return data[3] & 15, struct.unpack(">H", data[6:8])[0] > 0


def reachable(ask=query):
    """False when this network blocks the filters or answers in their place."""
    # Quad9 keeps this name for testing: a real answer means somebody else replied.
    test = ask(SERVERS[2], "isitblocked.org")
    if test is not None and test[0] == 0 and test[1]:
        return False
    if test is not None and test[0] == 3:
        return True
    return any(ask(server, "pakersoft.com") == (0, True) for server in SERVERS[:2])


def _run_elevated(command, timeout=120):
    """Windows asks for administrator consent; True only when the command succeeded."""
    import ctypes
    from ctypes import wintypes as W

    class Info(ctypes.Structure):
        _fields_ = [("size", W.DWORD), ("mask", W.ULONG), ("window", W.HWND), ("verb", W.LPCWSTR), ("file", W.LPCWSTR),
                    ("arguments", W.LPCWSTR), ("folder", W.LPCWSTR), ("show", ctypes.c_int), ("instance", W.HINSTANCE),
                    ("ids", ctypes.c_void_p), ("cls", W.LPCWSTR), ("clskey", W.HKEY), ("hotkey", W.DWORD),
                    ("icon", W.HANDLE), ("process", W.HANDLE)]
    buffer = ctypes.create_unicode_buffer(260)
    ctypes.windll.kernel32.GetSystemDirectoryW(buffer, 260)
    shell = Path(buffer.value) / "WindowsPowerShell/v1.0/powershell.exe"
    if not shell.is_file():
        return False
    quoted = command.replace('"', '\\"')
    info = Info(size=ctypes.sizeof(Info), mask=0x40 | 0x100, verb="runas", file=str(shell), folder=buffer.value, show=0,
                arguments=f'-NoLogo -NoProfile -NonInteractive -WindowStyle Hidden -Command "{quoted}"')
    launch = ctypes.WinDLL("shell32", use_last_error=True).ShellExecuteExW
    launch.argtypes, launch.restype = [ctypes.POINTER(Info)], W.BOOL
    if not launch(ctypes.byref(info)) or not info.process:
        return False
    kernel = ctypes.WinDLL("kernel32")
    kernel.WaitForSingleObject.argtypes = [W.HANDLE, W.DWORD]
    kernel.GetExitCodeProcess.argtypes = [W.HANDLE, ctypes.POINTER(W.DWORD)]
    kernel.CloseHandle.argtypes = [W.HANDLE]
    code = W.DWORD(1)
    done = kernel.WaitForSingleObject(info.process, timeout * 1000) == 0
    kernel.GetExitCodeProcess(info.process, ctypes.byref(code))
    kernel.CloseHandle(info.process)
    return done and code.value == 0


def switch(enabled, *, run=_run_elevated, current=state, check=reachable):
    """None when done, otherwise the key of the message for the user."""
    before = current()
    if before == "unsupported" or enabled and before == "other":
        return "d_other"
    if enabled and not check():
        return "d_net"  # nothing was changed
    run(script(enabled))
    return None if (current() == "on") == enabled else "d_fail"


def bypassing(local=None, roaming=None):
    """Browsers set to use only their own encrypted DNS, which skips this rule."""
    local = Path(local or os.environ.get("LOCALAPPDATA", ""))
    roaming = Path(roaming or os.environ.get("APPDATA", ""))
    found = []
    for name, folder in (("Chrome", "Google/Chrome"), ("Edge", "Microsoft/Edge"), ("Brave", "BraveSoftware/Brave-Browser")):
        try:
            data = json.loads((local / folder / "User Data/Local State").read_text(encoding="utf-8"))
            if data["dns_over_https"]["mode"] == "secure":
                found.append(name)
        except (OSError, ValueError, KeyError, TypeError):
            pass
    try:
        for prefs in (roaming / "Mozilla/Firefox/Profiles").glob("*/prefs.js"):
            text = prefs.read_text(encoding="utf-8", errors="replace")
            if re.search(r'"(?:network\.trr|doh-rollout)\.mode", [23]\)', text):
                found.append("Firefox")
                break
    except OSError:
        pass
    return found
