"""Family safety is manual and local. All numbers/answers are test fixtures."""
import base64,itertools,json,shutil,subprocess,tempfile,unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch
from shared.family import QUESTIONS,ANSWERS,checklist,normalize_phone
from desktop.i18n import FAMILY_EN,FAMILY_PL,STRINGS
ROOT=Path(__file__).resolve().parents[1]
JAVA=ROOT/"android/app/src/main/java/io/github/jkusa87art/security"
RES=ROOT/"android/app/src/main/res"
COMBINATIONS=list(itertools.product(ANSWERS,repeat=len(QUESTIONS)))
GOOD_PHONES=[("+1 202-555-0142","+12025550142"),(" 123456789 ","123456789"),
             ("123-4567","1234567"),("+123456789012345","+123456789012345")]
BAD_PHONES=["","123","+" ,"123456","1234567890123456","++123456789","123456789+1",
            "123456789;5","123456789,5","123456789#","*123456789","tel:123456789",
            "123456789?body=x","123456789/2","123456789\n","123456789\t",
            "\u200f123456789","１２３４５６７８９","123\u00a0456789","123456789-","-"*40+"123456789",
            "123456789\x00","(123)456789"]
INVALID_ANSWERS=[[],["no"]*5,["no"]*7,["bad"]*6,["no"]*5+[""],["yes"]*5+["bad"],["no"]*5+[None]]
class FamilyTests(unittest.TestCase):
    def test_all_answer_combinations(self):
        for answers in COMBINATIONS:
            expected="pause" if "yes" in answers else "uncertain" if "unknown" in answers else "no_selected_signals"
            self.assertEqual(checklist(answers),{"status":expected,"assessment":"manual_checklist_not_fraud_verdict"})
        self.assertEqual(len(COMBINATIONS),729)
    def test_invalid_answers(self):
        for answers in INVALID_ANSWERS+[None,"no",{"payment":"yes"}]:
            with self.assertRaises(ValueError):checklist(answers)
    def test_phone_format(self):
        for value,expected in GOOD_PHONES:self.assertEqual(normalize_phone(value),expected)
        for value in BAD_PHONES+[None,123456789]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):normalize_phone(value)
    def test_local_no_original_data(self):
        with patch("socket.socket",side_effect=AssertionError),patch("socket.getaddrinfo",side_effect=AssertionError):
            result=checklist(["yes","no","no","unknown","no","no"])
            self.assertEqual(set(result),{"status","assessment"})
            self.assertNotIn("answers",result)
    def test_translations(self):
        self.assertEqual(set(FAMILY_EN),set(FAMILY_PL))
        for lang,labels in (("en",FAMILY_EN),("pl",FAMILY_PL)):
            resources={e.attrib["name"]:e.text for e in ET.parse(RES/("values-pl" if lang=="pl" else "values")/"strings.xml").getroot().findall("string")}
            for key,expected in labels.items():
                self.assertEqual(STRINGS[lang][key],expected)
                self.assertEqual(resources[key],expected.replace("{current}","%1$d").replace("{total}","%2$d"))
            for key in QUESTIONS:self.assertTrue(labels["family_question_"+key])
            for status in ("pause","uncertain","no_selected_signals"):self.assertTrue(labels["family_"+status])
            self.assertNotIn("{",labels["family_help_text"])
            self.assertNotIn("}",labels["family_help_text"])
        # Manifest and intent source are statically checked; this is not a device test.
        manifest=(ROOT/"android/app/src/main/AndroidManifest.xml").read_text(encoding="utf-8")
        self.assertEqual(manifest.count("<uses-permission"),1)
        self.assertIn('android:name="android.permission.INTERNET"',manifest)
        self.assertIn('android:usesCleartextTraffic="false"',manifest)
        self.assertIn('android:name=".SeniorActivity" android:exported="false"',manifest)
        source=(JAVA/"SeniorActivity.java").read_text(encoding="utf-8")
        for forbidden in ("SmsManager","Intent.ACTION_CALL,","READ_SMS","SEND_SMS","READ_CONTACTS","NotificationListener","AccessibilityService","getContacts","http://","https://"):
            self.assertNotIn(forbidden,source)
        self.assertIn("Intent.ACTION_SENDTO:Intent.ACTION_DIAL",source)
        self.assertIn('i.putExtra("sms_body",fixed)',source)
        self.assertIn('getString(R.string.family_help_text)',source)
        self.assertIn('setPositiveButton(asSms?',source)
        self.assertIn('phone.equals(trusted())',source)
    @unittest.skipUnless(shutil.which("node"),"Node required")
    def test_node_parity(self):
        values=[list(x) for x in COMBINATIONS]+INVALID_ANSWERS+[None,"no"]
        code="const fs=require('node:fs');const m=require(process.argv[1]);const a=JSON.parse(fs.readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(a.map(x=>{try{return m.familyCheck(x)}catch(e){return 'invalid'}})));"
        p=subprocess.run(["node","-e",code,str(ROOT/"web/scam.js")],input=json.dumps(values),capture_output=True,text=True,timeout=10)
        self.assertEqual(p.returncode,0,p.stderr)
        expected=[]
        for x in values:
            try:expected.append(checklist(x))
            except ValueError:expected.append("invalid")
        self.assertEqual(json.loads(p.stdout),expected)
    @unittest.skipUnless(shutil.which("java"),"Java required")
    def test_java_parity(self):
        invalid_strings=[x for x in INVALID_ANSWERS if all(isinstance(y,str) for y in x)]
        rows=["A:"+",".join(x) for x in COMBINATIONS+invalid_strings]
        expected=[checklist(a)["status"] for a in COMBINATIONS]+["invalid"]*len(invalid_strings)
        for phone,canonical in GOOD_PHONES+[(x,"invalid") for x in BAD_PHONES]:
            rows.append("P:"+base64.b64encode(phone.encode()).decode())
            expected.append(canonical)
        with tempfile.TemporaryDirectory() as d:
            compiler=["javac"] if shutil.which("javac") else ["java","com.sun.tools.javac.Main"]
            p=subprocess.run(compiler+["-encoding","UTF-8","-source","17","-target","17","-d",d,str(JAVA/"GeneratedFamily.java"),str(JAVA/"FamilySafety.java"),str(ROOT/"tests/java/FamilyParity.java")],capture_output=True,text=True,timeout=30)
            self.assertEqual(p.returncode,0,p.stderr)
            p=subprocess.run(["java","-cp",d,"io.github.jkusa87art.security.FamilyParity"],input="\n".join(rows)+"\n",capture_output=True,text=True,timeout=15)
            self.assertEqual(p.returncode,0,p.stderr)
            self.assertEqual(p.stdout.splitlines(),expected)
