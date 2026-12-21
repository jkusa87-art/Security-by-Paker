import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from shared.brand import BRAND,NAMES
from desktop.i18n import STRINGS
for code,labels in BRAND.items():
    directory=ROOT/"android/app/src/main/res"/("values" if code=="en" else "values-"+code)
    out=directory/"paker_brand.xml"
    r=ET.Element("resources")
    values={**labels,**{k:STRINGS[code][k] for k in ("system","light","dark","settings","about")}}
    # Some old locale files already declare common settings strings.
    existing=set()
    for path in directory.glob("*.xml"):
        if path!=out:
            existing.update(e.get("name") for e in ET.parse(path).getroot().findall("string"))
    for key,value in values.items():
        if key in existing:continue
        node=ET.SubElement(r,"string",{"name":key})
        node.text=value.replace("\\","\\\\").replace("'","\\'").replace('"','\\"')
    ET.indent(r,space="  ")
    ET.ElementTree(r).write(out,encoding="utf-8",xml_declaration=True)
p=ROOT/"wpis-do-apps.json"
c=json.loads(p.read_text(encoding="utf-8"))
c.update(name=NAMES["pl"],nameEn=NAMES["en"],names=NAMES,section="bezpieczenstwo",status="development-only")
p.write_text(json.dumps(c,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
