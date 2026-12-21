import unittest

from desktop.i18n import STRINGS
from desktop.scan_status import scan_status_text
from shared.scanner import Evidence, MAX_FILES, Result, summarize


class ScanStatusTests(unittest.TestCase):
    def test_limit_and_unknown_are_explicit_in_polish_and_english(self):
        results = [Result("fixture.txt", "unknown", sha256="a" * 64),
                   Result("", "incomplete", evidence=[Evidence("Paker", "incomplete", "file_limit")])]
        summary = summarize(results)
        for language in ("pl", "en"):
            tr = STRINGS[language].__getitem__
            status = scan_status_text(tr, "incomplete", len(results), summary, file_limit=True)
            self.assertIn(tr("scan_file_limit_notice").format(limit=MAX_FILES), status)
            self.assertIn(tr("scan_unknown_notice"), status)
            self.assertIn(tr("incomplete"), status)
            self.assertFalse(summary["safety_verdict"])

    def test_no_limit_or_unknown_warning_on_ready_or_other_results(self):
        for language in ("pl", "en"):
            tr = STRINGS[language].__getitem__
            ready = scan_status_text(tr, "ready", 0)
            self.assertIn(tr("ready"), ready)
            self.assertNotIn(tr("scan_unknown_notice"), ready)
            summary = summarize([Result("fixture.txt", "review")])
            finished = scan_status_text(tr, "finished", 1, summary)
            self.assertNotIn(tr("scan_unknown_notice"), finished)
            self.assertNotIn(tr("scan_file_limit_notice").format(limit=MAX_FILES), finished)
