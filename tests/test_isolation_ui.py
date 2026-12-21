"""Dialog-state tests with injected mock dialogs; not rendered GUI."""
import unittest
from unittest.mock import Mock,patch
from desktop.i18n import STRINGS,ISOLATION_EN,ISOLATION_PL
from desktop.isolation_dialog import create_dialog,recover_dialog,verify_dialog
from shared.scanner import Result
from shared.isolation import CopyInfo,IsolationError

class IsolationUI(unittest.TestCase):
    def setUp(self):
        self.parent=Mock()
        self.tr=STRINGS["pl"].__getitem__
        self.r=Result("synthetic.txt","review",4,"a"*64)
        self.info=CopyInfo(4,"a"*64)

    @patch("desktop.isolation_dialog.create_copy")
    @patch("desktop.isolation_dialog.messagebox")
    def test_decline_copy(self,box,create):
        box.askyesno.return_value=False
        create_dialog(self.parent,self.tr,self.r)
        create.assert_not_called()

    @patch("desktop.isolation_dialog.create_copy")
    @patch("desktop.isolation_dialog.simpledialog")
    @patch("desktop.isolation_dialog.filedialog")
    @patch("desktop.isolation_dialog.messagebox")
    def test_mismatch_and_cancel(self,box,file,dialog,create):
        box.askyesno.return_value=True
        file.asksaveasfilename.return_value="fixture.paker-isolated"
        for answers in (["fictional-1","fictional-2"],[None],["fictional-1",None]):
            dialog.askstring.side_effect=answers
            create_dialog(self.parent,self.tr,self.r)
        create.assert_not_called()

    @patch("desktop.isolation_dialog.create_copy")
    @patch("desktop.isolation_dialog.simpledialog")
    @patch("desktop.isolation_dialog.filedialog")
    @patch("desktop.isolation_dialog.messagebox")
    def test_success_only_after_copy(self,box,file,dialog,create):
        box.askyesno.return_value=True
        file.asksaveasfilename.return_value="fixture.paker-isolated"
        dialog.askstring.side_effect=["fictional fixture password"]*2
        create.return_value=self.info
        create_dialog(self.parent,self.tr,self.r)
        create.assert_called_once_with(self.r,"fixture.paker-isolated","fictional fixture password")
        self.assertIn("NIE został przeniesiony",box.showinfo.call_args.args[1])

    @patch("desktop.isolation_dialog.recover_copy")
    @patch("desktop.isolation_dialog.filedialog")
    @patch("desktop.isolation_dialog.messagebox")
    def test_decline_recovery(self,box,file,recover):
        file.askopenfilename.return_value="fixture.paker-isolated"
        box.askyesno.return_value=False
        recover_dialog(self.parent,self.tr)
        file.asksaveasfilename.assert_not_called()
        recover.assert_not_called()

    @patch("desktop.isolation_dialog.recover_copy")
    @patch("desktop.isolation_dialog.simpledialog")
    @patch("desktop.isolation_dialog.filedialog")
    @patch("desktop.isolation_dialog.messagebox")
    def test_no_success_on_authentication_error(self,box,file,dialog,recover):
        file.askopenfilename.return_value="fixture.paker-isolated"
        file.asksaveasfilename.return_value="fixture.paker-recovered"
        dialog.askstring.return_value="fictional fixture password"
        box.askyesno.return_value=True
        recover.side_effect=IsolationError("authentication_failed")
        recover_dialog(self.parent,self.tr)
        box.showinfo.assert_not_called()
        box.showwarning.assert_called_once()

    @patch("desktop.isolation_dialog.verify_copy")
    @patch("desktop.isolation_dialog.simpledialog")
    @patch("desktop.isolation_dialog.filedialog")
    @patch("desktop.isolation_dialog.messagebox")
    def test_verification_does_not_choose_output(self,box,file,dialog,verify):
        file.askopenfilename.return_value="fixture.paker-isolated"
        dialog.askstring.return_value="fixture password"
        verify.return_value=self.info
        verify_dialog(self.parent,self.tr)
        verify.assert_called_once()
        file.asksaveasfilename.assert_not_called()
        self.assertIn("Nie zapisano nieszyfrowanego",box.showinfo.call_args.args[1])

    def test_translations(self):
        self.assertEqual(set(ISOLATION_PL),set(ISOLATION_EN))
        for lang,d in (("pl",ISOLATION_PL),("en",ISOLATION_EN)):
            for k,v in d.items():self.assertEqual(STRINGS[lang][k],v)
