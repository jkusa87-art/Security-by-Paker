"""Client of the Parental Control service (Parental-Control-by-Paker).

The service runs as SYSTEM and keeps the rules; this module only talks to it
over its local pipe and can start its bundled, pinned installer with
administrator consent. GPL-3.0-only.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import os
from pathlib import Path
import re
import sys

from .site_guard import packaged

# The installer built and tested in the program's own repository. dev/build_windows.py
# downloads exactly this file; it is checked again before every elevated start.
SERVICE_VERSION = "0.1.2"
SETUP_NAME = "ParentalControl-Windows.exe"
SETUP_SHA256 = "aaae2d164922626316f5b4c63c4689df2952910a2404d3aeb487e30f037d1174"
SETUP_URL = f"https://github.com/jkusa87-art/Parental-Control-by-Paker/releases/download/v{SERVICE_VERSION}/{SETUP_NAME}"
SETUP_FOLDER = "kontrola"
PIPE = r"\\.\pipe\PakerParentalControl"
APP_PATH = r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\ParentalControl.exe"

GAMES = (("Fortnite", "fortniteclient-win64-shipping.exe"), ("Roblox", "robloxplayerbeta.exe"), ("Minecraft", "minecraft.windows.exe"),
         ("Minecraft (Java)", "javaw.exe"), ("Counter-Strike 2", "cs2.exe"), ("League of Legends", "league of legends.exe"),
         ("Valorant", "valorant-win64-shipping.exe"), ("GTA V", "gta5.exe"), ("Steam", "steam.exe"), ("Epic Games", "epicgameslauncher.exe"),
         ("Discord", "discord.exe"), ("TikTok", "tiktok.exe"))
LIMITS = (0, 30, 60, 90, 120, 150, 180, 240, 300, 360, 480, 600, 1440)
APP_LIMITS = (0, 15, 30, 60, 90, 120, 180)


class ParentalError(Exception):
    """code: 'offline', 'pin', 'wait', 'short', 'admin', 'other'; detail e.g. seconds."""
    def __init__(self, code, detail=""):
        super().__init__(code)
        self.code, self.detail = code, detail


def available():
    """The Store build cannot install a system service, so it has no such page."""
    return os.name == "nt" and not packaged()


def installed():
    """Path of the installed service program, or None."""
    if os.name != "nt":
        return None
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, APP_PATH, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as key:
            path = winreg.QueryValueEx(key, None)[0]
    except OSError:
        return None
    return path if os.path.isfile(path) else None


def setup_path():
    path = Path(sys.executable).resolve().parent / SETUP_FOLDER / SETUP_NAME
    return path if getattr(sys, "frozen", False) and path.is_file() else None


def older(version, than=SERVICE_VERSION):
    parts = lambda v: tuple(int(x) for x in v.split("."))
    try:
        return parts(version) < parts(than)
    except (AttributeError, ValueError):
        return True  # 0.1.1 and earlier did not tell their version


# ---- pipe ---------------------------------------------------------------------
def _kernel():
    import ctypes
    from ctypes import wintypes as w
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateFileW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
    k.CreateFileW.restype = w.HANDLE
    k.CloseHandle.argtypes = [w.HANDLE]
    k.WaitNamedPipeW.argtypes = [w.LPCWSTR, w.DWORD]
    k.GetNamedPipeServerSessionId.argtypes = [w.HANDLE, ctypes.POINTER(w.ULONG)]
    k.SetNamedPipeHandleState.argtypes = [w.HANDLE, ctypes.POINTER(w.DWORD), w.LPVOID, w.LPVOID]
    k.WriteFile.argtypes = [w.HANDLE, w.LPCVOID, w.DWORD, ctypes.POINTER(w.DWORD), w.LPVOID]
    k.ReadFile.argtypes = [w.HANDLE, w.LPVOID, w.DWORD, ctypes.POINTER(w.DWORD), w.LPVOID]
    return ctypes, w, k


def exchange(request):
    """One request, one answer. Raises OSError when the service does not answer."""
    ctypes, w, k = _kernel()
    invalid = ctypes.c_void_p(-1).value
    # Exactly the rights the service grants to users: read, write, no new pipe ends.
    access = 0x120089 | 0x2 | 0x100
    for _ in range(4):
        pipe = k.CreateFileW(PIPE, access, 0, None, 3, 0, None)
        if pipe not in (None, invalid):
            break
        if ctypes.get_last_error() != 231:  # ERROR_PIPE_BUSY
            raise OSError("service unavailable")
        k.WaitNamedPipeW(PIPE, 1000)
    else:
        raise OSError("service busy")
    try:
        session = w.ULONG(1)
        # Services live in session 0. Anything else could be a child's program waiting for the PIN.
        if not k.GetNamedPipeServerSessionId(pipe, ctypes.byref(session)) or session.value:
            raise OSError("not a service")
        mode, count = w.DWORD(2), w.DWORD()
        k.SetNamedPipeHandleState(pipe, ctypes.byref(mode), None, None)
        data = request.encode("utf-8")
        if not k.WriteFile(pipe, data, len(data), ctypes.byref(count), None) or count.value != len(data):
            raise OSError("write failed")
        answer, buffer = b"", ctypes.create_string_buffer(8192)
        while True:
            done = k.ReadFile(pipe, buffer, len(buffer), ctypes.byref(count), None)
            if not done and ctypes.get_last_error() != 234:  # ERROR_MORE_DATA
                raise OSError("read failed")
            answer += buffer.raw[:count.value]
            if done:
                return answer.decode("utf-8", "replace")
    finally:
        k.CloseHandle(pipe)


def ask(command, *fields, exchange=None):
    """Lines after OK, or ParentalError."""
    try:
        lines = (exchange or globals()["exchange"])("\n".join((command, *fields))).split("\n")
    except OSError as exc:
        raise ParentalError("offline") from exc
    if lines[0] == "OK":
        return lines[1:]
    code = lines[1] if len(lines) > 1 else ""
    raise ParentalError(code if code in ("pin", "wait", "short", "admin", "nopin") else "other", lines[2] if len(lines) > 2 else "")


# ---- rules --------------------------------------------------------------------
@dataclass
class Rules:
    on: bool = False
    adult: bool = False
    ai: bool = False
    days: list = field(default_factory=lambda: [[480, 1200, 120]] * 5 + [[480, 1260, 180]] * 2)
    apps: list = field(default_factory=list)    # [exe, minutes]; 0 = blocked
    sites: list = field(default_factory=list)

    @classmethod
    def parse(cls, lines):
        rules, days = cls(), {}
        for line in lines:
            key, _, value = line.partition("=")
            if key in ("on", "adult", "ai"):
                setattr(rules, key, value == "1")
            elif re.fullmatch(r"day[0-6]", key):
                days[int(key[3])] = [int(x) for x in value.split(",")]
            elif key == "app":
                limit, _, exe = value.partition(",")
                rules.apps.append([exe, int(limit)])
            elif key == "site":
                rules.sites.append(value)
        untouched = not rules.on and not rules.apps and not rules.sites and all(d == [0, 1440, 1440] for d in days.values())
        if len(days) == 7 and not untouched:    # a new account starts with sensible hours instead of none
            rules.days = [days[i] for i in range(7)]
        return rules

    def lines(self):
        yield from (f"on={int(self.on)}", f"adult={int(self.adult)}", f"ai={int(self.ai)}")
        yield from (f"day{i}={a},{b},{c}" for i, (a, b, c) in enumerate(self.days))
        yield from (f"app={limit},{exe}" for exe, limit in self.apps)
        yield from (f"site={site}" for site in self.sites)


def clean_site(text):
    """'https://www.x.pl/a' -> 'x.pl'; '' when it is not a site address."""
    s = re.sub(r"^[a-z]+://", "", text.strip().lower())
    s = re.sub(r"^(\*\.)?(www\.)?", "", re.split(r"[/?#:]", s)[0])
    label = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
    return s if 4 <= len(s) <= 253 and re.fullmatch(rf"(?:{label}\.)+(?!\d+$){label}", s) else ""


KEEP = frozenset("""explorer winlogon csrss lsass services smss svchost wininit dwm logonui sihost ctfmon fontdrvhost taskhostw
runtimebroker userinit startmenuexperiencehost shellexperiencehost searchhost textinputhost applicationframehost lockapp conhost
dllhost consent parentalcontrol""".split())


def clean_exe(text):
    """File name of a game or program; '' when it is wrong or Windows needs it."""
    s = re.split(r"[\\/]", text.strip().lower())[-1]
    s = dict((name.lower(), exe) for name, exe in GAMES).get(s, s)
    if not s or len(s) > 200 or re.search(r'["<>|*?:;=\x00-\x1f]', s):
        return ""
    s = s if s.endswith(".exe") and len(s) > 4 else s + ".exe"
    return "" if s[:-4] in KEEP else s


def app_label(exe):
    return next((f"{name}  ({exe})" for name, known in GAMES if known == exe), exe)


# ---- elevated start -----------------------------------------------------------
def _run_elevated(path, arguments):
    """Exit code of the program, or None when consent was refused."""
    import ctypes
    from ctypes import wintypes as w

    class Info(ctypes.Structure):
        _fields_ = [("size", w.DWORD), ("mask", w.ULONG), ("hwnd", w.HWND), ("verb", w.LPCWSTR), ("file", w.LPCWSTR), ("parameters", w.LPCWSTR),
                    ("directory", w.LPCWSTR), ("show", ctypes.c_int), ("instance", w.HINSTANCE), ("id_list", w.LPVOID), ("cls", w.LPCWSTR),
                    ("key", w.HKEY), ("hot", w.DWORD), ("icon", w.HANDLE), ("process", w.HANDLE)]
    info = Info(ctypes.sizeof(Info), 0x40 | 0x400, None, "runas", str(path), arguments, None, 1)
    shell, kernel = ctypes.WinDLL("shell32", use_last_error=True), ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.WaitForSingleObject.argtypes = [w.HANDLE, w.DWORD]
    kernel.GetExitCodeProcess.argtypes = [w.HANDLE, ctypes.POINTER(w.DWORD)]
    kernel.CloseHandle.argtypes = [w.HANDLE]
    if not shell.ShellExecuteExW(ctypes.byref(info)) or not info.process:
        return None
    try:
        kernel.WaitForSingleObject(info.process, 0xFFFFFFFF)
        code = w.DWORD(1)
        kernel.GetExitCodeProcess(info.process, ctypes.byref(code))
        return code.value
    finally:
        kernel.CloseHandle(info.process)


def install():
    """Install or update the service with consent. True when it is in place."""
    path = setup_path()
    if path is None:
        return False
    ctypes, w, k = _kernel()
    # Opened without sharing writes or deletion: the file cannot be swapped between the check and the start.
    held = k.CreateFileW(str(path), 0x80000000, 1, None, 3, 0, None)
    if held in (None, ctypes.c_void_p(-1).value):
        return False
    try:
        if hashlib.sha256(path.read_bytes()).hexdigest() != SETUP_SHA256:
            return False
        return _run_elevated(path, "/S /CZESC") == 0 and installed() is not None
    finally:
        k.CloseHandle(held)


def set_first_pin():
    """The program's own small window: only an administrator may set a PIN without the old one."""
    path = installed()
    return path is not None and _run_elevated(path, "/pin") is not None
