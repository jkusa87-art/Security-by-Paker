"""Recognise "paste this command to prove you are human" traps (ClickFix).

Local text rules only. The command is never run, stored or sent. GPL-3.0-only.
"""
from __future__ import annotations

import re

LIMIT = 20_000
# Programs a web page has no reason to ask a person to start by hand.
_LAUNCH = re.compile(
    r"(?i)(?:^|[\s\"'&|;(\\/])(?:powershell|pwsh|mshta|cmd|wscript|cscript|rundll32|regsvr32|certutil|bitsadmin|"
    r"msiexec|curl|wget|bash|sh|osascript|finger|nslookup|conhost|forfiles|wt)(?:\.exe)?(?=[\s\"'/|]|$)")
_DOWNLOAD = re.compile(
    r"(?i)https?://|\biwr\b|\birm\b|invoke-(?:webrequest|restmethod)|downloadstring|downloadfile|start-bitstransfer|"
    r"-urlcache|\\\\[a-z0-9.-]+@?[a-z0-9]*\\")
_RUN = re.compile(r"(?i)\biex\b|invoke-expression|frombase64string|\|\s*(?:ba|z)?sh\b|\bstart-process\b|scriptblock")
_HIDDEN = re.compile(r"(?i)(?:^|\s)[-/](?:e|ec|en|enc\w*)\s+[a-z0-9+/=]{16,}|(?:^|\s)[-/]w\w*\s+(?:h\w*|1)\b|"
                     r"-exec\w*\s+bypass|base64\s+(?:-d|--decode)")
_LURE = re.compile(r"(?i)captcha|not a robot|nie jestem robotem|verif(?:y|ication)|weryfikac|cloudflare|human|human id|ray id")
_KEYS = re.compile(r"(?i)(?:\bwin(?:dows)?\b(?:\s+key)?|⊞)\s*(?:\+|i|and|oraz)?\s*[rx]\b.{0,200}?ctrl\s*\+\s*v", re.S)


def inspect_command(text):
    """'trap', 'review' or None. None is not a statement of safety."""
    if not isinstance(text, str) or not text.strip() or len(text) > LIMIT:
        return None
    if _KEYS.search(text):
        return "trap"
    launch = bool(_LAUNCH.search(text))
    download, run, hidden = (bool(p.search(text)) for p in (_DOWNLOAD, _RUN, _HIDDEN))
    if run and download or launch and hidden:
        return "trap"
    if launch and download:
        # "mshta https://…" and commands dressed up as a CAPTCHA are traps;
        # an ordinary "curl https://…" from documentation is only a reminder.
        if re.search(r"(?i)\bmshta\b|\bfinger\b|\bcertutil\b|\bbitsadmin\b", text) or _LURE.search(text):
            return "trap"
        return "review"
    if launch and _LURE.search(text):
        return "trap"
    return None
