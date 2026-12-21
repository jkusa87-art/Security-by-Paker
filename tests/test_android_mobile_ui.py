"""Visual UI contract. Actual interactions are exercised by Android instrumentation."""
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
RES=ROOT/'android/app/src/main/res'
JAVA=ROOT/'android/app/src/main/java/io/github/jkusa87art/security'
class MobileUIContract(unittest.TestCase):
    def test_mobile_labels_in_every_supported_locale(self):
        keys={'mobile_scan','mobile_bases','mobile_tools','mobile_ready','mobile_empty','mobile_beta','mobile_unknown'}
        files=list(RES.glob('values*/mobile_ui.xml'))
        self.assertEqual(len(files),14)
        for p in files:
            entries={e.get('name'):e.text for e in ET.parse(p).getroot()}
            self.assertEqual(set(entries),keys,p)
            self.assertTrue(all(entries.values()),p)
        pl={e.get('name'):e.text for e in ET.parse(RES/'values-pl/mobile_ui.xml').getroot()}
        self.assertIn('beta',pl['mobile_beta'])
        self.assertIn('Nieznany',pl['mobile_unknown'])
    def test_scan_busy_and_navigation_keep_real_states(self):
        src=(JAVA/'MainActivity.java').read_text()
        for statement in ('cancel.setVisibility(busy&&!loading?View.VISIBLE:View.GONE)', 'if(busy&&page!=0)return;', 'pages[i].setVisibility(i==page?View.VISIBLE:View.GONE)', 'resultCaveat.setVisibility(unknown?View.VISIBLE:View.GONE)', 'new CertSessionView(this,warnings)'):
            self.assertIn(statement,src)
        self.assertIn('aiLab.setChecked(false)',src)
        self.assertIn('Intent.FLAG_GRANT_READ_URI_PERMISSION',src)
        self.assertNotIn('FLAG_GRANT_WRITE_URI_PERMISSION',src)
    def test_historical_hash_sources_explain_limits_in_pl_en(self):
        for locale in ('values','values-pl'):
            entries={e.get('name'):e.text for e in ET.parse(RES/locale/'hash_indicators.xml').getroot()}
            self.assertTrue({'hash_db_count','hash_db_historical','hash_db_source','hash_db_attribution','hash_db_local_error','hash_db_clear','hash_db_saved'} <= set(entries))
            self.assertIn('%1$d',entries['hash_db_count'])
            self.assertIn('%2$d',entries['hash_db_count'])
            self.assertIn('2021',entries['hash_db_historical'])
            self.assertIn('Open Government Licence v3.0',entries['hash_db_attribution'])
            self.assertIn('nationalarchives.gov.uk',entries['hash_db_attribution'])
        src=(JAVA/'MainActivity.java').read_text()
        self.assertIn('getString(R.string.hash_db_count,HashScanner.bundledCount(),hashes.size())',src)
        self.assertIn('R.string.hash_db_historical',src)
        self.assertIn('R.string.hash_db_attribution',src)
    def test_hash_storage_is_private_and_atomic(self):
        src=(JAVA/'MainActivity.java').read_text()
        store=(JAVA/'HashListStore.java').read_text()
        for statement in ('new HashListStore(getNoBackupFilesDir())','hashStore.replace(parsed,token)','hashStore.load()','if(parsed.isEmpty())','hashStoreUnreadable=bad'):
            self.assertIn(statement,src)
        self.assertIn('StandardCopyOption.ATOMIC_MOVE',store)
        self.assertIn('MessageDigest.isEqual',store)
        self.assertIn('getFD().sync()',store)
        self.assertIn('synchronized(LOCK)',store)
    def test_family_theme_and_touch_targets(self):
        src=(JAVA/'PakerActivity.java').read_text()
        for color in ('0xFF0B1120','0xFF111827','0xFFF97316','0xFFF8FAFC','0xFF0F172A'):
            self.assertIn(color,src)
        self.assertIn('b.setMinHeight(dp(48))',src)
        self.assertIn('new LinearLayout.LayoutParams(dp(48),dp(48))',src)
