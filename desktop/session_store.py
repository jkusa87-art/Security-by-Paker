"""Two small local files: scan history (counts only) and files marked as known."""
import json
import os
from pathlib import Path
import re

MAX_BYTES = 512 * 1024
MAX_HISTORY = 100
MAX_KNOWN = 5000
KINDS = ("s_quick", "ui_files", "ui_folder", "s_usb")


def _load(path):
    try:
        if path.stat().st_size <= MAX_BYTES:
            data = json.loads(path.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
    except (OSError, ValueError):
        pass
    return []


def _save(path, data):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
        os.replace(temporary, path)
        return True
    except OSError:
        return False


class History:
    FIELDS = ("time", "count", "detected", "review")

    def __init__(self, directory):
        self.path = Path(directory) / "scan-history.json"
        self.items = [e for e in _load(self.path) if self.valid(e)][:MAX_HISTORY]

    def valid(self, entry):
        return (isinstance(entry, dict) and entry.get("kind") in KINDS
                and all(type(entry.get(k)) is int and 0 <= entry[k] < 1 << 40 for k in self.FIELDS))

    def add(self, kind, time, count, detected, review):
        # No file names or folders are kept.
        self.items.insert(0, {"kind": kind if kind in KINDS else "ui_files", "time": int(time),
                              "count": count, "detected": detected, "review": review})
        del self.items[MAX_HISTORY:]
        _save(self.path, self.items)

    def clear(self):
        self.items = []
        _save(self.path, [])


class KnownFiles:
    """SHA-256 of files the user chose to keep. Never hides an engine detection."""
    def __init__(self, directory):
        self.path = Path(directory) / "known-files.json"
        self.items = [h for h in _load(self.path) if isinstance(h, str) and re.fullmatch(r"[0-9a-f]{64}", h)][-MAX_KNOWN:]

    def __contains__(self, digest):
        return digest in self.items

    def __len__(self):
        return len(self.items)

    def add(self, digest):
        if digest and digest not in self.items:
            self.items.append(digest)
            del self.items[:-MAX_KNOWN]
            _save(self.path, self.items)

    def clear(self):
        self.items = []
        _save(self.path, [])
