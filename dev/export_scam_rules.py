"""Export reviewed Python rule definitions and conditions as Java constants."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.scam import PATTERNS,STRONG,REVIEW,ACTIONS,BLANK,MAX_MESSAGE
base=Path(__file__).resolve().parents[1]/"android/app/src/main/java/io/github/jkusa87art/security"
target=base/"GeneratedScamRules.java"
def row(values):
    return "{"+", ".join(json.dumps(v,ensure_ascii=True) for v in values)+"}"
def array(name, entries):
    return "    static final String[][] "+name+"={\n"+",\n".join("        "+row(entry) for entry in entries)+"\n    };\n"
target.write_text("// Generated from shared/scam.py; GPL-3.0-only.\npackage io.github.jkusa87art.security;\nfinal class GeneratedScamRules {\n"+f"    static final String BLANK={json.dumps(BLANK)};\n    static final int LIMIT={MAX_MESSAGE};\n"+array("RULES",PATTERNS.items())+array("STRONG",((n,",".join(a),",".join(b)) for n,a,b in STRONG))+array("REVIEW",((n,",".join(a),",".join(b)) for n,a,b in REVIEW))+array("ACTIONS",((n,",".join(ids)) for n,ids in ACTIONS.items()))+"}\n",encoding="utf-8")
