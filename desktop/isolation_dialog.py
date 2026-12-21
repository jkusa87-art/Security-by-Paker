"""Explicit dialog flow for incident copies; never removes or executes a source."""
from tkinter import filedialog, messagebox, simpledialog
from shared.isolation import (
    ISOLATED_EXT, RECOVERED_EXT, IsolationError, create_copy, eligible, recover_copy, verify_copy,
)
from .safe_text import safe_text


def _error(parent,tr,exc):
    key="isolation_error_"+str(exc)
    known=("invalid_result","size_limit","source_changed","read_failed","unsupported",
           "invalid_extension","destination_exists","write_failed","destination_changed",
           "crypto_unavailable","invalid_password","invalid_container","authentication_failed")
    if str(exc) not in known:key="isolation_error_unexpected"
    messagebox.showwarning(tr("isolation_title"),tr(key),parent=parent)


def create_dialog(parent,tr,result):
    if not eligible(result):
        _error(parent,tr,IsolationError("invalid_result"))
        return
    title=tr("isolation_title")
    if not messagebox.askyesno(title,tr("isolation_confirm")+"\n\n"+safe_text(result.path)
                               +"\nSHA-256: "+result.sha256,parent=parent):
        return
    dest=filedialog.asksaveasfilename(parent=parent,defaultextension=ISOLATED_EXT,
                                      initialfile="incident"+ISOLATED_EXT,
                                      filetypes=[(tr("isolation_filter"),"*"+ISOLATED_EXT)])
    if not dest:return
    password=confirmation=None
    try:
        password=simpledialog.askstring(title,tr("isolation_password"),show="*",parent=parent)
        if password is None:return
        confirmation=simpledialog.askstring(title,tr("isolation_repeat"),show="*",parent=parent)
        if confirmation is None:return
        if password!=confirmation:
            messagebox.showwarning(title,tr("isolation_mismatch"),parent=parent)
            return
        info=create_copy(result,dest,password)
        messagebox.showinfo(title,tr("isolation_saved")+"\n\nSHA-256: "+info.sha256,parent=parent)
    except (IsolationError,OSError) as exc:
        _error(parent,tr,exc)
    finally:
        password=confirmation=None


def recover_dialog(parent,tr):
    title=tr("isolation_title")
    container=filedialog.askopenfilename(parent=parent,filetypes=[(tr("isolation_filter"),"*"+ISOLATED_EXT)])
    if not container:return
    if not messagebox.askyesno(title,tr("isolation_recover_confirm"),parent=parent):
        return
    dest=filedialog.asksaveasfilename(parent=parent,defaultextension=RECOVERED_EXT,
                                      initialfile="recovered"+RECOVERED_EXT,
                                      filetypes=[(tr("isolation_recovered_filter"),"*"+RECOVERED_EXT)])
    if not dest:return
    password=None
    try:
        password=simpledialog.askstring(title,tr("isolation_password_open"),show="*",parent=parent)
        if password is None:return
        info=recover_copy(container,dest,password)
        messagebox.showinfo(title,tr("isolation_recovered")+"\n\nSHA-256: "+info.sha256,parent=parent)
    except (IsolationError,OSError) as exc:
        _error(parent,tr,exc)
    finally:
        password=None

def verify_dialog(parent,tr):
    title=tr("isolation_title")
    container=filedialog.askopenfilename(parent=parent,filetypes=[(tr("isolation_filter"),"*"+ISOLATED_EXT)])
    if not container:return
    password=None
    try:
        password=simpledialog.askstring(title,tr("isolation_password_open"),show="*",parent=parent)
        if password is None:return
        info=verify_copy(container,password)
        messagebox.showinfo(title,tr("isolation_verified")+"\n\nSHA-256: "+info.sha256+"\n"+tr("size")+": "+str(info.size),parent=parent)
    except (IsolationError,OSError) as exc:
        _error(parent,tr,exc)
    finally:
        password=None
