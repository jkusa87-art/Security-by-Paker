"""Plain-language grouping of scan results. Presentation only."""
import re
from shared.clickfix import inspect_command
from shared.url_ai import parse_url

DISGUISE = {"double_extension", "document_then_active", "executable_disguised", "shortcut_disguised", "script_disguised"}


def group(result, known=()):
    """attention, ok or unchecked."""
    if result.state in ("detected", "test"):
        return "attention"
    if result.state == "review":
        return "ok" if result.sha256 and result.sha256 in known else "attention"
    if result.state in ("no_detections", "unknown"):
        return "ok"
    if result.state == "incomplete" and result.sha256:
        # The file itself was read; only the ClamAV database was old or partial.
        # The page says so separately, above and beside these files.
        rest = [e for e in result.evidence if e.state in ("incomplete", "skipped", "cancelled")]
        if rest and all(e.code.startswith("clam_db_") for e in rest):
            return "ok"
    return "unchecked"


def checked_count(results):
    """Files that were really checked: the total of the groups shown below it.

    The same rule applies during and after a scan, so the number never drops.
    """
    return sum(group(r) != "unchecked" for r in results)


def engine_used(results):
    return any(e.state == "no_detections" for r in results for e in r.evidence)


def unverified_reason(results, interrupted=False):
    """Text key for files that no virus engine has cleared."""
    if interrupted:
        return "r_cut_text"
    codes = {e.code for r in results for e in r.evidence if e.code.startswith("clam_db_")}
    return "s_old" if codes - {"clam_db_missing"} else "r_ok_weak"


def explanation(tr, result):
    """One sentence for a result that needs a decision."""
    if result.state == "test":
        return tr("r_test_text")
    if result.state == "detected":
        found = next(e for e in result.evidence if e.state == "detected")
        return tr("r_virus_text").format(engine=found.engine, name=found.detail or "?")
    engines = {e.engine: e.code for e in result.evidence if e.state == "review"}
    if "Paker File" in engines:
        codes = {e.code for e in result.evidence if e.engine == "Paker File"}
        return tr("w_disguise" if codes & DISGUISE else "w_name")
    if "YARA" in engines:
        return tr("w_script")
    if "ClamAV" in engines:
        return tr("w_engine")
    return tr("w_list")


def overview(*, closing=False, running=False, setup=False, engine=False, fresh=False, defender=False,
             pending=0, danger=False, last=False):
    """(tone, mark, title key, action). Green never means the whole system is safe."""
    if closing:
        return "review", "alert", "ui_closing", None
    if running:
        return "review", "scan", "scanning", "show"
    if pending:
        return "danger" if danger else "review", "alert", "s_action", "show"
    if setup:
        return "review", "down", "s_setup", None
    if not defender and not engine:
        return "review", "down", "s_nodb", "database"
    if not defender and not fresh:
        return "review", "alert", "s_old", "update"
    return ("success", "check", "s_clean", "quick") if last else ("success", "scan", "s_ready", "quick")


def as_url(text):
    """Address to check when the whole input is one link, else None."""
    value = text.strip()
    if not value or re.search(r"\s", value) or len(value) > 4096:
        return None
    if not re.match(r"(?i)https?://", value):
        if not re.fullmatch(r"(?i)[a-z0-9\u00a1-\uffff-]+(?:\.[a-z0-9\u00a1-\uffff-]+)+(?:[/:?#]\S*)?", value):
            return None
        value = "https://" + value
    try:
        parse_url(value)
    except ValueError:
        return None
    return value


def check_text(tr, text, inspect_url, inspect_message):
    """(tone, title, reasons, advice) for pasted text. Raises ValueError if unusable."""
    command = inspect_command(text)
    if command == "trap":
        return "danger", tr("c_trap"), [tr("c_trap_why")], [tr("c_trap_do")]
    url = as_url(text)
    if url:
        result = inspect_url(url)
        listed = result["cert_list"] == "match"
        notes = [tr("url_" + k) for k in result["observations"]]
        if listed:
            return "danger", tr("c_bad"), [tr("cert_result_match")], [tr("url_caveat")]
        if result["status"] != "low_signal":
            return "review", tr("c_warn"), [tr("url_" + result["status"])] + notes, [tr("url_caveat")]
        return "neutral", tr("c_ok"), [tr("cert_result_" + result["cert_list"])], [tr("url_caveat")]
    result = inspect_message(text)
    reasons = [tr("scam_" + k) for k in result["patterns"]]
    advice = [tr("scam_action_" + k) for k in result["actions"]]
    if result.get("cert_matches"):
        reasons.insert(0, tr("cert_result_match"))
    if command == "review":
        reasons.append(tr("c_cmd_why"))
        advice.append(tr("c_cmd_do"))
    if result["status"] == "strong_signals":
        return "danger", tr("c_bad"), reasons, advice or [tr("scam_guidance")]
    if reasons:
        return "review", tr("c_warn"), reasons, advice or [tr("c_ok_sub")]
    return "neutral", tr("c_ok"), [], [tr("c_ok_sub")]
