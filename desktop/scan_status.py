"""Explicit, localized scan coverage messages; never a safety verdict."""
from shared.scanner import MAX_FILES


def scan_status_text(tr, phase, count, summary=None, *, file_limit=False):
    status = f"{tr(phase)}   ·   {tr('count')}: {count}"
    if summary is None:
        return status
    counts = summary["state_counts"]
    status += "\n" + tr("scan_summary").format(
        hashed=summary["hashed_files"], detected=counts["detected"],
        review=counts["review"], limited=summary["limited_results"],
        unknown=counts["unknown"])
    if file_limit:
        status += "\n" + tr("scan_file_limit_notice").format(limit=MAX_FILES)
    if counts["unknown"]:
        status += "\n" + tr("scan_unknown_notice")
    return status
