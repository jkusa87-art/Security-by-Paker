"""Small, documented Windows integrations. Per-user, reversible, no service.

GPL-3.0-only.
"""
from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path
import re
import subprocess
import sys

NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
MENU_KEYS = (r"Software\Classes\*\shell\PakerSecurity", r"Software\Classes\Directory\shell\PakerSecurity",
             r"Software\Classes\Drive\shell\PakerSecurity")
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
APPROVED = r"Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved"


def known_folder(identifier, fallback):
    if os.name == "nt":
        try:
            import ctypes
            import uuid
            path = ctypes.c_wchar_p()
            guid = (ctypes.c_ubyte * 16).from_buffer_copy(uuid.UUID(identifier).bytes_le)
            if ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(guid), 0, None, ctypes.byref(path)) == 0:
                value = path.value
                ctypes.windll.ole32.CoTaskMemFree(path)
                if value:
                    return Path(value)
        except (OSError, AttributeError, ValueError):
            pass
    return Path.home() / fallback


def _xdg(name, fallback):
    try:
        text = (Path.home() / ".config/user-dirs.dirs").read_text(encoding="utf-8")
        match = re.search(r'(?m)^XDG_%s_DIR="\$HOME/([^"]+)"$' % name, text)
        if match:
            return Path.home() / match.group(1)
    except OSError:
        pass
    return Path.home() / fallback


def quick_locations():
    """Where new files usually land. Only existing folders are returned."""
    if os.name == "nt":
        found = [known_folder("374DE290-123F-4565-9164-39C4925E467B", "Downloads"),
                 known_folder("B4BFCC3A-DB2C-424C-B029-7FE99A87C641", "Desktop")]
    else:
        found = [_xdg("DOWNLOAD", "Downloads"), _xdg("DESKTOP", "Desktop")]
    return [p for i, p in enumerate(found) if p.is_dir() and p not in found[:i]]


def removable_drives():
    if os.name == "nt":
        import ctypes
        mask = ctypes.windll.kernel32.GetLogicalDrives()
        roots = [f"{chr(65 + i)}:\\" for i in range(26) if mask >> i & 1]
        return [Path(r) for r in roots if ctypes.windll.kernel32.GetDriveTypeW(r) == 2 and os.path.isdir(r)]
    found = []
    user = os.environ.get("USER", "")
    for base in (Path("/media") / user, Path("/run/media") / user):
        try:
            found += [p for p in base.iterdir() if p.is_dir()]
        except OSError:
            pass
    return found


def antivirus_health():
    """'good', 'attention' or None, as reported by Windows Security Center."""
    if os.name != "nt":
        return None
    try:
        import ctypes
        value = ctypes.c_int(-1)
        # WSC_SECURITY_PROVIDER_ANTIVIRUS = 4; health GOOD = 0
        code = ctypes.WinDLL("wscapi").WscGetSecurityProviderHealth(4, ctypes.byref(value))
        return None if code != 0 else "good" if value.value == 0 else "attention"
    except (OSError, AttributeError):
        return None


def defender_tool():
    """MpCmdRun.exe from Microsoft's own directories only; newest platform first."""
    if os.name != "nt":
        return None
    candidates = []
    data = os.environ.get("ProgramData")
    if data:
        platform = Path(data) / "Microsoft" / "Windows Defender" / "Platform"
        try:
            candidates = sorted(platform.glob("*/MpCmdRun.exe"),
                                key=lambda p: [int(n) for n in re.findall(r"\d+", p.parent.name)], reverse=True)
        except OSError:
            pass
    files = os.environ.get("ProgramFiles")
    if files:
        candidates.append(Path(files) / "Windows Defender" / "MpCmdRun.exe")
    return next((p for p in candidates if p.is_file()), None)


