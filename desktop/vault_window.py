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
from .appearance import FONT,ControlArt,RoundedCard,fill_wrap,palette,style_widgets,system_dark

IDLE_SECONDS=300
REVEAL_SECONDS=15

class VaultWindow:
    def __init__(self,parent,tr,standalone=False,dark=None):
        self.parent,self.tr=parent,tr
        self.title=tr("vault_preview")
        self.standalone=standalone
        self.window=parent if standalone else tk.Toplevel(parent)
        self.window.title(self.title)
        self.window.geometry("900x620")
        self.window.minsize(780,560)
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
        if standalone:self.apply_look(system_dark() if dark is None else dark)
        frame=ttk.Frame(self.window,padding=(24,18,24,14))
        frame.pack(fill="both",expand=True)
        ttk.Label(frame,text=self.title,style="Title.TLabel").pack(anchor="w")
        # Wrapped from the start, so the minimum height below counts every line.
        fill_wrap(ttk.Label(frame,text=tr("vault_warning"),style="Sub.TLabel",justify="left",wraplength=700)).pack(fill="x",pady=(4,12))
        # The bottom rows are packed first: they stay visible in a small window.
        foot=ttk.Frame(frame)
        foot.pack(side="bottom",fill="x",pady=(10,0))
        self.status=ttk.Label(foot,style="Sub.TLabel")
        self.status.pack(side="left")
        self.timer=ttk.Label(foot,style="Sub.TLabel")
        self.timer.pack(side="right")
        files=RoundedCard(frame,padding=(14,12))
        files.pack(fill="x",pady=(0,12))
        file_actions=(("vault_new",self.new),("vault_open",self.open),("vault_save",self.save),("vault_lock",self.close))
        for i,(label,callback) in enumerate(file_actions):
            files.columnconfigure(i%2,weight=1,uniform="files")
            ttk.Button(files,text=tr(label),command=callback).grid(row=i//2,column=i%2,sticky="ew",padx=4,pady=4)
        body=ttk.Frame(frame)
        body.pack(fill="both",expand=True)
        body.columnconfigure(0,weight=1,uniform="body")
        body.columnconfigure(1,weight=2,uniform="body")
        body.rowconfigure(0,weight=1)
        left=RoundedCard(body,padding=12)
        left.grid(row=0,column=0,sticky="nsew",padx=(0,12))
        self.tree=ttk.Treeview(left,show="tree",selectmode="browse",height=6)
        scrollbar=ttk.Scrollbar(left,orient="vertical",command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right",fill="y")
        self.tree.pack(fill="both",expand=True)
        self.tree.bind("<<TreeviewSelect>>",self.select)
        right=RoundedCard(body,padding=(18,14))
        right.grid(row=0,column=1,sticky="nsew")
        labelkeys={"title":"vault_title","username":"vault_user","site":"vault_site","password":"vault_secret"}
        self.fields={}
        form=ttk.Frame(right,style="Surface.TFrame")
        form.pack(fill="x")
        for i,field in enumerate(FIELDS):
            # Two columns keep every button visible at the smallest window size.
            form.columnconfigure(i%2,weight=1,uniform="fields")
            cell=ttk.Frame(form,style="Surface.TFrame")
            cell.grid(row=i//2,column=i%2,sticky="sew",padx=(0,4) if i%2==0 else (4,0))
            fill_wrap(ttk.Label(cell,text=tr(labelkeys[field]),style="CardMuted.TLabel",justify="left")).pack(fill="x")
            widget=ttk.Entry(cell,textvariable=self.vars[field],show="*" if field=="password" else "",width=12,font=(FONT,10))
            widget.pack(fill="x",pady=(2,8))
            self.fields[field]=widget
        self.secret=self.fields["password"]
        row=ttk.Frame(right,style="Surface.TFrame")
        row.pack(fill="x",pady=(2,10))
        for i,(label,callback) in enumerate((("vault_reveal",self.reveal),("vault_generate",self.generate))):
            row.columnconfigure(i,weight=1,uniform="secret")
            ttk.Button(row,text=tr(label),command=callback).grid(row=0,column=i,sticky="ew",padx=(0 if i==0 else 4,4 if i==0 else 0))
        editbar=ttk.Frame(right,style="Surface.TFrame")
        editbar.pack(fill="x")
        edits=(("vault_apply",self.apply,"Accent.TButton"),("vault_add",self.new_entry,"TButton"),("vault_delete",self.delete,"TButton"))
        for i,(label,callback,style) in enumerate(edits):
            editbar.columnconfigure(i,weight=1)
            ttk.Button(editbar,text=tr(label),command=callback,style=style).grid(row=0,column=i,sticky="ew",padx=(0 if i==0 else 4,4 if i<2 else 0))
        # Longer texts or taller fonts may need more room than the usual minimum.
        self.window.update_idletasks()
        self.window.minsize(min(max(780,self.window.winfo_reqwidth()),self.window.winfo_screenwidth()-32),
                            min(max(560,self.window.winfo_reqheight()),self.window.winfo_screenheight()-80))
        self.window.bind("<KeyPress>",self.activity,add="+")
        self.window.bind("<ButtonPress>",self.activity,add="+")
        self.window.protocol("WM_DELETE_WINDOW",self.close)
        if not standalone:self.window.grab_set()
        self.refresh()
        self.tick()

    def apply_look(self,dark):
        """A separate process has no styles of the main window: apply the same ones."""
        colors=palette(dark)
        self.style=ttk.Style(self.window)
        self.style.theme_use("clam")
        self.art=ControlArt(self.window,self.style)
        self.window.configure(bg=colors.bg)
        self.art.apply(colors)
        style_widgets(self.window,self.style,colors,dark)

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
