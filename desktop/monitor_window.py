"""Read-only local folder monitor UI; no background service or persistent history."""
from __future__ import annotations
import queue
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from .safe_text import safe_text
from .evidence_text import evidence_text
from shared.monitor import FolderMonitor, MonitorError
from shared.scanner import StopScan


class MonitorWindow:
    def __init__(self, app):
        self.app = app
        self.tr = app.tr
        self.stop = threading.Event()
        self.pending = queue.Queue(maxsize=128)
        self.thread = None
        self.closing = False
        self.total = self.alerts = self.incomplete = 0
        self.folder = None
        self.recent = []
        self.window = tk.Toplevel(app.root)
        self.window.title(self.tr("monitor_title"))
        self.window.geometry("850x600")
        self.window.minsize(630, 460)
        self.window.protocol("WM_DELETE_WINDOW", self.close)
        panel = ttk.Frame(self.window, padding=16)
        panel.pack(fill="both", expand=True)
        ttk.Label(panel, text=self.tr("monitor_title"), style="Title.TLabel").pack(anchor="w")
        ttk.Label(panel, text=self.tr("monitor_notice"), wraplength=650,
                  justify="left", style="Notice.TLabel").pack(fill="x", pady=8)
        engine = "ClamAV" if app.clam else self.tr("monitor_hash_only")
        engine += " · " + (self.tr("yara_active").format(digest=app.yara.sha256[:12]) if app.yara else self.tr("yara_inactive"))
        ttk.Label(panel, text=engine + f" · SHA-256: {len(app.hashes)}").pack(anchor="w")
        from .feed_dialog import status_text
        self.feed_label=ttk.Label(panel,text=status_text(self.tr,app.feed),wraplength=650)
        self.feed_label.pack(anchor="w")
        self.path_label = ttk.Label(panel, text=self.tr("monitor_no_folder"), wraplength=650)
        self.path_label.pack(anchor="w", pady=8)
        bar = ttk.Frame(panel)
        bar.pack(fill="x")
        self.choose_btn = ttk.Button(bar, text=self.tr("monitor_choose"), command=self.choose)
        self.choose_btn.pack(side="left", padx=(0,6))
        self.start_btn = ttk.Button(bar, text=self.tr("monitor_start"), command=self.start, state="disabled")
        self.start_btn.pack(side="left", padx=(0,6))
        self.stop_btn = ttk.Button(bar, text=self.tr("monitor_stop"), command=self.request_stop, state="disabled")
        self.stop_btn.pack(side="left")
        self.phase = ttk.Label(panel, text=self.tr("monitor_off"), style="Sub.TLabel")
        self.phase.pack(anchor="w", pady=(8,0))
        self.coverage = ttk.Label(panel, text="", wraplength=650)
        self.coverage.pack(anchor="w")
        self.counts = ttk.Label(panel, text="", wraplength=650, style="Sub.TLabel")
        self.counts.pack(anchor="w", pady=(0,8))
        table = ttk.Frame(panel)
        table.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(table, columns=("state","path"), show="headings", selectmode="browse")
        self.tree.heading("state", text=self.tr("state"))
        self.tree.heading("path", text=self.tr("path"))
        self.tree.column("state", width=205, minwidth=140, stretch=False)
        self.tree.column("path", width=480, minwidth=200)
        scroll = ttk.Scrollbar(table, orient="vertical", command=self.tree.yview)
        scroll.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.detail)
        self.notes = ttk.Label(panel, text=self.tr("monitor_history"), wraplength=650, justify="left")
        self.notes.pack(fill="x", pady=8)
        self.window.after(100,self.poll)

    def choose(self):
        if self.thread is not None:
            return
        path = filedialog.askdirectory(parent=self.window, mustexist=True)
        if path:
            self.folder = Path(path)
            self.total = self.alerts = self.incomplete = 0
            self.recent.clear()
            self.tree.delete(*self.tree.get_children())
            self.coverage.configure(text="")
            self.counts.configure(text="")
            self.phase.configure(text=self.tr("monitor_off"))
            self.notes.configure(text=self.tr("monitor_history"))
            self.path_label.configure(text=safe_text(path))
            self.start_btn.configure(state="normal")

    def start(self):
        if self.thread is not None or not self.folder:
            return
        if not messagebox.askyesno(self.tr("monitor_title"), self.tr("monitor_confirm") + "\n\n" + safe_text(self.folder),
                                   parent=self.window):
            return
        self.total = self.alerts = self.incomplete = 0
        self.recent.clear()
        self.tree.delete(*self.tree.get_children())
        self.coverage.configure(text="")
        self.counts.configure(text="")
        self.notes.configure(text=self.tr("monitor_history"))
        self.stop.clear()
        self.phase.configure(text=self.tr("monitor_initial"))
        self.choose_btn.configure(state="disabled")
        self.start_btn.configure(state="disabled")
        self.stop_btn.configure(state="normal")
        # Freeze settings at explicit start. Experimental AI only if chosen earlier.
        hashes = dict(self.app.hashes)
        clam = self.app.clam
        yara = self.app.yara
        from .feed_dialog import status_text
        self.app.feed = self.app.feed_store.load()
        feed = self.app.feed
        self.feed_label.configure(text=status_text(self.tr,feed))
        ai = self.app.ai_enabled.get()
        folder = self.folder
        def emit(kind, value):
            while not self.stop.is_set():
                try:
                    self.pending.put((kind,value),timeout=.1)
                    return
                except queue.Full:
                    continue
            raise StopScan()
        def worker():
            error = None
            try:
                from shared.ai import demo_model
                monitor = FolderMonitor(folder,hashes=hashes,clam=clam,
                                        ai_model=demo_model() if ai else None,stop=self.stop,yara=yara,signed_feed=feed)
                monitor.run(emit)
            except StopScan:
                pass
            except MonitorError as exc:
                error = str(exc)
            except Exception:
                error = "unexpected"
            finally:
                # A separate completion field avoids deadlock on a full result queue.
                self.completion = error
        self.completion = None
        self.thread = threading.Thread(target=worker,daemon=True)
        self.thread.start()

    def request_stop(self):
        if self.thread:
            self.stop.set()
            self.stop_btn.configure(state="disabled")
            self.phase.configure(text=self.tr("monitor_stopping"))

    def render_result(self,r):
        self.total += 1
        if r.state in ("detected","review","test"):
            self.alerts += 1
        if r.state in ("incomplete","skipped","unknown","cancelled"):
            self.incomplete += 1
        self.recent.append(r)
        self.tree.insert("","end",iid=str(self.total),values=(self.tr(r.state),safe_text(r.path)))
        if len(self.recent)>250:
            self.recent.pop(0)
            self.tree.delete(str(self.total-250))
        self.counts.configure(text=self.tr("monitor_counts").format(total=self.total,alerts=self.alerts,incomplete=self.incomplete))

    def detail(self,_event=None):
        selected=self.tree.selection()
        if not selected:
            self.notes.configure(text=self.tr("monitor_history"))
            return
        i=int(selected[0])-(self.total-len(self.recent)+1)
        if 0<=i<len(self.recent):
            r=self.recent[i]
            body="; ".join(evidence_text(self.tr,e) for e in r.evidence)
            self.notes.configure(text=f"SHA-256: {r.sha256 or '—'}\n{body}\n{self.tr('monitor_history')}")

    def poll(self):
        from .feed_dialog import status_text
        self.feed_label.configure(text=status_text(self.tr,self.app.feed))
        for _ in range(100):
            try:kind,value=self.pending.get_nowait()
            except queue.Empty:break
            if kind=="progress" and not self.stop.is_set():
                self.phase.configure(text=self.tr("monitor_active"))
                self.coverage.configure(text=self.tr("monitor_progress").format(
                    files=value.observed,pending=value.pending,waiting=value.stabilizing,omitted=value.omitted,retrying=value.retrying))
            elif kind=="result":
                self.render_result(value)
        if self.thread is not None and not self.thread.is_alive() and self.pending.empty():
            self.thread = None
            error=self.completion
            self.phase.configure(text=self.tr("monitor_error_"+error) if error else self.tr("monitor_off"))
            self.coverage.configure(text=self.tr("monitor_not_current"))
            self.choose_btn.configure(state="normal")
            self.start_btn.configure(state="normal" if self.folder else "disabled")
            self.stop_btn.configure(state="disabled")
        if self.closing and self.thread is None:
            self.window.destroy()
            self.app.monitor_window = None
            return
        self.window.after(100,self.poll)

    def close(self):
        self.closing=True
        self.choose_btn.configure(state="disabled")
        self.start_btn.configure(state="disabled")
        self.request_stop()
