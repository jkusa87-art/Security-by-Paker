"""Explicit multiline local message review; never returns or stores raw text."""
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
from tkinter.scrolledtext import ScrolledText
from shared.scam import MAX_MESSAGE, BLANK
import re


def input_length(text):
    return len(text.encode("utf-16-le","surrogatepass"))//2


def input_valid(text):
    return 0<input_length(text)<=MAX_MESSAGE and re.fullmatch(BLANK,text) is None


class ScamInputDialog(simpledialog.Dialog):
    def __init__(self,parent,tr,inspect):
        self.tr=tr
        self.inspect=inspect
        self.analysis=None
        self.text=None
        super().__init__(parent,title=tr("module_scam"))

    def body(self,master):
        ttk.Label(master,text=self.tr("scam_prompt"),wraplength=550,justify="left").pack(fill="x",pady=(0,8))
        self.text=ScrolledText(master,width=65,height=8,wrap="word",undo=False)
        self.text.pack(fill="both",expand=True)
        self.length=ttk.Label(master)
        self.length.pack(anchor="w",pady=(4,0))
        self.text.bind("<<Modified>>",self.on_edit)
        self.update_count()
        return self.text

    def buttonbox(self):
        bar=ttk.Frame(self)
        bar.pack(fill="x",padx=12,pady=10)
        self.check=ttk.Button(bar,text=self.tr("scam_check"),command=self.ok,state="disabled")
        self.check.pack(side="left")
        ttk.Button(bar,text=self.tr("scam_clear"),command=self.clear).pack(side="left",padx=6)
        ttk.Button(bar,text=self.tr("scam_close"),command=self.cancel).pack(side="right")
        self.bind("<Escape>",self.cancel)
        self.bind("<Control-Return>",self.ok)
        self.update_count()

    def update_count(self):
        raw=self.text.get("1.0","end-1c")
        n=input_length(raw)
        label=f'{self.tr("scam_input_count")}: {n} / {MAX_MESSAGE}'
        if n>MAX_MESSAGE:
            label+=" · "+self.tr("scam_oversized")
        self.length.configure(text=label,wraplength=550)
        if hasattr(self,"check"):
            self.check.configure(state="normal" if input_valid(raw) else "disabled")

    def on_edit(self,_event=None):
        if self.text.edit_modified():
            self.text.edit_modified(False)
            self.update_count()

    def clear(self):
        self.text.delete("1.0","end")
        self.update_count()
        self.text.focus_set()

    def validate(self):
        raw=self.text.get("1.0","end-1c")
        if not input_valid(raw):
            messagebox.showwarning(self.tr("module_scam"),
                self.tr("scam_oversized" if input_length(raw)>MAX_MESSAGE else "scam_invalid"),parent=self)
            return False
        try:
            self.analysis=self.inspect(raw)
        except ValueError:
            messagebox.showwarning(self.tr("module_scam"),self.tr("scam_invalid"),parent=self)
            return False
        finally:
            del raw
        return True

    def apply(self):
        self.result=self.analysis
        self.analysis=None

    def destroy(self):
        if self.text is not None:
            self.text.delete("1.0","end")
            self.text=None
        self.analysis=None
        super().destroy()


class ScamResultDialog(simpledialog.Dialog):
    def __init__(self,parent,tr,content):
        self.tr=tr
        self.content=content
        self.text=None
        super().__init__(parent,title=tr("scam_result"))

    def body(self,master):
        self.text=ScrolledText(master,width=70,height=18,wrap="word",undo=False)
        self.text.insert("1.0",self.content)
        self.text.configure(state="disabled")
        self.text.pack(fill="both",expand=True)
        return self.text

    def buttonbox(self):
        ttk.Button(self,text=self.tr("scam_close"),command=self.cancel).pack(pady=10)
        self.bind("<Escape>",self.cancel)

    def destroy(self):
        if self.text is not None:
            self.text.configure(state="normal")
            self.text.delete("1.0","end")
            self.text=None
        self.content=None
        super().destroy()
