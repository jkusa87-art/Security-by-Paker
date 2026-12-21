"""Export checklist identifiers and fixed PL/EN resource labels."""
import sys,json
import xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from shared.family import QUESTIONS,ANSWERS,PHONE_INPUT,PHONE_CANONICAL
from desktop.i18n import FAMILY_EN,FAMILY_PL
java=root/"android/app/src/main/java/io/github/jkusa87art/security/GeneratedFamily.java"
def vals(items):return "{"+",".join(json.dumps(x) for x in items)+"}"
java.write_text("// Generated from shared/family.py. GPL-3.0-only.\npackage io.github.jkusa87art.security;\nfinal class GeneratedFamily {\n"
    +"    static final String[] QUESTIONS="+vals(QUESTIONS)+";\n"
    +"    static final String[] ANSWERS="+vals(ANSWERS)+";\n"
    +"    static final String PHONE_INPUT="+json.dumps(PHONE_INPUT)+";\n"
    +"    static final String PHONE_CANONICAL="+json.dumps(PHONE_CANONICAL)+";\n}\n",encoding="utf-8")
for lang,labels in (("pl",FAMILY_PL),("en",FAMILY_EN)):
    path=root/"android/app/src/main/res"/("values-pl" if lang=="pl" else "values")/"strings.xml"
    tree=ET.parse(path);nodes={e.get("name"):e for e in tree.getroot().findall("string")}
    for key,value in labels.items():
        node=nodes.get(key)
        if node is None:node=ET.SubElement(tree.getroot(),"string",{"name":key})
        # The Android formatter uses explicit positional placeholders.
        value=value.replace("{current}","%1$d").replace("{total}","%2$d")
        node.text=value.replace("\\","\\\\").replace("'","\\'").replace('"','\\"')
    ET.indent(tree,space="  ")
    tree.write(path,encoding="utf-8",xml_declaration=True)
