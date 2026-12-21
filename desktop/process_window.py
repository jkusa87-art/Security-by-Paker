"""Opt-in local process review; no persistence or automatic response."""
from __future__ import annotations

import queue
import threading
import time
import tkinter as tk
from tkinter import ttk, messagebox

from shared.process_monitor import (
    POLL_SECONDS, MAX_CONTEXT_AGE, ProcessTracker, ProcessMonitorError, windows_snapshot, remote_message_warning, select_findings,
)
from .i18n import PROCESS_EN
from .safe_text import safe_text


class ProcessWindow:
    def __init__(self, app):
        self.app=app
        # Freeze the selected language for the duration of this window.
        self.tr={key:app.tr(key) for key in PROCESS_EN}.__getitem__
        self.stop=threading.Event()
        self.pending=queue.Queue(maxsize=1)
        self.thread=None
        self.closing=False
        self.completion=None
        self.rows=()
        self.last_report=None
        self.filter_mode="all"
        self.order="review"
        self.window=tk.Toplevel(app.root)
        self.window.title(self.tr("process_title"))
        self.window.geometry("900x620")
        self.window.minsize(630,460)
        self.window.protocol("WM_DELETE_WINDOW",self.close)
        panel=ttk.Frame(self.window,padding=16)
        panel.pack(fill="both",expand=True)
        ttk.Label(panel,text=self.tr("process_title"),style="Title.TLabel").pack(anchor="w")
        ttk.Label(panel,text=self.tr("process_notice"),style="Notice.TLabel",wraplength=790,
                  justify="left").pack(fill="x",pady=8)
        bar=ttk.Frame(panel)
        bar.pack(fill="x",pady=(0,8))
        self.start_btn=ttk.Button(bar,text=self.tr("process_start"),command=self.start)
        self.start_btn.pack(side="left",padx=(0,6))
        self.stop_btn=ttk.Button(bar,text=self.tr("process_stop"),command=self.request_stop,state="disabled")
        self.stop_btn.pack(side="left",padx=(0,6))
        self.scan_btn=ttk.Button(bar,text=self.tr("process_scan_image"),command=self.scan_selected,state="disabled")
        self.scan_btn.pack(side="left")
        filters=ttk.Frame(panel)
        filters.pack(fill="x",pady=(0,8))
        ttk.Label(filters,text=self.tr("process_search")).pack(side="left",padx=(0,5))
        self.query=tk.StringVar()
        search=ttk.Entry(filters,textvariable=self.query,width=22)
        search.pack(side="left",padx=(0,8))
        self.query.trace_add("write",lambda *_:self.refresh_view())
        self.filter_modes=("all","review","new","limited")
        self.filter_selector=ttk.Combobox(filters,state="readonly",width=21,
                                            values=[self.tr("process_filter_"+k) for k in self.filter_modes])
        self.filter_selector.current(0)
        self.filter_selector.pack(side="left")
        self.filter_selector.bind("<<ComboboxSelected>>",self.change_filter)
        self.phase=ttk.Label(panel,text=self.tr("process_off"),style="Sub.TLabel")
        self.phase.pack(anchor="w",pady=(0,5))
        self.coverage=ttk.Label(panel,text="",wraplength=790,justify="left")
        self.coverage.pack(anchor="w",pady=(0,8))
        tabs=ttk.Notebook(panel)
        tabs.pack(fill="both",expand=True)
        table=ttk.Frame(tabs)
        event_panel=ttk.Frame(tabs)
        tabs.add(table,text=self.tr("process_current_tab"))
        tabs.add(event_panel,text=self.tr("process_history_tab"))
        cols=("pid","name","state","observation")
        self.tree=ttk.Treeview(table,columns=cols,show="headings",selectmode="browse")
        for key,width,minwidth in (("pid",70,55),("name",225,110),("state",225,125),("observation",155,100)):
            self.tree.heading(key,text=self.tr("process_col_"+key),command=lambda k=key:self.change_order(k))
            self.tree.column(key,width=width,minwidth=minwidth,stretch=key!="pid")
        vertical=ttk.Scrollbar(table,orient="vertical",command=self.tree.yview)
        vertical.pack(side="right",fill="y")
        self.tree.configure(yscrollcommand=vertical.set)
        self.tree.pack(fill="both",expand=True)
        self.tree.tag_configure("review",background="#fef3c7",foreground="#78350f")
        self.tree.bind("<<TreeviewSelect>>",self.detail)
        self.history=ttk.Treeview(event_panel,columns=("age","pid","name","signals"),show="headings",selectmode="none")
        for key,width,minwidth in (("age",90,75),("pid",70,55),("name",220,110),("signals",350,150)):
            self.history.heading(key,text=self.tr("process_col_"+key))
            self.history.column(key,width=width,minwidth=minwidth,stretch=key in ("name","signals"))
        hscroll=ttk.Scrollbar(event_panel,orient="vertical",command=self.history.yview)
        hscroll.pack(side="right",fill="y")
        self.history.configure(yscrollcommand=hscroll.set)
        self.history.pack(fill="both",expand=True)
        self.notes=ttk.Label(panel,text=self.tr("process_no_selection"),wraplength=790,justify="left")
        self.notes.pack(fill="x",pady=8)
        self.window.after(150,self.poll)

    def clear(self):
        self.rows=()
        self.last_report=None
        self.tree.delete(*self.tree.get_children())
        self.history.delete(*self.history.get_children())
        self.scan_btn.configure(state="disabled")
        self.coverage.configure(text="")
        self.notes.configure(text=self.tr("process_no_selection"))

    def start(self):
        if self.thread is not None or self.closing:
            return
        if not messagebox.askyesno(self.tr("process_title"),self.tr("process_consent"),parent=self.window):
            return
        self.clear()
        self.stop.clear()
        self.completion=None
        self.phase.configure(text=self.tr("process_loading"))
        self.start_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")

        def worker():
            error=None
            try:
                tracker=ProcessTracker()
                offset=0
                while not self.stop.is_set():
                    snap=windows_snapshot(self.stop,offset=offset)
                    offset=snap.next_offset
                    report=tracker.observe(snap)
                    if self.stop.is_set():
                        break
                    # Latest snapshot only; no unbounded history or UI backlog.
                    try:
                        self.pending.get_nowait()
                    except queue.Empty:
                        pass
                    self.pending.put_nowait(report)
                    if self.stop.wait(POLL_SECONDS):
                        break
            except ProcessMonitorError as exc:
                if str(exc)!="cancelled":
                    error=str(exc)
            except Exception:
                error="snapshot"
            finally:
                self.completion=error

        self.thread=threading.Thread(target=worker,daemon=True)
        self.thread.start()

    def request_stop(self):
        if self.thread is not None:
            self.stop.set()
            self.stop_btn.configure(state="disabled")
            self.phase.configure(text=self.tr("process_stopping"))
        # Never retain private process data after the user asks to stop.
        self.clear()

    def change_filter(self,_event=None):
        idx=self.filter_selector.current()
        if 0<=idx<len(self.filter_modes):
            self.filter_mode=self.filter_modes[idx]
        self.refresh_view()

    def change_order(self,key):
        self.order=key if key in ("pid","name") else "review"
        self.refresh_view()

    def refresh_view(self):
        if self.last_report is not None:
            self.render(self.last_report)

    def fresh(self):
        return (self.thread is not None and not self.stop.is_set() and self.thread.is_alive()
                and self.last_report is not None and 0<=time.monotonic()-self.last_report.observed_at<=MAX_CONTEXT_AGE)

    def selected_row(self):
        selection=self.tree.selection()
        if not selection:
            return None
        try:
            idx=int(selection[0])
            return self.rows[idx] if 0<=idx<len(self.rows) else None
        except (ValueError,IndexError):return None

    def scan_selected(self):
        row=self.selected_row()
        if not self.fresh() or row is None or row.limited or not row.process.path or not row.process.created:
            return
        if not messagebox.askyesno(self.tr("process_scan_image"),
                self.tr("process_scan_consent")+"\n\n"+safe_text(row.process.path),parent=self.window):
            return
        # The worker revalidates the captured PID/creation/path before it
        # opens a single file, and again after reading. No memory scan.
        if (not self.fresh() or not any(f.process==row.process and not f.limited for f in self.last_report.findings)
                or not self.app.start([row.process.path],process_image=row.process)):
            messagebox.showwarning(self.tr("process_scan_image"),self.tr("process_scan_busy"),parent=self.window)
        else:
            self.app.root.lift()

    def render(self,report):
        self.last_report=report
        selected=self.tree.selection()
        previous=None
        if selected:
            try:
                old=self.rows[int(selected[0])]
                if old.process.created is not None:
                    previous=(old.process.pid,old.process.created)
            except (ValueError,IndexError):
                pass
        self.rows=select_findings(report,self.query.get(),self.filter_mode,self.order)
        self.tree.delete(*self.tree.get_children())
        chosen=None
        for i,row in enumerate(self.rows):
            process=row.process
            state="process_review" if row.signals else "process_limited" if row.limited else "process_no_signal"
            observation="process_new" if row.newly_observed else "process_observed"
            self.tree.insert("","end",iid=str(i),values=(process.pid,safe_text(process.name),self.tr(state),self.tr(observation)),
                             tags=("review",) if row.signals else ())
            if previous is not None and (process.pid,process.created)==previous:
                chosen=str(i)
        if chosen is not None:
            self.tree.selection_set(chosen)
        self.detail()
        self.history.delete(*self.history.get_children())
        now=time.monotonic()
        for i,event in enumerate(report.events):
            hints="; ".join(self.tr("process_event_"+v) for v in event.signals)
            self.history.insert("","end",iid=str(i),values=(self.tr("process_age").format(seconds=max(0,int(now-event.observed_at))),event.pid,safe_text(event.name),hints))
        text=self.tr("process_counts").format(observed=report.observed,flagged=report.flagged,limited=report.limited)
        if report.truncated:
            text+=" · "+self.tr("process_truncated")
        if report.query_limited:
            text+=" · "+self.tr("process_budget")
        text+=" · "+self.tr("process_visible_count").format(count=len(self.rows))
        self.coverage.configure(text=text)
        self.phase.configure(text=self.tr("process_active" if self.fresh() else "process_stale"))

    def remote_context(self,message_result):
        return (self.thread is not None and not self.stop.is_set()
                and self.thread.is_alive()
                and remote_message_warning(message_result,self.last_report))

    def detail(self,_event=None):
        row=self.selected_row()
        available=(row is not None and not row.limited and row.process.path and row.process.created and self.fresh())
        self.scan_btn.configure(state="normal" if available else "disabled")
        if row is None:
            self.notes.configure(text=self.tr("process_no_selection"))
            return
        path=safe_text(row.process.path) if row.process.path else self.tr("process_path_unavailable")
        signals="; ".join(self.tr("process_signal_"+code) for code in row.signals) or self.tr("process_no_signal")
        if row.limited:
            signals+="; "+self.tr("process_limited_detail")
        self.notes.configure(text=path+"\n"+signals+"\n"+self.tr("process_caveat"))

    def poll(self):
        try:
            report=self.pending.get_nowait()
        except queue.Empty:
            report=None
        if report is not None and not self.stop.is_set():
            self.render(report)
        if self.thread is not None and not self.stop.is_set() and self.last_report is not None and not self.fresh():
            self.phase.configure(text=self.tr("process_stale"))
            self.scan_btn.configure(state="disabled")
        if self.thread is not None and not self.thread.is_alive():
            self.thread=None
            self.clear()
            key="process_error_"+self.completion if self.completion in ("snapshot","unsupported") else "process_off"
            self.phase.configure(text=self.tr(key))
            self.start_btn.configure(state="normal" if not self.closing else "disabled")
            self.stop_btn.configure(state="disabled")
        if self.closing and self.thread is None:
            self.window.destroy()
            self.app.process_window=None
            return
        self.window.after(150,self.poll)

    def close(self):
        self.closing=True
        self.start_btn.configure(state="disabled")
        self.request_stop()
