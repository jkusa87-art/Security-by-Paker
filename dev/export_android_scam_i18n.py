"""Sync PL/EN module and Anti-Scam labels from desktop/i18n.py."""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from desktop.i18n import MODULE_PL,MODULE_EN,SCAM_PL,SCAM_EN,STRINGS
for locale,modules,scam in (("pl",MODULE_PL,SCAM_PL),("en",MODULE_EN,SCAM_EN)):
    path=root/"android/app/src/main/res"/("values-pl" if locale=="pl" else "values")/"strings.xml"
    tree=ET.parse(path)
    existing={e.get("name"):e for e in tree.getroot().findall("string")}
    values={**modules,**scam,"ai_lab":STRINGS[locale]["ai_lab"],"ai_score":STRINGS[locale]["ai_score"]}
    for key,value in values.items():
        node=existing.get(key)
        if node is None:
            node=ET.SubElement(tree.getroot(),"string",{"name":key})
        # XML plus Android string escape rules.
        node.text=value.replace("\\","\\\\").replace("'","\\'").replace('"','\\"')
    ET.indent(tree,space="  ")
    tree.write(path,encoding="utf-8",xml_declaration=True)