def defender_scan(path, stop=None, timeout=3600, tool=None):
    """(state, [(threat, [files])]). Detection only: Defender is told not to act.

    Path is a file or folder. States: clean, found, error, cancelled.
    """
    import tempfile
    import time
    tool = tool or defender_tool()
    if tool is None:
        return "error", []
    with tempfile.TemporaryFile() as output:
        try:
            process = subprocess.Popen(
                [str(tool), "-Scan", "-ScanType", "3", "-File", str(path), "-DisableRemediation"],
                stdin=subprocess.DEVNULL, stdout=output, stderr=output, creationflags=NO_WINDOW)
        except OSError:
            return "error", []
        deadline = time.monotonic() + timeout
        while process.poll() is None:
            stopped = stop is not None and stop.is_set()
            if stopped or time.monotonic() > deadline:
                process.kill()
                process.wait()
                return "cancelled" if stopped else "error", []
            time.sleep(.1)
        output.seek(0)
        data = output.read(1024 * 1024)
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        text = data.decode("oem" if os.name == "nt" else "latin-1", errors="replace")
    return defender_verdict(process.returncode, text)


def defender_verdict(code, text):
    # Exit code 2 also covers failures, so require a named threat in the output.
    found = []
    for line in text.splitlines():
        match = re.match(r"\s*(Threat|file|containerfile)\s*:\s*(\S.*?)\s*$", line)
        if match and match.group(1) == "Threat":
            found.append((match.group(2)[:200], []))
        elif match and found and len(found[-1][1]) < 200:
            found[-1][1].append(match.group(2).split("->")[0])
    if code == 2 and found:
        return "found", found
    return ("clean" if code == 0 and not found else "error"), []


def scan_command():
    if getattr(sys, "frozen", False):
        return f'"{Path(sys.executable).resolve()}" --scan "%1"'
    return None


def context_menu_enabled():
    if os.name != "nt":
        return False
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, MENU_KEYS[0] + r"\command") as key:
            return winreg.QueryValueEx(key, "")[0] == scan_command()
    except OSError:
        return False


def set_context_menu(enabled, label=""):
    """HKEY_CURRENT_USER only; removes exactly the keys it creates."""
    if os.name != "nt" or scan_command() is None:
        raise OSError("unsupported")
    import winreg
    for name in MENU_KEYS:
        if enabled:
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, name) as key:
                winreg.SetValueEx(key, "", 0, winreg.REG_SZ, label)
                winreg.SetValueEx(key, "Icon", 0, winreg.REG_SZ, str(Path(sys.executable).resolve()))
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, name + r"\command") as key:
                winreg.SetValueEx(key, "", 0, winreg.REG_SZ, scan_command())
        else:
            for child in (name + r"\command", name):
                try:
                    winreg.DeleteKey(winreg.HKEY_CURRENT_USER, child)
                except FileNotFoundError:
                    pass


@dataclass(frozen=True)
class StartupItem:
    name: str
    command: str
    target: str | None
    source: str
    enabled: bool = True


def command_target(command):
    """Executable (or script) a startup command refers to, if it can be told."""
    text = os.path.expandvars(command.strip())
    if text.startswith('"'):
        first, _, rest = text[1:].partition('"')
    else:
        match = re.match(r"(?i)(.+?\.(?:exe|com|bat|cmd|vbs|js|ps1|scr|lnk))(?=\s|$)", text)
        first = match.group(1) if match else text.split(" ")[0]
        rest = text[len(first):]
    base = re.split(r"[\\/]", first)[-1].lower().removesuffix(".exe")
    if base in ("cmd", "powershell", "pwsh", "wscript", "cscript", "mshta", "rundll32"):
        inner = re.search(r'(?i)"([^"]+\.(?:exe|dll|bat|cmd|vbs|js|ps1|hta))"|(\S+\.(?:exe|dll|bat|cmd|vbs|js|ps1|hta))', rest)
        if inner:
            return inner.group(1) or inner.group(2)
    return first or None


