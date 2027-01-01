import unittest
from desktop.appearance import LIGHT,DARK,metric_text,scan_metrics,dashboard_metrics,dashboard_status,normalize_work_area,fitted_window
from desktop.i18n import STRINGS,LANGUAGES
from desktop.ui_copy import UI_STRINGS
from shared.scanner import Result,summarize


class AppearanceTests(unittest.TestCase):
    def test_window_fits_fullhd_at_150_percent(self):
        area=normalize_work_area(1280,720,(0,0,1920,1080),(0,0,1920,1008))
        self.assertEqual(area,(0,0,1280,672))
        w,h,x,y,mw,mh=fitted_window(area)
        self.assertEqual((w,h,mw,mh),(1120,620,980,620))
        self.assertLessEqual(x+w+12,area[2])
        self.assertLessEqual(y+h+38,area[3])

    def test_work_area_accounts_for_top_and_side_taskbars(self):
        area=normalize_work_area(1280,720,(0,0,1920,1080),(96,60,1920,1080))
        self.assertEqual(area,(64,40,1280,720))
        w,h,x,y,mw,mh=fitted_window(area)
        self.assertGreaterEqual(x,area[0])
        self.assertGreaterEqual(y,area[1])
        self.assertLessEqual(x+w+12,area[2])
        self.assertLessEqual(y+h+38,area[3])

    def test_minimum_does_not_exceed_available_space(self):
        for area in [(0,0,800,480),(0,0,1280,672),(0,0,1920,1040)]:
            w,h,x,y,mw,mh=fitted_window(area)
            self.assertLessEqual(mw,w)
            self.assertLessEqual(mh,h)
            self.assertLessEqual(w+32,area[2])
            self.assertLessEqual(h+52,area[3])

    def test_invalid_work_area(self):
        with self.assertRaises(ValueError):
            normalize_work_area(1280,720,(0,0,1920,1080),(0,0,2000,1080))

    def test_idle_metrics_do_not_claim_success(self):
        self.assertEqual(scan_metrics(0,None),(0,None,None,None))
        self.assertEqual(scan_metrics(20,None),(20,None,None,None))
        self.assertEqual(metric_text(None),"—")

    def test_actual_counts(self):
        summary=summarize([Result("one","detected"),Result("two","review"),
                           Result("three","incomplete"),Result("four","unknown")])
        self.assertEqual(scan_metrics(4,summary),(4,1,1,1))
        self.assertEqual(scan_metrics(5,summary),(5,None,None,None))
        self.assertEqual(metric_text(10000),"10 000")

    def test_family_colors_and_labels(self):
        self.assertEqual(LIGHT.brand,DARK.brand)
        self.assertEqual(LIGHT.brand,"#f97316")
        self.assertEqual(LIGHT.bg,"#f6f7fa")
        self.assertEqual(DARK.bg,"#0b101b")
        self.assertEqual(DARK.card,"#141b2a")
        self.assertEqual(DARK.line,"#263147")
        self.assertEqual(DARK.muted,"#b3bfd3")
        self.assertEqual(LIGHT.card,"#ffffff")
        self.assertEqual(DARK.success,"#10b981")
        self.assertEqual(LIGHT.review,"#f59e0b")
        self.assertEqual(DARK.danger,"#ef4444")
        self.assertNotEqual(STRINGS["pl"]["dash_title"],STRINGS["en"]["dash_title"])
        for labels in STRINGS.values():
            self.assertTrue(labels["dash_empty"])
            self.assertTrue(labels["dash_limited"])

    def test_idle_running_and_incomplete_dashboard(self):
        self.assertEqual(dashboard_metrics(0,None,False),(0,0,0,0))
        self.assertEqual(dashboard_metrics(0,None,True),(None,None,None,None))
        self.assertEqual(dashboard_metrics(1,None,True),(None,None,None,None))
        rows=[Result("a","unknown"),Result("b","skipped"),Result("c","detected")]
        summary=summarize(rows)
        self.assertEqual(dashboard_metrics(3,summary,False),(0,1,0,1))
        self.assertEqual(dashboard_status("ready",False,[],None),("ui_ready","success"))
        self.assertEqual(dashboard_status("scanning",True,[],None),("scanning","review"))
        self.assertEqual(dashboard_status("scanning",True,rows,None),("detected","danger"))
        self.assertEqual(dashboard_status("incomplete",False,rows,summary),("detected","danger"))
        unknown=[Result("a","unknown")]
        self.assertEqual(dashboard_status("finished",False,unknown,summarize(unknown)),("finished","review"))
        self.assertEqual(dashboard_status("cancelled",False,[],None),("cancelled","review"))

    def test_new_copy_does_not_override_translations(self):
        self.assertEqual(set(UI_STRINGS),set(LANGUAGES))
        for lang,labels in UI_STRINGS.items():
            self.assertTrue(all(labels.values()))
            self.assertFalse(set(labels)&set(STRINGS[lang]))
