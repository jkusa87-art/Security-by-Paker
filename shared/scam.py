"""Local Anti-Scam alpha: transparent contextual rules, not trained ML.
No history, networking, message collection or raw-text results. GPL-3.0-only.
"""
from __future__ import annotations
import re
import unicodedata
from .scam_catalog import SCENARIOS

MAX_MESSAGE = 8192
# Explicit cross-runtime whitespace and UTF-16 limit (Android/browser units).
BLANK = r"^[\u0009-\u000d\u001c-\u0020\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]*$"
# Polish-first and some English phrases. This is a conservative starter, not a
# comprehensive language model. Multiple signals are needed for strong alert.
PATTERNS = {
    "blik": r"\bblik\w*\b",
    "request": r"\b(?:doplac|uzupelnij|wpisz|wprowadz|wplac|kliknij|zweryfikuj|enter|submit|deposit|click|update|podaj|podasz|podac|podajcie|podeslij|podeslesz|podeslac|wyslij|wyslesz|wyslac|przeslij|przeslesz|przeslac|przelej|przelejesz|przelac|zrob|zrobisz|zrobic|zaplac|zaplacisz|zaplacic|pozycz|pozyczysz|pozyczyc|daj|dasz|dac|potwierdz|potwierdzisz|potwierdzic|zatwierdz|zaakceptuj|ureguluj|oplac|odbierz|zeskanuj|scan|confirm|accept|claim|verify|send|give|pay|transfer|approve)\b",
    "credential": r"\b(?:kod sms|kod z sms|kod autoryzacyjny|kod weryfikacyjny|kod z aplikacji|haslo|pin|otp|verification code|password|dane karty|numer karty|cvv|card details|card number)\b",
    "payment": r"\b(?:przelew\w*|pieniadz\w*|pieni[ea]dz\w*|pieniedzy|gotowk\w*|platnos\w*|doplac\w*|doplat\w*|oplat\w*|wplat\w*|zl|pln|money|payment|cash|transfer|wire)\b",
    "urgency": r"\b(?:pilnie|szybko|natychmiast|teraz|zaraz|od razu|nie ma czasu|za chwile|dzisiaj|urgent\w*|right now|immediately|asap)\b",
    "repayment": r"\b(?:oddam\w*|zwroce|zwroci\w*|oddac|pay you back|repay)\b",
    "authority": r"\b(?:bank\w*|policj\w*|prokurator\w*|pracownik banku|konsultant\w*|bank officer|police)\b",
    "account": r"\b(?:zablokow\w*|blokad\w*|zagrozon\w*|wlaman\w*|wlamal\w*|podejrzan\w* transakcj\w*|bezpieczn\w* kont\w*|konto techniczne|blocked|compromised|safe account)\b",
    "relative": r"\b(?:wnucz\w*|wnuk\w*|babci\w*|dziad\w*|syn\w*|cork\w*|mama|mamo|mamy|mamie|mame|tata|tato|taty|tacie|tate|grandson|granddaughter|grandma|grandpa|mom|dad)\b",
    "crisis": r"\b(?:wypad\w*|potrac\w*|szpital\w*|kaucj\w*|areszt\w*|accident|hospital|bail)\b",
    "remote": r"\b(?:any\s*desk|team\s*viewer|rust\s*desk|quick\s*assist|ultra\s*viewer|supremo|screen\s*connect|splashtop|zdaln\w* pulpit\w*|zdaln\w* dostep\w*|udostepnian\w* ekran\w*|remote access|remote desktop|screen sharing)\b",
    "install": r"\b(?:zainstal\w*|instaluj\w*|pobierz\w*|uruchom\w*|udostepnij\w* ekran\w*|zaakceptuj\w* polaczen\w*|przyjmij\w* polaczen\w*|podaj\w* (?:id|identyfikator\w*)|zezwol\w* na dostep\w*|install\w*|download\w*|run|share your screen|accept the connection|accept connection|allow remote access|send your id)\b",
    "secrecy": r"\b(?:nikomu nie m[oó]w|nie mow nikomu|nie dzwon\w*|nie rozlaczaj\w*|zachowaj tajemnic\w*|tylko miedzy nami|dont tell|do not tell|dont hang up|do not hang up)\b",
    "delivery": r"\b(?:paczk\w*|przesylk\w*|dorecz\w*|kurier\w*|parcel|delivery|package)\b",
    "delivery_problem": r"\b(?:doplat\w*|doplac\w*|oplat\w*|brakujac\w*|niepel\w*|bledn\w* adres\w*|uzupelnij dane|uzupelnij adres|ponown\w* dorecz\w*|delivery fee|missing address|update address)\b",
    "link": r"\b(?:https?|www|link\w*|odnosnik\w*|odsylacz\w*)\b",
    "investment": r"\b(?:inwestycj\w*|inwestuj\w*|kryptowalut\w*|bitcoin\w*|platform\w* inwestycyjn\w*|investment\w*|crypto)\b",
    "guarantee": r"\b(?:gwarantowan\w* zysk\w*|pewn\w* zysk\w*|bez ryzyka|gwarancja zysku|guaranteed profit\w*|risk free|guaranteed return\w*)\b",
    "new_number": r"\b(?:nowy numer|nowego numeru|nowym numerze|zmienil\w* numer|stary numer|new number)\b",
}
# A clause is (required signals, at least one optional signal).
# Empty optional signals means all required signals alone are sufficient.
STRONG = (
    ("blik_pressure", ("blik","request"), ("urgency","repayment","account","secrecy")),
    ("credential_pressure", ("credential","request"), ("urgency","authority","account","secrecy")),
    ("remote_access_pressure", ("remote","install"), ("authority","account","urgency","payment","secrecy")),
    ("remote_access_pressure", ("remote","credential","request"), ()),
    ("family_emergency", ("relative","crisis"), ("payment","request","secrecy")),
    ("bank_impersonation", ("authority","account"), ("payment","request","remote","secrecy")),
    ("new_number_payment", ("new_number","request"), ("payment","blik","urgency","repayment")),
    ("coercive_payment", ("payment","request","secrecy"), ()),
    ("coercive_payment", ("payment","request","urgency","repayment"), ()),
    ("delivery_payment_link", ("delivery","delivery_problem","link"), ("request","payment","credential")),
    ("investment_pressure", ("investment","guarantee","request"), ("payment","urgency","remote","link")),
    ("account_link", ("authority","account","link"), ("request","urgency","credential")),
)
REVIEW = (
    ("blik_request", ("blik","request"), ()),
    ("credential_request", ("credential","request"), ()),
    ("remote_access_request", ("remote","install"), ()),
    ("account_warning", ("authority","account"), ()),
    ("family_emergency_context", ("relative","crisis"), ()),
    ("new_number_context", ("new_number","payment"), ()),
    ("delivery_link", ("delivery","delivery_problem"), ()),
    ("investment_promise", ("investment","guarantee"), ()),
)
# Advice IDs are stable and never contain copied message content.
ACTIONS = {
    "delivery": ("delivery_payment_link","delivery_link"),
    "investment": ("investment_pressure","investment_promise"),
    "account": ("account_link","bank_impersonation","account_warning","credential_pressure"),
    "family": ("family_emergency","family_emergency_context","new_number_payment","new_number_context","blik_pressure","blik_request"),
    "remote": ("remote_access_pressure","remote_access_request"),
}
# Shared scenario definitions are exported to Android and web.
for _scenario in SCENARIOS:
    PATTERNS[_scenario.code+"_context"]=_scenario.context
    PATTERNS[_scenario.code+"_concern"]=_scenario.concern
    _pair=(_scenario.code+"_context",_scenario.code+"_concern")
    STRONG+=((_scenario.code,_pair,("request","link","urgency","install")),)
    REVIEW+=((_scenario.code,_pair,()),)
    ACTIONS[_scenario.code]=(_scenario.code,)
