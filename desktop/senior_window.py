"""Accessible local manual self-check, no background monitoring. GPL-3.0-only."""
from __future__ import annotations
import tkinter as tk
from tkinter import ttk
from shared.family import QUESTIONS,checklist
from shared.scam import inspect_message

class SeniorWindow:
    def __init__(self,parent,tr):
        self.tr=tr
        self.window=tk.Toplevel(parent)
        self.window.title(tr("family_title"));self.window.geometry("900x730")
        self.window.minsize(650,560);self.window.transient(parent)
        self.window.protocol("WM_DELETE_WINDOW",self.close)
        self.answers=[];self.last_result=None
        style=ttk.Style(self.window)
        style.configure("Senior.TNotebook.Tab",font=("TkDefaultFont",16),padding=10)
        style.configure("Senior.TButton",font=("TkDefaultFont",16),padding=12)
        style.configure("Senior.TLabel",font=("TkDefaultFont",15))
        style.configure("SeniorTitle.TLabel",font=("TkDefaultFont",22,"bold"))
        style.configure("SeniorResult.TLabel",font=("TkDefaultFont",18,"bold"))
        frame=ttk.Frame(self.window,padding=18);frame.pack(fill="both",expand=True)
        ttk.Label(frame,text=tr("family_title"),style="SeniorTitle.TLabel").pack(anchor="w")
        ttk.Label(frame,text=tr("family_intro"),wraplength=620,style="Senior.TLabel").pack(fill="x",pady=(4,10))
        self.tabs=ttk.Notebook(frame,style="Senior.TNotebook")
        self.tabs.pack(fill="both",expand=True)
        self.msg_frame=ttk.Frame(self.tabs,padding=12);self.tabs.add(self.msg_frame,text=tr("family_tab_message"))
        ttk.Label(self.msg_frame,text=tr("family_message_ready"),style="Senior.TLabel",wraplength=580).pack(fill="x")
        self.message=tk.Text(self.msg_frame,height=5,font=("TkDefaultFont",16),wrap="word",undo=False)
        self.message.pack(fill="x",pady=8)
        row=ttk.Frame(self.msg_frame);row.pack(fill="x")
        ttk.Button(row,text=tr("scam_check"),style="Senior.TButton",command=self.analyze).pack(side="left",fill="x",expand=True)
        ttk.Button(row,text=tr("password_clear"),style="Senior.TButton",command=self.clear_message).pack(side="left",fill="x",expand=True,padx=(8,0))
        self.msg_status=ttk.Label(self.msg_frame,text="",style="SeniorResult.TLabel",wraplength=580)
        self.msg_status.pack(fill="x",pady=8)
        notes_frame=ttk.Frame(self.msg_frame);notes_frame.pack(fill="both",expand=True)
        self.msg_notes=tk.Text(notes_frame,height=6,font=("TkDefaultFont",15),wrap="word",undo=False,state="disabled")
        notes_scroll=ttk.Scrollbar(notes_frame,orient="vertical",command=self.msg_notes.yview)
        self.msg_notes.configure(yscrollcommand=notes_scroll.set)
        notes_scroll.pack(side="right",fill="y");self.msg_notes.pack(fill="both",expand=True)
        self.call_frame=ttk.Frame(self.tabs,padding=16);self.tabs.add(self.call_frame,text=tr("family_tab_call"))
        ttk.Label(self.call_frame,text=tr("family_call_intro"),style="Senior.TLabel",wraplength=580).pack(fill="x")
        self.progress=ttk.Label(self.call_frame,style="Senior.TLabel");self.progress.pack(anchor="w",pady=8)
        self.question=ttk.Label(self.call_frame,style="SeniorResult.TLabel",wraplength=580)
        self.question.pack(fill="x",pady=10)
        choice=ttk.Frame(self.call_frame);choice.pack(fill="x",pady=8)
        self.choice_buttons=[]
        for a in ("yes","no","unknown"):
            b=ttk.Button(choice,text=tr("family_"+a),style="Senior.TButton",command=lambda k=a:self.answer(k))
            b.pack(side="left",fill="x",expand=True,padx=3);self.choice_buttons.append(b)
        nav=ttk.Frame(self.call_frame);nav.pack(fill="x")
        self.back=ttk.Button(nav,text=tr("family_back"),style="Senior.TButton",command=self.previous);self.back.pack(side="left")
        ttk.Button(nav,text=tr("family_reset"),style="Senior.TButton",command=self.reset).pack(side="right")
        self.call_status=ttk.Label(self.call_frame,text="",style="SeniorResult.TLabel",wraplength=580)
        self.call_status.pack(fill="x",pady=12)
        ttk.Label(self.call_frame,text=tr("family_advice"),style="Senior.TLabel",wraplength=580).pack(fill="x")
        help_frame=ttk.Frame(self.tabs,padding=16);self.tabs.add(help_frame,text=tr("family_tab_help"))
        ttk.Label(help_frame,text=tr("family_help_manual"),style="Senior.TLabel",wraplength=580).pack(fill="x",pady=(0,12))
        # Fixed, selectable text. No automatic clipboard or external application interaction.
        help_text=tk.Text(help_frame,height=4,font=("TkDefaultFont",18),wrap="word",undo=False)
        help_text.insert("1.0",tr("family_help_text"));help_text.configure(state="disabled")
        help_text.pack(fill="x")
        ttk.Label(help_frame,text=tr("family_advice"),style="Senior.TLabel",wraplength=580).pack(fill="x",pady=12)
        ttk.Button(frame,text=tr("family_help"),style="Senior.TButton",command=lambda:self.tabs.select(help_frame)).pack(fill="x",pady=(8,0))
        self.render()

    def set_notes(self,text):
        self.msg_notes.configure(state="normal");self.msg_notes.delete("1.0","end")
        self.msg_notes.insert("1.0",text);self.msg_notes.configure(state="disabled")

    def clear_message(self):
        self.message.delete("1.0","end");self.msg_status.configure(text="");self.set_notes("")
        self.last_result=None

    def analyze(self):
        # Do not keep the text or return it in results.
        raw=self.message.get("1.0","end-1c")
        self.clear_message()
        try:
            r=inspect_message(raw)
            self.last_result=r["status"]
            self.msg_status.configure(text=self.tr("scam_"+r["status"]))
            # Show concise category-specific guidance, never raw content.
            notes=[self.tr("scam_"+k) for k in r["patterns"]]
            advice=[self.tr("scam_action_"+k) for k in r["actions"]]
            self.set_notes("\n".join(notes+advice+[self.tr("family_advice"),self.tr("scam_guidance")]))
        except ValueError:
            self.msg_status.configure(text=self.tr("family_incomplete"))
            self.set_notes(self.tr("family_advice"))

    def render(self):
        step=len(self.answers)
        self.progress.configure(text=self.tr("family_question_number").format(current=min(step+1,len(QUESTIONS)),total=len(QUESTIONS)))
        self.back.configure(state="normal" if step else "disabled")
        if step==len(QUESTIONS):
            self.question.configure(text="")
            status=checklist(self.answers)["status"]
            self.call_status.configure(text=self.tr("family_"+status))
            for b in self.choice_buttons:b.configure(state="disabled")
        else:
            self.question.configure(text=self.tr("family_question_"+QUESTIONS[step]))
            self.call_status.configure(text="")
            for b in self.choice_buttons:b.configure(state="normal")

    def answer(self,value):
        if len(self.answers)<len(QUESTIONS):
            self.answers.append(value);self.render()

    def previous(self):
        if self.answers:self.answers.pop();self.render()

    def reset(self):
        self.answers.clear();self.render()

    def close(self):
        self.clear_message();self.answers.clear();self.window.destroy()
