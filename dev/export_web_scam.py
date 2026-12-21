"""Generate web rules and localized labels from the Python core."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.scam import PATTERNS,STRONG,REVIEW,ACTIONS,BLANK,MAX_MESSAGE
from desktop.i18n import SCAM_EN,SCAM_PL,MODULE_EN,MODULE_PL,FAMILY_EN,FAMILY_PL
from shared.family import QUESTIONS,ANSWERS
from shared.brand import BRAND
root=Path(__file__).resolve().parents[1]
s=(root/"web/scam-template.js").read_text()
s=s.replace("/* GENERATED_BRAND */",json.dumps(BRAND,ensure_ascii=False,separators=(",",":")))
s=s.replace("/* GENERATED_PATTERNS */",json.dumps(PATTERNS,ensure_ascii=True,separators=(",",":")))
s=s.replace("/* GENERATED_LABELS */",json.dumps({"en":SCAM_EN,"pl":SCAM_PL},ensure_ascii=False,separators=(",",":")))
s=s.replace("/* GENERATED_BLANK */",json.dumps(BLANK))
s=s.replace("/* GENERATED_LIMIT */",str(MAX_MESSAGE))
s=s.replace("/* GENERATED_STRONG */",json.dumps(STRONG,separators=(",",":")))
s=s.replace("/* GENERATED_REVIEW */",json.dumps(REVIEW,separators=(",",":")))
s=s.replace("/* GENERATED_ACTIONS */",json.dumps(ACTIONS,separators=(",",":")))
s=s.replace("/* GENERATED_MODULES */",json.dumps({"en":MODULE_EN,"pl":MODULE_PL},ensure_ascii=False,separators=(",",":")))
s=s.replace("/* GENERATED_FAMILY_LABELS */",json.dumps({"en":FAMILY_EN,"pl":FAMILY_PL},ensure_ascii=False,separators=(",",":")))
s=s.replace("/* GENERATED_FAMILY_QUESTIONS */",json.dumps(QUESTIONS,separators=(",",":")))
s=s.replace("/* GENERATED_FAMILY_ANSWERS */",json.dumps(ANSWERS,separators=(",",":")))
(root/"web/scam.js").write_text(s,encoding="utf-8")
