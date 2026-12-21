"""Manual self-check and contact validation for family protection. GPL-3.0-only.

There is no audio, message, call-log, contact, network or background access.
A checklist is a user-reported precaution, not an automated fraud verdict.
"""
import re

QUESTIONS=("payment","credentials","remote","identity","pressure","link")
ANSWERS=("yes","no","unknown")
# Allow only ASCII digits, one initial plus and ordinary spaces/hyphens.
# No URI delimiters, post-dial characters, service codes, or hidden controls.
PHONE_INPUT=r"^\+?[0-9][0-9 -]*[0-9]$"
PHONE_CANONICAL=r"^\+?[0-9]{7,15}$"

def checklist(answers):
    if type(answers) not in (tuple,list) or len(answers)!=len(QUESTIONS) or any(type(a) is not str or a not in ANSWERS for a in answers):
        raise ValueError("invalid_answers")
    status="pause" if "yes" in answers else "uncertain" if "unknown" in answers else "no_selected_signals"
    return {"status":status,"assessment":"manual_checklist_not_fraud_verdict"}

def normalize_phone(value):
    """Syntactic validation only; ownership and number type are not verified."""
    if type(value) is not str or len(value)>40:
        raise ValueError("invalid_phone")
    value=value.strip(" ")
    if not re.fullmatch(PHONE_INPUT,value,flags=re.ASCII):
        raise ValueError("invalid_phone")
    canonical=value.replace(" ","").replace("-","")
    if not re.fullmatch(PHONE_CANONICAL,canonical,flags=re.ASCII):
        raise ValueError("invalid_phone")
    return canonical
