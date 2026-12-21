"""Headless tests of vault state callbacks, not a rendered Tk GUI test."""
import time
import unittest
from unittest.mock import Mock,patch
from desktop.vault_window import VaultWindow
from shared.vault import FIELDS
from test_vault import ENTRY

class Var:
    def __init__(self,value=""):self.value=value
    def get(self):return self.value
    def set(self,value):self.value=value

def fixture():
    w=VaultWindow.__new__(VaultWindow)
    w.window=Mock()
    w.parent=Mock()
    w.title="Test vault"
    w.tr=lambda key: "Auto-lock {seconds}" if key=="vault_idle" else "Entries {count}" if key=="vault_count" else key
    w.standalone=True
    w.entries=[]
    w.index=None
    w.dirty=w.busy=w.closed=w.timed_out=w.rebuilding=False
    w.reveal_job=w.tick_job=None
    w.vars={k:Var() for k in FIELDS}
    w.secret=Mock()
    w.tree=Mock()
    w.tree.get_children.return_value=()
    w.status=Mock()
    w.timer=Mock()
    w.fields={"title":Mock()}
    w.deadline=time.monotonic()+300
    return w

class VaultStateTests(unittest.TestCase):
    def test_apply_and_modify(self):
        w=fixture()
        for k,v in ENTRY.items():w.vars[k].set(v)
        w.apply()
        self.assertEqual(w.entries,[ENTRY])
        self.assertTrue(w.dirty)
        self.assertFalse(w.draft())
        w.vars["password"].set("fictional-updated")
        self.assertTrue(w.draft())
        w.apply()
        self.assertEqual(w.entries[0]["password"],"fictional-updated")
        self.assertEqual(len(w.entries),1)

    def test_dirty_form_does_not_save(self):
        w=fixture()
        w.vars["title"].set("unapplied")
        w.warn=Mock()
        with patch("desktop.vault_window.filedialog.asksaveasfilename",side_effect=AssertionError):
            w.save()
        w.warn.assert_called_once_with("vault_draft")

    def test_reveal_and_lock(self):
        w=fixture()
        w.entries=[dict(ENTRY)]
        w.load_form(0)
        w.reveal()
        w.secret.configure.assert_called_with(show="")
        w.window.after.assert_called_with(15000,w.hide)
        w.lock()
        self.assertTrue(w.closed)
        self.assertEqual(w.entries,[])
        self.assertTrue(all(not x.get() for x in w.vars.values()))
        w.window.destroy.assert_called_once()

    def test_timeout_during_modal_clears_working_copy(self):
        w=fixture()
        w.entries=[dict(ENTRY)]
        w.load_form(0)
        w.busy=True
        w.deadline=time.monotonic()-1
        w.tick()
        self.assertTrue(w.timed_out)
        self.assertFalse(w.closed)
        self.assertEqual(w.entries,[])
        self.assertTrue(all(not x.get() for x in w.vars.values()))
        w.busy=False
        self.assertTrue(w.expired())
        self.assertTrue(w.closed)

    def test_no_write_after_expired_password_prompt(self):
        w=fixture()
        w.entries=[dict(ENTRY)]
        w.load_form(0)
        def after_timeout(*args,**kwargs):
            w.deadline=time.monotonic()-1
            w.tick()
            return "fictional-password-only"
        with patch("desktop.vault_window.filedialog.asksaveasfilename",return_value="fake.pakervault"),patch("desktop.vault_window.simpledialog.askstring",side_effect=after_timeout),patch("desktop.vault_window.save_new_vault",side_effect=AssertionError):
            w.save()
        self.assertTrue(w.closed)
        self.assertTrue(w.timed_out)

    def test_remove_requires_acknowledgement(self):
        w=fixture();w.entries=[dict(ENTRY)];w.load_form(0)
        w.ask_yes=Mock(return_value=False)
        w.delete()
        self.assertEqual(len(w.entries),1)
        w.ask_yes.return_value=True
        w.delete()
        self.assertEqual(w.entries,[])
        self.assertTrue(w.dirty)

if __name__=="__main__":unittest.main()
