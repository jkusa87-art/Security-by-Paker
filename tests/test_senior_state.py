"""Desktop state callbacks with fakes; not a graphical Tk test."""
from unittest.mock import Mock
import unittest
from desktop.senior_window import SeniorWindow
from desktop.i18n import STRINGS
from shared.family import QUESTIONS

def fake():
    w=SeniorWindow.__new__(SeniorWindow);w.tr=STRINGS["pl"].__getitem__
    w.answers=[];w.last_result=None
    for attr in ("progress","back","question","call_status","message","msg_status","msg_notes","window"):
        setattr(w,attr,Mock())
    w.choice_buttons=[Mock(),Mock(),Mock()]
    return w

class SeniorState(unittest.TestCase):
    def test_wizard_back_reset(self):
        w=fake()
        for a in ["no"]*len(QUESTIONS):w.answer(a)
        w.call_status.configure.assert_called_with(text=STRINGS["pl"]["family_no_selected_signals"])
        w.previous();self.assertEqual(len(w.answers),len(QUESTIONS)-1)
        w.answer("yes")
        w.call_status.configure.assert_called_with(text=STRINGS["pl"]["family_pause"])
        w.reset();self.assertEqual(w.answers,[])
        w.question.configure.assert_called_with(text=STRINGS["pl"]["family_question_payment"])

    def test_message_cleared_generic_output(self):
        w=fake();w.message.get.return_value="Podaj mi kod BLIK pilnie. TEST-ONLY-998811"
        w.analyze()
        w.message.delete.assert_called_with("1.0","end")
        self.assertEqual(w.last_result,"strong_signals")
        w.msg_status.configure.assert_called_with(text=STRINGS["pl"]["scam_strong_signals"])
        text=w.msg_notes.insert.call_args.args[1]
        self.assertNotIn("998811",text)
        self.assertIn(STRINGS["pl"]["family_advice"],text)
        w.close();self.assertIsNone(w.last_result);w.window.destroy.assert_called_once()

    def test_invalid_message_not_safe(self):
        w=fake();w.message.get.return_value=""
        w.analyze()
        w.msg_status.configure.assert_called_with(text=STRINGS["pl"]["family_incomplete"])
        self.assertIsNone(w.last_result)
