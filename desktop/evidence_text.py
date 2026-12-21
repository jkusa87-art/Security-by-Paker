"""Localized security evidence; technical identifiers remain visible."""
from .safe_text import safe_text

def evidence_text(tr,evidence):
    base=f"{evidence.engine}: {tr(evidence.state)}"
    translated=tr("evidence_"+evidence.code)
    if translated=="evidence_"+evidence.code:
        translated=evidence.code
    detail=safe_text(evidence.detail)
    return f"{base} · {translated}" + (f" · {detail}" if detail else "")
