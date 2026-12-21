"""Conservative Windows filename-component validation across Python versions."""
from __future__ import annotations

import ntpath

# Python 3.13 added ntpath.isreserved; pathlib.is_reserved was removed in 3.15.
# Keep the older runtime's reserved device-name coverage independently of pathlib.
_RESERVED_DEVICES = frozenset(
    {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}
    | {prefix + digit for prefix in ("COM", "LPT") for digit in "123456789¹²³"}
)


def windows_part_is_reserved(part: str) -> bool:
    """Reject unsafe individual Windows path components on every supported runtime.

    Callers separately validate the drive, UNC/device prefixes and reparse points.
    This is a conservative filter, not a substitute for OS file-identity checks.
    """
    if not isinstance(part, str) or not part or part in (".", ".."):
        return True
    if part.endswith((" ", ".")) or any(
        char in '<>:"/\\|?*' or ord(char) < 32 for char in part
    ):
        return True
    # Extensions and spaces before extensions do not make device names safe.
    if part.partition(".")[0].rstrip(" ").upper() in _RESERVED_DEVICES:
        return True
    native = getattr(ntpath, "isreserved", None)
    return bool(native(part)) if callable(native) else False