def startup_items():
    """Read-only list of ordinary logon entries for this user and computer."""
    items = []
    if os.name == "nt":
        import winreg

        def disabled(root, branch, name):
            try:
                with winreg.OpenKey(root, APPROVED + "\\" + branch) as key:
                    value = winreg.QueryValueEx(key, name)[0]
                    return bool(value) and bool(value[0] & 1)
            except (OSError, TypeError):
                return False

        for root, access, branch, source in (
                (winreg.HKEY_CURRENT_USER, 0, "Run", "user"),
                (winreg.HKEY_LOCAL_MACHINE, winreg.KEY_WOW64_64KEY, "Run", "computer"),
                (winreg.HKEY_LOCAL_MACHINE, winreg.KEY_WOW64_32KEY, "Run32", "computer")):
            try:
                with winreg.OpenKey(root, RUN_KEY, 0, winreg.KEY_READ | access) as key:
                    for i in range(500):
                        try:
                            name, value, _kind = winreg.EnumValue(key, i)
                        except OSError:
                            break
                        if isinstance(value, str) and value.strip():
                            items.append(StartupItem(name, value, command_target(value), source,
                                                     not disabled(root, branch, name)))
            except OSError:
                pass
        for variable, root, source in (("APPDATA", winreg.HKEY_CURRENT_USER, "user"),
                                       ("ProgramData", winreg.HKEY_LOCAL_MACHINE, "computer")):
            base = os.environ.get(variable)
            if not base:
                continue
            folder = Path(base) / "Microsoft/Windows/Start Menu/Programs/Startup"
            try:
                for p in sorted(folder.iterdir()):
                    if p.is_file() and p.name.lower() != "desktop.ini":
                        items.append(StartupItem(p.stem, str(p), str(p), source,
                                                 not disabled(root, "StartupFolder", p.name)))
            except OSError:
                pass
    else:
        folder = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "autostart"
        try:
            for p in sorted(folder.glob("*.desktop")):
                text = p.read_text(encoding="utf-8", errors="replace")[:65536]
                found = re.search(r"(?m)^Exec=(.+)$", text)
                name = re.search(r"(?m)^Name=(.+)$", text)
                if found:
                    items.append(StartupItem(name.group(1) if name else p.stem, found.group(1),
                                             command_target(found.group(1)), "user"))
        except OSError:
            pass
    return items[:500]


_TEMP = re.compile(r"(?i)\\(?:temp|tmp)\\|^/tmp/|^/var/tmp/")
_ODD = re.compile(r"(?i)\\(?:downloads|pobrane|public)\\|\$recycle")
_SCRIPT = re.compile(r"(?i)\.(?:vbs|vbe|js|jse|hta|ps1|bat|cmd|scr|wsf)$")


def startup_signal(item):
    """Reason to look closer, or None. Not a malware verdict."""
    from .clickfix import inspect_command
    if inspect_command(item.command) or re.search(r"(?i)-enc\w*\s|-w\w*\s+hidden|frombase64", item.command):
        return "command"
    target = item.target or ""
    if _TEMP.search(target):
        return "temporary"
    if _ODD.search(target):
        return "unusual_folder"
    if _SCRIPT.search(target):
        return "script"
    return None


def allow_foreground(pid):
    """Let a window opened by our own child process appear above the others."""
    if os.name != "nt":
        return False
    try:
        import ctypes
        from ctypes import wintypes
        allow = ctypes.WinDLL("user32").AllowSetForegroundWindow
        allow.argtypes, allow.restype = [wintypes.DWORD], wintypes.BOOL
        return bool(allow(pid))
    except (OSError, AttributeError):
        return False


def parental_control():
    """Path of the installed Parental Control by Paker, or None."""
    if os.name != "nt":
        return None
    import winreg
    try:
        key = r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\ParentalControl.exe"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as k:
            path = winreg.QueryValueEx(k, None)[0]
    except OSError:
        return None
    return path if os.path.isfile(path) else None
