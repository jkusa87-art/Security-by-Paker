import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlsplit, parse_qs

from shared.brand import BRAND,NAMES,APP_ID,resolve_language,feedback_url
from desktop.i18n import STRINGS
from dev import build_windows

ROOT=Path(__file__).resolve().parents[1]
class PakerStandardTests(unittest.TestCase):
    def test_names_and_navigation_match_all_platforms(self):
        self.assertEqual(len(NAMES),14)
        catalog=json.loads((ROOT/'wpis-do-apps.json').read_text(encoding='utf-8'))
        self.assertEqual(catalog['id'],APP_ID)
        self.assertEqual(catalog['names'],NAMES)
        self.assertEqual(catalog['status'],'development-only')
        self.assertFalse(catalog['downloads'] or catalog['platforms'])
        for lang,labels in BRAND.items():
            with self.subTest(lang=lang):
                directory=ROOT/'android/app/src/main/res'/('values' if lang=='en' else 'values-'+lang)
                strings={e.attrib['name']:e.text for p in directory.glob('*.xml') for e in ET.parse(p).getroot().findall('string')}
                self.assertEqual(strings['app_name'],NAMES[lang])
                for key,val in labels.items():
                    self.assertEqual(STRINGS[lang][key],val)
    def test_language_fallback(self):
        self.assertEqual(resolve_language('system','pl-PL'),'pl')
        self.assertEqual(resolve_language('auto','ja-JP'),'en')
        self.assertEqual(resolve_language('de','pl_PL'),'de')
    def test_feedback_no_user_payload(self):
        uri=urlsplit(feedback_url('0.20.0-beta.1','Windows','pl'))
        self.assertEqual(uri.netloc,'pakersoft.com')
        self.assertFalse(uri.query)
        self.assertEqual(parse_qs(uri.fragment),{'app':['security'],'version':['0.20.0-beta.1'],'platform':['Windows'],'lang':['pl']})
        with self.assertRaises(ValueError): feedback_url('x&private=secret','Web','en')
        with self.assertRaises(ValueError): feedback_url('1.0','secret','en')
    def test_minimal_android_permissions_and_no_backup(self):
        manifest=ET.parse(ROOT/'android/app/src/main/AndroidManifest.xml').getroot()
        a='{http://schemas.android.com/apk/res/android}'
        self.assertEqual([x.get(a+'name') for x in manifest.findall('uses-permission')],['android.permission.INTERNET'])
        self.assertEqual(manifest.find('application').get(a+'allowBackup'),'false')
        self.assertEqual(manifest.find('application').get(a+'usesCleartextTraffic'),'false')
    def test_android_system_night_and_insets_contract(self):
        base=ROOT/'android/app/src/main/java/io/github/jkusa87art/security'
        activity=(base/'PakerActivity.java').read_text(encoding='utf-8')
        self.assertIn('Configuration.UI_MODE_NIGHT_YES',activity)
        self.assertIn('WindowInsets.Type.displayCutout()',activity)
        # styles for this API 27 attribute must not be loaded on the API 26 minimum.
        res=ROOT/'android/app/src/main/res'
        self.assertNotIn('windowLightNavigationBar',(res/'values/styles.xml').read_text(encoding='utf-8'))
        self.assertIn('windowLightNavigationBar',(res/'values-v27/styles.xml').read_text(encoding='utf-8'))
        for name in ('MainActivity','ScamActivity','SeniorActivity','PasswordActivity'):
            self.assertIn('applyContentInsets(root)' if name=='MainActivity' else 'applyContentInsets(scroll)',(base/(name+'.java')).read_text(encoding='utf-8'))
    def test_no_unreleased_web_download(self):
        html=(ROOT/'web/index.html').read_text(encoding='utf-8')
        self.assertNotIn('ARCHIVE_SHA256',html)
        self.assertNotIn('0.20.0-beta.1-source.zip',html)
        self.assertIn('ai-security-development/ai-security/development',html)
    def test_owner_icon_and_five_frame_catalog_animation(self):
        import struct
        def png_info(path):
            data=path.read_bytes()
            self.assertEqual(data[:8],b"\x89PNG\r\n\x1a\n")
            self.assertEqual(data[25],6) # RGBA, not flattened to black
            return struct.unpack(">II",data[16:24])
        self.assertEqual(png_info(ROOT/'web/security.png'),(256,256))
        self.assertEqual(png_info(ROOT/'shared/assets/security-48.png'),(48,48))
        for density,size in (('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)):
            self.assertEqual(png_info(ROOT/('android/app/src/main/res/mipmap-'+density)/'ic_launcher.png'),(size,size))
        data=(ROOT/'web/security-anim.webp').read_bytes()
        self.assertEqual(data[:4],b'RIFF')
        self.assertEqual(data[8:12],b'WEBP')
        pos=12; frames=[]
        while pos+8<=len(data):
            size=int.from_bytes(data[pos+4:pos+8],'little')
            if data[pos:pos+4]==b'ANMF':
                frames.append(int.from_bytes(data[pos+20:pos+23],'little'))
            pos+=8+size+(size%2)
        self.assertEqual(frames,[160,160,160,160,400])
        ico=(ROOT/'shared/assets/security.ico').read_bytes()
        self.assertEqual(struct.unpack("<HHH",ico[:6]),(0,1,6))
        self.assertIn('security.ico',(ROOT/'installer/preview.nsi').read_text(encoding='utf-8-sig'))
        self.assertIn('android:icon="@mipmap/ic_launcher"',(ROOT/'android/app/src/main/AndroidManifest.xml').read_text())
    def test_candidate_nsis_identity_is_separate_and_test_only(self):
        script=(ROOT/'installer/preview.nsi').read_text(encoding='utf-8-sig')
        candidate, preview=script.split('!ifdef PAKER_RELEASE_CANDIDATE',1)[1].split('!else',1)
        preview=preview.split('!endif',1)[0]
        self.assertIn(build_windows.RELEASE_KEY, candidate)
        self.assertNotIn(build_windows.PREVIEW_KEY, candidate)
        self.assertIn(build_windows.PREVIEW_KEY, preview)
        self.assertIn('paker-security-release.id', candidate)
        self.assertIn('paker-security-preview.id', preview)
        self.assertIn('UNSIGNED-release-candidate.exe', candidate)
        self.assertIn('UNSIGNED-test-setup.exe', preview)
        self.assertIn('StrCmp $1 "${MARKER_VALUE}" install wrongdir', script)
        with patch.dict(build_windows.os.environ, {'GITHUB_ACTIONS':'true','RUNNER_ENVIRONMENT':'self-hosted'}, clear=True):
            with self.assertRaises(RuntimeError):
                build_windows.candidate_identity_smoke(Path('unused'), Path('unused'))

    def test_unsigned_candidate_requires_authenticode_provider_and_fail_closed_status(self):
        with patch.object(build_windows.shutil, 'which', return_value=None):
            with self.assertRaises(RuntimeError):
                build_windows.assert_unsigned_candidate(Path('candidate.exe'))
        with patch.object(build_windows.shutil, 'which', return_value='pwsh'), patch.object(build_windows, 'run') as invoke:
            build_windows.assert_unsigned_candidate(Path('candidate.exe'))
            args, kwargs = invoke.call_args
            self.assertEqual(args[0], 'pwsh')
            self.assertIn("Import-Module Microsoft.PowerShell.Security -ErrorAction Stop", args[-1])
            self.assertIn("$signature.Status -ne 'NotSigned'", args[-1])
            self.assertIn("$ErrorActionPreference = 'Stop'", args[-1])
            self.assertEqual(kwargs['env']['PAKER_CANDIDATE_PATH'], 'candidate.exe')
        with patch.object(build_windows.shutil, 'which', return_value='pwsh'), patch.object(build_windows, 'run', side_effect=RuntimeError('provider failed')):
            with self.assertRaises(RuntimeError):
                build_windows.assert_unsigned_candidate(Path('candidate.exe'))

    def test_nsis_locales_and_exact_uninstall(self):
        script=(ROOT/'installer/preview.nsi').read_text(encoding='utf-8-sig')
        langs=[line for line in script.splitlines() if line.startswith('!insertmacro MUI_LANGUAGE ')]
        self.assertEqual(len(langs),14)
        self.assertEqual(langs[0],'!insertmacro MUI_LANGUAGE "English"')
        self.assertNotIn('RMDir /r',script)
        self.assertIn('RequestExecutionLevel user',script)
        self.assertTrue((ROOT/'installer/langpage.nsh').read_bytes().startswith(b'\xef\xbb\xbf'))
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); (root/'installer').mkdir()
            payload=root/'dist'; (payload/'nested').mkdir(parents=True)
            (payload/'app.exe').write_bytes(b'test')
            (payload/'nested'/'note.txt').write_text('test')
            with patch.object(build_windows,'ROOT',root):
                self.assertEqual(build_windows.nsis_payload(payload),2)
            preflight=(root/'installer/payload-preflight.nsh').read_text(encoding='utf-8-sig').splitlines()
            self.assertEqual(preflight, ['StrCpy $0 "$INSTDIR\\app.exe"','Call CheckWritable',
                                         'StrCpy $0 "$INSTDIR\\nested\\note.txt"','Call CheckWritable'])
            self.assertLess(script.index('!include "payload-preflight.nsh"'),script.index('!include "payload-install.nsh"'))
            self.assertIn('SetOverwrite try',script)
            install=(root/'installer/payload-install.nsh').read_text(encoding='utf-8-sig').splitlines()
            for i,line in enumerate(install):
                if line.startswith(('File ','SetOutPath ')):
                    self.assertEqual(install[i-1],'ClearErrors')
                    self.assertEqual(install[i+1],'IfErrors write_failed')
            lines=(root/'installer/payload-uninstall.nsh').read_text(encoding='utf-8-sig').splitlines()
            self.assertEqual(set(lines),{'Delete "$INSTDIR\\app.exe"','Delete "$INSTDIR\\nested\\note.txt"','RMDir "$INSTDIR\\nested"'})