# The general rules must also produce a relevant action for standalone requests.
ACTIONS["credential"]=("credential_request",)
ACTIONS["coercion"]=("coercive_payment",)
RULES = {k:re.compile(v, re.ASCII) for k,v in PATTERNS.items()}

def normalized(text):
    if not isinstance(text,str) or len(text)>MAX_MESSAGE or len(text.encode("utf-16-le","surrogatepass"))//2>MAX_MESSAGE or re.fullmatch(BLANK,text):
        raise ValueError("empty or oversized message")
    t=unicodedata.normalize("NFKD",text.lower().replace("ł","l"))
    t="".join(c for c in t if unicodedata.category(c) not in ("Mn","Cf"))
    return re.sub(r"[^a-z0-9]+"," ",t).strip()

def match_rules(flags, clauses):
    return list(dict.fromkeys(name for name,required,optional in clauses
                              if set(required)<=flags and (not optional or flags.intersection(optional))))

def action_keys(patterns):
    return [key for key,ids in ACTIONS.items() if any(p in ids for p in patterns)]

def select_patterns(flags):
    strong=match_rules(flags,STRONG)
    review=match_rules(flags,REVIEW)
    if not strong:
        return review,False
    # Keep a weaker *different* warning when it adds an independent action.
    # Do not duplicate generic/strong variants which give the same advice.
    patterns=list(strong)
    covered=set(action_keys(patterns))
    for p in review:
        if p not in patterns:
            extra=set(action_keys([p]))-covered
            if extra:
                patterns.append(p)
                covered.update(extra)
    return patterns,True

def inspect_message(text: str):
    clean=normalized(text)
    flags={name for name,pattern in RULES.items() if pattern.search(clean)}
    patterns,high=select_patterns(flags)
    status="strong_signals" if high else "review" if patterns else "no_pattern"
    actions=action_keys(patterns)
    return {"module":"paker-anti-scam-rules-v2","status":status,"patterns":patterns,
            "signals":sorted(flags),"actions":actions,"analysis":"contextual_rules_not_ml",
            "verdict":"not_a_safety_verdict","network_used":False}
