"""Desktop vault preview. Local-only, fictitious data, no clipboard integration.
GPL-3.0-only.
"""
from __future__ import annotations
import time
import math
import tkinter as tk
from tkinter import ttk,filedialog,messagebox,simpledialog
from shared.vault import (FIELDS,MAX_ENTRIES,VaultError,VaultUnavailable,backend_available,
                          read_vault,save_new_vault,validate_entries)
from shared.passwords import generate_password

IDLE_SECONDS=300
REVEAL_SECONDS=15

class VaultWindow:
    def __init__(self,parent,tr,standalone=False):
        self.parent,self.tr=parent,tr
        self.title=tr("vault_preview")
        self.standalone=standalone
        self.window=parent if standalone else tk.Toplevel(parent)
        self.window.title(self.title)
        self.window.geometry("900x620")
        self.window.minsize(720,520)
        if not standalone:self.window.transient(parent)
        self.entries=[]
        self.index=None
        self.dirty=False
        self.busy=False
        self.closed=False
        self.timed_out=False
        self.rebuilding=False
        self.reveal_job=None
        self.tick_job=None
        self.deadline=time.monotonic()+IDLE_SECONDS
        self.vars={key:tk.StringVar(master=self.window) for key in FIELDS}
        frame=ttk.Frame(self.window,padding=16)
        frame.pack(fill="both",expand=True)
        ttk.Label(frame,text=self.title,font=("TkDefaultFont",17,"bold")).pack(anchor="w")
        ttk.Label(frame,text=tr("vault_warning"),wraplength=670,justify="left").pack(fill="x",pady=(6,12))
        filebar=ttk.Frame(frame)
        filebar.pack(fill="x",pady=(0,8))
        file_actions=(("vault_new",self.new),("vault_open",self.open),("vault_save",self.save),("vault_lock",self.close))
        for i,(label,callback) in enumerate(file_actions):
            filebar.columnconfigure(i%2,weight=1)
            ttk.Button(filebar,text=tr(label),command=callback).grid(row=i//2,column=i%2,sticky="ew",padx=3,pady=2)
        body=ttk.Frame(frame)
        body.pack(fill="both",expand=True)
        left=ttk.Frame(body)
        left.pack(side="left",fill="both",expand=True,padx=(0,12))
        self.tree=ttk.Treeview(left,show="tree",selectmode="browse",height=10)
        scrollbar=ttk.Scrollbar(left,orient="vertical",command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right",fill="y")
        self.tree.pack(fill="both",expand=True)
        self.tree.bind("<<TreeviewSelect>>",self.select)
        right=ttk.Frame(body)
        right.pack(side="left",fill="both",expand=True)
        labelkeys={"title":"vault_title","username":"vault_user","site":"vault_site","password":"vault_secret"}
        self.fields={}
        for field in FIELDS:
            ttk.Label(right,text=tr(labelkeys[field])).pack(anchor="w")
            widget=ttk.Entry(right,textvariable=self.vars[field],show="*" if field=="password" else "",width=34)
            widget.pack(fill="x",pady=(2,6))
            self.fields[field]=widget
        self.secret=self.fields["password"]
        row=ttk.Frame(right)
        row.pack(fill="x",pady=(2,8))
        ttk.Button(row,text=tr("vault_reveal"),command=self.reveal).pack(side="left",padx=(0,4))
        ttk.Button(row,text=tr("vault_generate"),command=self.generate).pack(side="left")
        editbar=ttk.Frame(right)
        editbar.pack(fill="x")
        ttk.Button(editbar,text=tr("vault_add"),command=self.new_entry).pack(side="left",padx=(0,4))
        ttk.Button(editbar,text=tr("vault_apply"),command=self.apply).pack(side="left",padx=(0,4))
        ttk.Button(editbar,text=tr("vault_delete"),command=self.delete).pack(side="left")
        self.status=ttk.Label(frame)
        self.status.pack(anchor="w",pady=(10,0))
        self.timer=ttk.Label(frame)
        self.timer.pack(anchor="w")
        self.window.bind("<KeyPress>",self.activity,add="+")
        self.window.bind("<ButtonPress>",self.activity,add="+")
        self.window.protocol("WM_DELETE_WINDOW",self.close)
        if not standalone:self.window.grab_set()
        self.refresh()
        self.tick()

    def activity(self,_event=None):
        if not self.busy and not self.closed and not self.timed_out:
            self.deadline=time.monotonic()+IDLE_SECONDS

    def tick(self):
        if self.closed:return
        remain=max(0,math.ceil(self.deadline-time.monotonic()))
        self.timer.configure(text=self.tr("vault_idle").format(seconds=remain))
        if remain<=0:
            # Even a pending native file/password dialog must not leave the
            # decrypted working copy visible. Closing the dialog itself may
            # be deferred by Tk/OS; its result is never accepted after expiry.
            if not self.timed_out:
                self.timed_out=True
                self.wipe_working_copy()
            if not self.busy:
                self.finish_timeout()
                return
        self.tick_job=self.window.after(1000,self.tick)

    def form(self):
        return {key:var.get() for key,var in self.vars.items()}

    def draft(self):
        baseline=self.entries[self.index] if self.index is not None and 0<=self.index<len(self.entries) else {k:"" for k in FIELDS}
        return self.form()!=baseline

    def hide(self):
        if self.reveal_job is not None:
            try:self.window.after_cancel(self.reveal_job)
            except tk.TclError:pass
            self.reveal_job=None
        if not self.closed:self.secret.configure(show="*")

    def reveal(self):
        if self.expired():return
        self.hide()
        self.secret.configure(show="")
        self.reveal_job=self.window.after(REVEAL_SECONDS*1000,self.hide)

    def generate(self):
        self.hide()
        self.vars["password"].set(generate_password())

    def load_form(self,index):
        self.hide()
        self.index=index
        entry=self.entries[index] if index is not None else {k:"" for k in FIELDS}
        for key,value in entry.items():self.vars[key].set(value)

    def refresh(self):
        self.rebuilding=True
        try:
            self.tree.delete(*self.tree.get_children())
            for i,entry in enumerate(self.entries):
                self.tree.insert("", "end",iid=str(i),text=entry["title"])
            if self.index is not None and self.index<len(self.entries):
                self.tree.selection_set(str(self.index))
            self.status.configure(text=self.tr("vault_count").format(count=len(self.entries)))
        finally:
            self.rebuilding=False

    def can_discard_form(self):
        return not self.draft() or self.ask_yes("vault_discard_draft")

    def ask_yes(self,key):
        self.busy=True
        try: answer=messagebox.askyesno(self.title,self.tr(key),parent=self.window)
        finally:self.busy=False
        return False if self.expired() else answer

    def select(self,_event=None):
        if self.closed or self.rebuilding or self.busy:return
        selected=self.tree.selection()
        index=int(selected[0]) if selected else None
        if index==self.index:return
        if not self.can_discard_form():
            if self.closed:return
            self.rebuilding=True
            try:
                if self.index is None:self.tree.selection_remove(*self.tree.selection())
                else:self.tree.selection_set(str(self.index))
            finally:self.rebuilding=False
            return
        self.load_form(index)

    def new_entry(self):
        if self.can_discard_form():
            self.load_form(None)
            self.refresh()
            self.fields["title"].focus_set()

    def apply(self):
        if self.expired():return
        updated=list(self.entries)
        index=self.index
        if index is None:
            if len(updated)>=MAX_ENTRIES:
                self.warn("vault_entry_invalid")
                return
            index=len(updated)
            updated.append(self.form())
        else:updated[index]=self.form()
        try: updated=validate_entries(updated)
        except VaultError:
            self.warn("vault_entry_invalid")
            return
        self.entries=updated
        self.dirty=True
        self.load_form(index)
        self.refresh()

    def delete(self):
        if self.index is None:return
        if not self.can_discard_form() or not self.ask_yes("vault_remove_confirm"):return
        del self.entries[self.index]
        self.dirty=True
        self.load_form(None)
        self.refresh()

    def can_discard_all(self):
        return not (self.dirty or self.draft()) or self.ask_yes("vault_dirty")

    def new(self):
        if self.can_discard_all():
            self.entries.clear()
            self.dirty=False
            self.load_form(None)
            self.refresh()

    def warn(self,key):
        self.busy=True
        try:messagebox.showwarning(self.title,self.tr(key),parent=self.window)
        finally:self.busy=False
        self.expired()

    def error(self,exc):
        self.warn("vault_missing" if isinstance(exc,VaultUnavailable) else "vault_exists" if str(exc)=="destination_exists" else "vault_error")

    def finish_timeout(self):
        self.lock()
        if not self.standalone:
            messagebox.showinfo(self.title,self.tr("vault_locked"),parent=self.parent)

    def expired(self):
        if self.closed:return True
        if self.timed_out or time.monotonic()>=self.deadline:
            self.finish_timeout()
            return True
        return False

    def open(self):
        if not self.can_discard_all():return
        self.hide()
        self.busy=True
        password=None
        try:
            path=filedialog.askopenfilename(parent=self.window,filetypes=[(self.tr("vault_filter"),"*.pakervault")])
            if not path or self.expired():return
            password=simpledialog.askstring(self.title,self.tr("vault_master"),show="*",parent=self.window)
            if password is None or self.expired():return
            entries=read_vault(path,password)
            if self.expired():return
            self.entries=entries
            self.dirty=False
            self.load_form(None)
            self.refresh()
        except (VaultError,OSError) as exc:
            self.error(exc)
        finally:
            password=None
            self.busy=False

    def save(self):
        if self.expired():return
        if self.draft():
            self.warn("vault_draft")
            return
        self.hide()
        self.busy=True
        password=confirm=None
        try:
            path=filedialog.asksaveasfilename(parent=self.window,defaultextension=".pakervault",
                    filetypes=[(self.tr("vault_filter"),"*.pakervault")])
            if not path or self.expired():return
            password=simpledialog.askstring(self.title,self.tr("vault_master"),show="*",parent=self.window)
            if password is None or self.expired():return
            confirm=simpledialog.askstring(self.title,self.tr("vault_confirm"),show="*",parent=self.window)
            if confirm is None or self.expired():return
            if password!=confirm:
                self.warn("vault_mismatch")
                return
            save_new_vault(path,self.entries,password)
            self.dirty=False
            if not self.expired():
                messagebox.showinfo(self.title,self.tr("vault_saved"),parent=self.window)
        except (VaultError,OSError) as exc:
            self.error(exc)
        finally:
            password=confirm=None
            self.busy=False

    def close(self):
        if self.can_discard_all():self.lock()

    def wipe_working_copy(self):
        self.hide()
        for var in self.vars.values():var.set("")
        self.entries.clear()
        self.index=None
        self.dirty=False
        self.tree.delete(*self.tree.get_children())

    def lock(self):
        if self.closed:return
        self.wipe_working_copy()
        self.closed=True
        if self.tick_job is not None:
            try:self.window.after_cancel(self.tick_job)
            except tk.TclError:pass
        try:self.window.grab_release()
        except tk.TclError:pass
        self.window.destroy()

def open_vault_window(parent,tr):
    if not backend_available():
        messagebox.showwarning(tr("vault_preview"),tr("vault_missing"),parent=parent)
        return
    VaultWindow(parent,tr)
