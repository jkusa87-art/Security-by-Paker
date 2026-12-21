"""Cross-runtime rule results and resource localization must match."""
import base64,json,re,shutil,subprocess,tempfile,unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from shared.scam import inspect_message, STRONG, REVIEW, ACTIONS, MAX_MESSAGE
from desktop.i18n import MODULE_PL,MODULE_EN,SCAM_PL,SCAM_EN
from test_scam import CASES
ROOT=Path(__file__).resolve().parents[1]
JAVA=ROOT/"android/app/src/main/java/io/github/jkusa87art/security"
RES=ROOT/"android/app/src/main/res"
INVALID=["", " ", "\u00a0\u2003", "\ufeff", "😀"*4097, "a"*(MAX_MESSAGE+1)]
class MultiPlatform(unittest.TestCase):
    def test_translations(self):
        for locale,modules,labels in (("pl",MODULE_PL,SCAM_PL),("en",MODULE_EN,SCAM_EN)):
            resources={e.attrib["name"]:e.text for e in ET.parse(RES/("values-pl" if locale=="pl" else "values")/"strings.xml").getroot().findall("string")}
            for key,expected in {**modules,**labels}.items():
                self.assertEqual(resources[key],expected,(locale,key))
            for n,_,_ in STRONG+REVIEW:
                self.assertTrue(labels["scam_"+n])
            for n in ACTIONS:
                self.assertTrue(labels["scam_action_"+n])
        for key in MODULE_PL:
            self.assertNotEqual(MODULE_PL[key],MODULE_EN[key])
        manifest=(ROOT/"android/app/src/main/AndroidManifest.xml").read_text(encoding="utf-8")
        self.assertIn('android:label="@string/module_scam"',manifest)
        self.assertIn('android:label="@string/module_password"',manifest)
        self.assertEqual(manifest.count("<uses-permission"),1)
        self.assertIn('android:name="android.permission.INTERNET"',manifest)
        self.assertIn('android:usesCleartextTraffic="false"',manifest)
        html=(ROOT/"web/index.html").read_text(encoding="utf-8")
        for forbidden in (">Anti-Scam<",">Password Vault<",">AI Link<",">APK Inspect<"):
            self.assertNotIn(forbidden,html)
    @unittest.skipUnless(shutil.which("java"),"Java required")
    def test_java_python_parity(self):
        messages=[x[0] for x in CASES]+INVALID
        with tempfile.TemporaryDirectory() as d:
            compiler=["javac"] if shutil.which("javac") else ["java","com.sun.tools.javac.Main"]
            run=subprocess.run(compiler+["-encoding","UTF-8","-source","17","-target","17","-d",d,str(JAVA/"GeneratedScamRules.java"),str(JAVA/"ScamInspector.java"),str(ROOT/"tests/java/ScamParity.java")],capture_output=True,text=True,timeout=30)
            self.assertEqual(run.returncode,0,run.stderr)
            encoded="\n".join(base64.b64encode(m.encode()).decode() for m in messages)+"\n"
            run=subprocess.run(["java","-cp",d,"io.github.jkusa87art.security.ScamParity"],input=encoded,capture_output=True,text=True,timeout=15)
            self.assertEqual(run.returncode,0,run.stderr)
            expected=[]
            for m in messages:
                try:
                    r=inspect_message(m)
                    expected.append("|".join((r["status"],",".join(r["patterns"]),",".join(r["signals"]),",".join(r["actions"]))))
                except ValueError:expected.append("invalid")
            self.assertEqual(run.stdout.splitlines(),expected)
    @unittest.skipUnless(shutil.which("node"),"Node required")
    def test_js_invalid(self):
        code="const fs=require('node:fs');const m=require(process.argv[1]);const a=JSON.parse(fs.readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(a.map(x=>{try{m.inspect(x);return false}catch(e){return true}})));"
        run=subprocess.run(["node","-e",code,str(ROOT/"web/scam.js")],input=json.dumps(INVALID),capture_output=True,text=True,timeout=10)
        self.assertEqual(run.returncode,0,run.stderr)
        self.assertEqual(json.loads(run.stdout),[True]*len(INVALID))
