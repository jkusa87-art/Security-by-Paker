"""Android source-level policy and localization checks, not emulator tests."""
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
APP=ROOT/"android/app/src/main"
JAVA=APP/"java/io/github/jkusa87art/security"
NS="{http://schemas.android.com/apk/res/android}"
class AndroidWarningListContract(unittest.TestCase):
    def test_only_internet_permission_and_cleartext_off(self):
        manifest=ET.parse(APP/"AndroidManifest.xml").getroot()
        self.assertEqual([x.get(NS+"name") for x in manifest.findall("uses-permission")],["android.permission.INTERNET"])
        application=manifest.find("application")
        self.assertEqual(application.get(NS+"usesCleartextTraffic"),"false")
        self.assertEqual(application.get(NS+"networkSecurityConfig"),"@xml/network_security_config")
        self.assertFalse(application.findall("service"))
        config=ET.parse(APP/"res/xml/network_security_config.xml").getroot()
        self.assertEqual(config.find("base-config").get("cleartextTrafficPermitted"),"false")
        self.assertEqual(config.find("base-config/trust-anchors/certificates").get("src"),"system")
    def test_visible_opt_in_and_fixed_source(self):
        view=(JAVA/"CertSessionView.java").read_text(encoding="utf-8")
        self.assertIn("enabled=false",view)
        self.assertIn("setPositiveButton(R.string.cert_enable",view)
        self.assertIn("current!=generation",view)
        self.assertIn("snapshot=null",view)
        self.assertIn("task.cancel()",view)
        self.assertIn('preferences.getBoolean(ENABLED,false)',view)
        self.assertIn('preferences.edit().putBoolean(ENABLED,value)',view)
        self.assertIn('enabled=value&&saved',view)
        self.assertIn('views.isEmpty())invalidate(false)',view)
        self.assertIn('if(!enabled||views.isEmpty())return;',view)
        self.assertIn('session.markOffered();askConsent()',view)
        self.assertNotIn('getFilesDir()',view)
        for screen in ("MainActivity.java","ScamActivity.java"):
            source=(JAVA/screen).read_text(encoding="utf-8")
            self.assertIn("onStop(){cert.hide();",source)
            self.assertIn("cert.close();",source)
        transport=(JAVA/"CertHttpsDownload.java").read_text(encoding="utf-8")
        self.assertIn('SOURCE="https://hole.cert.pl/domains/v2/domains.txt"',transport)
        self.assertIn("setInstanceFollowRedirects(false)",transport)
        self.assertNotIn("setHostnameVerifier",transport)
        self.assertNotIn("setSSLSocketFactory",transport)
        self.assertNotIn("setDoOutput",transport)
    def test_warning_labels_polish_english(self):
        def read(locale):
            path=APP/"res"/locale/"cert_strings.xml"
            return {e.get("name"):e.text for e in ET.parse(path).getroot()}
        en,pl=read("values"),read("values-pl")
        self.assertEqual(pl.keys(),en.keys())
        for key in en:
            self.assertNotEqual(pl[key],en[key],key)
        for key in ("off","active","stale","unavailable","match","no_match","not_applicable","counts","truncated"):
            self.assertIn("cert_"+key,en)

    def test_scam_input_lifecycle_and_labels(self):
        source=(JAVA/"ScamActivity.java").read_text(encoding="utf-8")
        self.assertIn("new TextWatcher()",source)
        self.assertIn("analyze.setEnabled(n>0&&n<=ScamInspector.LIMIT)",source)
        self.assertIn("finally {clearInput();}",source)
        self.assertIn("clear.setOnClickListener(v->clearReview())",source)
        self.assertIn("if(!clearing)result.setText",source)
        self.assertIn("onStop(){cert.hide();if(message!=null&&result!=null)clearReview();",source)
        self.assertNotIn("LengthFilter",source)
        for locale in ("values","values-pl"):
            node=ET.parse(APP/"res"/locale/"strings.xml").getroot()
            keys={e.get("name") for e in node}
            self.assertTrue({"scam_clear","scam_input_count","scam_oversized"}<=keys)
