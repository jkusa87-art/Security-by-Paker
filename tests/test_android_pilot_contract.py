"""No development APK may occupy the stable ID on a real tester's device."""
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
APP=ROOT/"android"/"app"
NS="{http://schemas.android.com/apk/res/android}"

class PilotContract(unittest.TestCase):
    def test_isolated_variant(self):
        gradle=(APP/"build.gradle").read_text()
        self.assertIn("applicationId 'io.github.jkusa87art.security'",gradle)
        self.assertIn("applicationIdSuffix '.pilot'",gradle)
        self.assertIn("versionNameSuffix '-pilot.5'",gradle)
        self.assertIn("versionCode 25",gradle)
        self.assertIn("testInstrumentationRunner 'io.github.jkusa87art.security.RegressionInstrumentation'",gradle)
        self.assertIn("signingConfig null",gradle)
        self.assertNotIn("signingConfig signingConfigs.debug",gradle)
        manifest=ET.parse(APP/"src/pilot/AndroidManifest.xml").getroot()
        self.assertEqual(list(manifest.find("application")),[])
        self.assertEqual(manifest.find("application").get(NS+"label"),"@string/pilot_app_name")
        self.assertEqual(manifest.findall("uses-permission"),[])
        for locale in ("values","values-pl"):
            label=ET.parse(APP/f"src/pilot/res/{locale}/strings.xml").getroot().find("string")
            self.assertTrue(label.text.endswith("(TEST)"))

    def test_stable_manifest_unchanged(self):
        manifest=ET.parse(APP/"src/main/AndroidManifest.xml").getroot()
        self.assertEqual([x.get(NS+"name") for x in manifest.findall("uses-permission")],["android.permission.INTERNET"])
        self.assertEqual(manifest.find("application").get(NS+"label"),"@string/app_name")
        self.assertEqual(manifest.find("application").get(NS+"allowBackup"),"false")
