"""Interface language of the operating system. GPL-3.0-only."""
import locale
import os

# Primary Windows language identifiers of the 14 family languages.
WINDOWS = {0x15: "pl", 0x09: "en", 0x07: "de", 0x0C: "fr", 0x0A: "es", 0x10: "it", 0x16: "pt",
           0x13: "nl", 0x05: "cs", 0x1B: "sk", 0x22: "uk", 0x19: "ru", 0x1F: "tr", 0x04: "zh"}


def from_windows(identifier):
    return WINDOWS.get(identifier & 0x3FF, "en")


def system_language():
    """Two-letter code. Python's own locale name on Windows is "Polish_Poland"."""
    if os.name == "nt":
        try:
            import ctypes
            return from_windows(ctypes.windll.kernel32.GetUserDefaultUILanguage())
        except (AttributeError, OSError):
            return "en"
    for name in ("LC_ALL", "LC_MESSAGES", "LANG"):
        if os.environ.get(name):
            return os.environ[name].split("_")[0].split(".")[0].lower()
    return (locale.getlocale()[0] or "en").split("_")[0].lower()
