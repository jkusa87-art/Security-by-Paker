"""AI Security by Paker desktop alpha. GPL-3.0-only."""
from __future__ import annotations
import json
import locale
import os
from pathlib import Path
import queue
import threading
import time
import subprocess
import sys
import webbrowser
from shared.brand import SITE,CATALOG,feedback_url,resolve_language
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk, filedialog, messagebox, simpledialog
from shared.worker_launch import frozen,vault_command,child_environment
from shared.ai import demo_model
from shared.cert_feed import inspect_with_cert, inspect_message_with_cert, SOURCE as CERT_SOURCE
from shared.feed_update import update_feed, base_url
from .cert_session import CertSession
from .auto_setup import SetupOptions, provision_clam
from shared.starter_rules import RULES as STARTER_RULES
from shared.apk import inspect_apk
from shared.scanner import SkipFile, StopScan
from shared.process_monitor import scan_observed_image
from shared.passwords import generate_password
from shared.scanner import Evidence, Result, VERSION, ClamAV, SkipFile, local_hashes, scan_paths, report, summarize
from .i18n import LANGUAGES, STRINGS
from .senior_window import SeniorWindow
from .monitor_window import MonitorWindow
from .process_window import ProcessWindow
from .scam_dialog import ScamInputDialog, ScamResultDialog
from .safe_text import safe_text
from .evidence_text import evidence_text
from .scan_status import scan_status_text
from .appearance import (palette, dashboard_metrics, dashboard_status, metric_text,
                         SidebarPages, draw_icon, blend, RoundedCard, ControlArt,
                         primary_work_area, fitted_window)
from .ui_copy import UI_STRINGS
from shared.clam_database import database_status
from shared.clam_worker import managed_database
from shared.clam_update import update_database, UpdateResult, MANUAL_INTERVAL, AUTO_INTERVAL, FAILURE_INTERVAL
from datetime import datetime, timezone
from shared.yara_adapter import YaraEngine,YaraError
from shared.feeds import FeedStore, default_store_path
from .feed_dialog import choose_import, import_selected, status_text
from .isolation_dialog import create_dialog, recover_dialog, verify_dialog
from shared.isolation import eligible


def settings_path():
    root = Path(os.environ.get("APPDATA", Path.home() / ".config"))
    return root / "Security-by-Paker" / "preferences.json"


def preferences():
    try:
        p = settings_path()
        if p.stat().st_size <= 8192:
            data = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except (OSError, ValueError):
        pass
    return {}


def system_language():
    return (locale.getlocale()[0] or "en").split("_")[0]



class App:
    def __init__(self, root, *, automatic_setup=True):
        self.root = root
        self.pref = preferences()
        self.auto_options = SetupOptions.from_preferences(self.pref)
        self.automatic_setup = automatic_setup
        self.starter_yara_failed = False
        self.lang = self.pref.get("language", "auto")
        self.theme = self.pref.get("theme", "system")
        if self.lang not in (*LANGUAGES, "auto"):
            self.lang = "auto"
        if self.theme not in ("system", "light", "dark"):
            self.theme = "system"
        self.root.title(f"AI Security by Paker · {VERSION}")
        width,height,x,y,min_width,min_height=fitted_window(primary_work_area(self.root))
        self.root.minsize(min_width,min_height)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.style = ttk.Style(root)
        self.style.theme_use("clam")
        self.art=ControlArt(root,self.style)
        self.hashes = {}
        self.clam = None
        self.clam_update_stop = None
        self.clam_update_state = "off"
        self.clam_update_exit=None
        self.clam_update_diagnostic=None
        self.clam_auto = tk.BooleanVar(value=False)
        self.clam_manual_after = 0.0
        self.clam_auto_after = 0.0
        self.clam_connecting = False
        self.yara = None
        self.yara_busy = False
        self.feed_store = FeedStore(default_store_path())
        self.feed = self.feed_store.load()
        self.feed_busy = False
        self.feed_network_stop = None
        self.cert = CertSession()
        self.closing = False
        self.ai_enabled = tk.BooleanVar(value=False)
        self.results = []
        self.scan_summary = None
        self.scan_file_limit_reached = False
        self.pending = queue.Queue(maxsize=256)
        self.stop = threading.Event()
        self.running = False
        self.monitor_window = None
        self.process_window = None
        self.isolation_busy = False
        self.phase = "ready"
        self.widgets = {}
        self.copy_labels = {}
        self.scroll_canvases = []
        self.responsive_cards = []
        self.status_dots = {}
        self._dot_states = {}
        self._last_scan_width = None
        self._dashboard_layout = None
        self._results_visible = None
        self._execution_visible = None
        self._progress_visible = None
        self._shield_state = None
        self._last_dark = None
        self._last_status_tick = 0.0
        self.build()
        self.refresh()
        self.root.after(100, self.poll)
        self.root.after(1500, self.theme_poll)
        self.root.after(1000, self.cert_tick)
        self.root.after(30000,self.clam_update_tick)
        if self.automatic_setup:self.root.after_idle(self.initial_protection)

    def tr(self, key):
        lang = resolve_language(self.lang,system_language())
        return STRINGS.get(lang, STRINGS["en"]).get(key, UI_STRINGS[lang].get(key, STRINGS["en"].get(key, key)))

    def store(self):
        try:
            p = settings_path()
            p.parent.mkdir(parents=True, exist_ok=True)
            tmp = p.with_suffix(".tmp")
            tmp.write_text(json.dumps({"language": self.lang, "theme": self.theme,
                                           "auto_protection_v1": self.auto_options.as_preferences()}), encoding="utf-8")
            tmp.replace(p)
        except OSError:
            # A failed preference write must not fabricate a saved choice.
            pass

    def button(self, parent, key, command, style="TButton"):
        b = ttk.Button(parent, command=command, style=style)
        self.widgets[key] = b
        return b

    def copy_label(self, parent, key, *, style="TLabel", **options):
        label=ttk.Label(parent,style=style,**options)
        self.copy_labels.setdefault(key,[]).append(label)
        return label

    def section_header(self, parent, title, caption):
        self.copy_label(parent,title,style="Section.TLabel").pack(anchor="w",pady=(0,2))
        self.copy_label(parent,caption,style="Sub.TLabel",wraplength=700).pack(anchor="w",pady=(0,12))

    def card_grid(self, parent):
        # Cards stack on narrower windows; scrollbar and wheel remain available.
        viewport=ttk.Frame(parent)
        viewport.pack(fill="both",expand=True)
        canvas=tk.Canvas(viewport,highlightthickness=0,bd=0)
        scrollbar=ttk.Scrollbar(viewport,orient="vertical",command=canvas.yview)
        scrollbar.pack(side="right",fill="y")
        canvas.pack(side="left",fill="both",expand=True)
        canvas.configure(yscrollcommand=scrollbar.set)
        grid=ttk.Frame(canvas)
        window=canvas.create_window(0,0,anchor="nw",window=grid)
        cards=[]
        self.responsive_cards.append((grid,cards))
        last_width=None
        def resize(event):
            nonlocal last_width
            if event.width==last_width:return
            last_width=event.width
            canvas.itemconfigure(window,width=event.width)
            columns=2 if event.width>=660 else 1
            for c in range(2):
                grid.columnconfigure(c,weight=int(c<columns),uniform="cards" if c<columns else "")
            for i,card in enumerate(cards):
                card.grid_configure(row=i//columns,column=i%columns,padx=(0,8) if columns==2 and i%2==0 else (8,0) if columns==2 else 0)
                wrap=max(200,(event.width-16*(columns-1))//columns-36)
                for widget in card.winfo_children():
                    if isinstance(widget,ttk.Label) and int(widget.cget("wraplength") or 0) not in (0,wrap):
                        widget.configure(wraplength=wrap)
        canvas.bind("<Configure>",resize)
        grid.bind("<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        def wheel(event):
            canvas.yview_scroll(-1 if event.num==4 or event.delta>0 else 1,"units")
            return "break"
        # Bind only within each scrollable panel, not globally in other windows.
        grid._scroll_wheel=wheel
        self.scroll_canvases.append(canvas)
        return grid

    def card(self, grid, row, column, title):
        card=RoundedCard(grid,padding=(16,14))
        card.grid(row=row,column=column,sticky="nsew",padx=(0,8) if column==0 else (8,0),pady=(0,16))
        next(cards for parent,cards in self.responsive_cards if parent is grid).append(card)
        if title:
            self.copy_label(card,title,style="CardTitle.TLabel",wraplength=330).pack(anchor="w",pady=(0,10))
        return card

    def card_button(self, parent, key, command, style="CardButton.TButton"):
        self.button(parent,key,command,style).pack(anchor="w",pady=(0,6))

    def action_pair(self,parent,first,second):
        row=ttk.Frame(parent,style="Surface.TFrame")
        row.pack(fill="x",pady=(0,6))
        a=self.button(row,*first)
        b=self.button(row,*second)
        a.grid(row=0,column=0,sticky="ew",pady=(0,4))
        b.grid(row=1,column=0,sticky="ew")
        row.columnconfigure(0,weight=1)
        layout=None
        def fit(event=None):
            nonlocal layout
            width=event.width if event else row.winfo_width()
            wide=width>=a.winfo_reqwidth()+b.winfo_reqwidth()+6
            if wide==layout:return
            layout=wide
            row.columnconfigure(1,weight=int(wide))
            a.grid_configure(padx=(0,3) if wide else 0,pady=0 if wide else (0,4))
            b.grid_configure(row=0 if wide else 1,column=1 if wide else 0,padx=(3,0) if wide else 0)
        row.bind("<Configure>",fit)
        return row

    def status_line(self,parent,key):
        row=ttk.Frame(parent,style="Surface.TFrame")
        row.pack(fill="x",pady=(0,8))
        dot=tk.Canvas(row,width=12,height=12,highlightthickness=0,bd=0)
        dot.pack(side="left",anchor="n",padx=(0,7),pady=4)
        label=ttk.Label(row,style="CardMuted.TLabel",wraplength=275)
        label.pack(side="left",anchor="w",fill="x",expand=True)
        self.status_dots[key]=dot
        def adjust(event):
            width=max(120,event.width-22)
            if int(label.cget("wraplength") or 0)!=width:label.configure(wraplength=width)
        row.bind("<Configure>",adjust)
        return label

    def paint_dot(self,key,active,warning=False):
        p=palette(self.dark())
        state=(p,active,warning)
        if self._dot_states.get(key)==state:return
        self._dot_states[key]=state
        dot=self.status_dots[key]
        dot.configure(bg=p.card)
        dot.delete("all")
        dot.create_oval(2,2,10,10,fill=p.review if warning else p.success if active else p.edge,outline="")

    def build(self):
        frame=ttk.Frame(self.root,padding=6)
        frame.pack(fill="both",expand=True)
        sidebar=ttk.Frame(frame,style="Sidebar.TFrame",width=236,padding=(12,16))
        sidebar.pack(side="left",fill="y")
        sidebar.pack_propagate(False)
        identity=ttk.Frame(sidebar,style="Surface.TFrame")
        identity.pack(fill="x",pady=(0,20))
        self._brand_image=tk.PhotoImage(file=str(Path(__file__).resolve().parents[1]/"shared/assets/security-48.png"))
        self.root.iconphoto(True,self._brand_image)
        ttk.Label(identity,image=self._brand_image,style="CardTitle.TLabel").pack(side="left",padx=(0,8))
        self.brand_title=ttk.Label(identity,style="Brand.TLabel",wraplength=142)
        self.brand_title.pack(side="left",anchor="w",fill="x",expand=True)
        ttk.Separator(sidebar).pack(fill="x",pady=(0,12))
        navigation=ttk.Frame(sidebar,style="Surface.TFrame")
        # Footer takes precedence over spare vertical navigation space.
        footer=ttk.Frame(sidebar,style="Surface.TFrame")
        self.sidebar_footer=footer
        footer.pack(side="bottom",fill="x")
        navigation.pack(fill="x")
        ttk.Separator(footer).pack(fill="x",pady=(0,12))
        ttk.Label(footer,text=f"v{VERSION}",style="SideMuted.TLabel").pack(anchor="w")
        ttk.Button(footer,text="PakerSoft.com",style="Link.TButton",command=lambda:webbrowser.open(CATALOG)).pack(anchor="w",pady=4)
        ttk.Label(footer,text="GPL-3.0",style="SideMuted.TLabel").pack(anchor="w")

        main=ttk.Frame(frame,padding=(20,12,16,12))
        main.pack(side="left",fill="both",expand=True)
        head=ttk.Frame(main)
        head.pack(fill="x",pady=(0,10))
        self.toolbar_theme=ttk.Button(head,text="◐",style="Header.TButton",command=self.cycle_theme)
        self.toolbar_theme.pack(side="right",padx=(8,0))
        self.toolbar_lang=ttk.Button(head,text="EN ▾",style="Header.TButton",command=self.language_popup,width=6)
        self.toolbar_lang.pack(side="right")
        self.subtitle=ttk.Label(head,style="Sub.TLabel")
        self.subtitle.pack(side="left",fill="x",expand=True)
        def resize_head(e):
            width=max(100,e.width-190)
            if int(self.subtitle.cget("wraplength") or 0)!=width:self.subtitle.configure(wraplength=width)
        head.bind("<Configure>",resize_head)
        self.warning=ttk.Label(main,style="Notice.TLabel",wraplength=800,justify="left")
        self.warning.pack(fill="x",pady=(0,12))
        def resize_notice(event):
            # Measure the label itself, not the padded parent. Leave room for
            # both horizontal insets and the native border at high DPI.
            width=max(100,event.width-32)
            if int(self.warning.cget("wraplength") or 0)!=width:
                self.warning.configure(wraplength=width)
        self.warning.bind("<Configure>",resize_notice)
        self.tabs=SidebarPages(main,navigation,self.art)
        self.tabs.pack(fill="both",expand=True)
        self.scan_tab=ttk.Frame(self.tabs)
        self.engines_tab=ttk.Frame(self.tabs)
        self.protection_tab=ttk.Frame(self.tabs)
        self.settings_tab=ttk.Frame(self.tabs)
        for tab in (self.scan_tab,self.engines_tab,self.protection_tab,self.settings_tab):
            self.tabs.add(tab)

        self.hero=RoundedCard(self.scan_tab,padding=(16,14))
        self.hero.pack(fill="x",pady=(0,16))
        identity=ttk.Frame(self.hero,style="Surface.TFrame")
        self.hero_identity=identity
        self.hero_shield=tk.Canvas(identity,width=64,height=64,bd=0,highlightthickness=0)
        self.hero_shield.pack(side="left",padx=(0,12),anchor="n")
        hero_text=ttk.Frame(identity,style="Surface.TFrame")
        hero_text.pack(side="left",fill="both",expand=True)
        self.hero_title=ttk.Label(hero_text,style="CardSection.TLabel",wraplength=280,justify="left")
        self.hero_title.pack(anchor="w",fill="x")
        self.hero_caption=self.copy_label(hero_text,"ui_local",style="CardMuted.TLabel",wraplength=280,justify="left")
        self.hero_caption.pack(anchor="w",fill="x",pady=(4,0))
        self.hero_actions=tools=ttk.Frame(self.hero,style="Surface.TFrame")
        self.button(tools,"files",self.files,"Accent.TButton").grid(row=0,column=0,columnspan=2,sticky="ew",pady=(0,8))
        self.button(tools,"folder",self.folder,"CardButton.TButton").grid(row=1,column=0,sticky="ew",padx=(0,4))
        self.button(tools,"url_check",self.check_url,"CardButton.TButton").grid(row=1,column=1,sticky="ew",padx=(4,0))
        self.button(tools,"cancel",self.cancel,"CardButton.TButton").grid(row=2,column=0,columnspan=2,sticky="ew",pady=(8,0))
        self.widgets["cancel"].grid_remove()
        for c in range(2):tools.columnconfigure(c,weight=1)
        self.hero.columnconfigure(0,weight=1)
        self.hero_identity.grid(row=0,column=0,sticky="ew")
        self.hero_actions.grid(row=1,column=0,sticky="ew",pady=(12,0))

        metrics=ttk.Frame(self.scan_tab)
        self.metrics=metrics
        metrics.pack(fill="x",pady=(0,16))
        self.metric_values=[]
        self.metric_labels=[]
        for i,(key,tone) in enumerate(zip(("ui_scanned","dash_detected","dash_review","dash_limited"),("Metric","Detection","Review","Metric"))):
            metrics.columnconfigure(i,weight=1,uniform="metrics")
            tile=RoundedCard(metrics,padding=(12,10))
            tile.grid(row=0,column=i,sticky="nsew",padx=(0,8) if i==0 else (8,0) if i==3 else (8,8))
            label=self.copy_label(tile,key,style="CardMuted.TLabel",wraplength=130)
            label.pack(anchor="w",fill="x")
            self.metric_labels.append(label)
            value=ttk.Label(tile,text="0",style=tone+".TLabel")
            value.pack(side="bottom",anchor="w",pady=(5,0))
            self.metric_values.append(value)

        self.status=ttk.Label(self.scan_tab,style="Status.TLabel",wraplength=850,justify="left")
        self.progress=ttk.Progressbar(self.scan_tab,mode="determinate",value=0)

        self.results_card=RoundedCard(self.scan_tab,padding=(14,12))
        self.results_card.pack(fill="x",pady=(0,4))
        table_header=ttk.Frame(self.results_card,style="Surface.TFrame")
        table_header.pack(fill="x",pady=(0,8))
        self.results_icon=tk.Canvas(table_header,width=24,height=24,highlightthickness=0,bd=0)
        self.results_icon.pack(side="left",padx=(0,6))
        self.copy_label(table_header,"dash_results",style="CardTitle.TLabel").pack(side="left")
        self.button(table_header,"export",self.export,"CardButton.TButton").pack(side="right")
        self.empty_label=self.copy_label(self.results_card,"dash_empty",style="CardMuted.TLabel",wraplength=500,justify="left")
        self.empty_label.pack(anchor="w",fill="x")
        self.results_body=ttk.Frame(self.results_card,style="Surface.TFrame")
        details_frame=ttk.Frame(self.results_body,style="Surface.TFrame",padding=(10,0,0,0))
        details_frame.pack(side="right",fill="y")
        self.detail_label=ttk.Label(details_frame,style="CardTitle.TLabel")
        self.detail_label.pack(anchor="w",pady=(0,4))
        detail_body=ttk.Frame(details_frame,style="Surface.TFrame")
        detail_body.pack(fill="both",expand=True)
        self.details=tk.Text(detail_body,height=3,width=20,wrap="word",relief="flat",padx=6,pady=4,font=("Segoe UI",10))
        detail_scroll=ttk.Scrollbar(detail_body,orient="vertical",command=self.details.yview)
        self.details.configure(state="disabled",yscrollcommand=detail_scroll.set)
        detail_scroll.pack(side="right",fill="y")
        self.details.pack(side="left",fill="both",expand=True)
        tframe=ttk.Frame(self.results_body,style="Surface.TFrame")
        tframe.pack(side="left",fill="both",expand=True)
        self.tree=ttk.Treeview(tframe,columns=("state","path","size"),show="headings",selectmode="browse",height=3)
        self.tree.column("state",width=150,minwidth=108,stretch=False)
        self.tree.column("path",width=250,minwidth=120)
        self.tree.column("size",width=82,minwidth=76,anchor="e",stretch=False)
        v=ttk.Scrollbar(tframe,orient="vertical",command=self.tree.yview)
        h=ttk.Scrollbar(tframe,orient="horizontal",command=self.tree.xview)
        self.tree.configure(yscrollcommand=v.set,xscrollcommand=h.set)
        h.pack(side="bottom",fill="x")
        v.pack(side="right",fill="y")
        self.tree.pack(fill="both",expand=True)
        self.tree.bind("<<TreeviewSelect>>",self.show_detail)
        self.tree.bind("<Configure>",self.resize_tree_columns)
        self.scan_tab.bind("<Configure>",self.resize_scan_status)

        # Engines: grouped cards instead of one long toolbar.
        self.section_header(self.engines_tab,"dash_engines","dash_engines_caption")
        engines=self.card_grid(self.engines_tab)
        clam=self.card(engines,0,0,None)
        ttk.Label(clam,text="ClamAV",style="CardTitle.TLabel").pack(anchor="w",pady=(0,8))
        self.engine_label=self.status_line(clam,"clam")
        self.clam_label=ttk.Label(clam,style="CardMuted.TLabel",wraplength=360)
        self.clam_label.pack(anchor="w",pady=(0,6))
        self.clam_connect_row=self.action_pair(clam,("engine",self.connect_clam,"Accent.TButton"),
                                                ("clam_disconnect",self.disconnect_clam,"CardButton.TButton"))
        self.card_button(clam,"clam_recheck",self.recheck_clam,"CardButton.TButton")
        self.action_pair(clam,("clam_update",self.request_clam_update,"CardButton.TButton"),
                              ("clam_update_cancel",self.cancel_clam_update,"CardButton.TButton"))
        self.clam_auto_toggle=ttk.Checkbutton(clam,variable=self.clam_auto,command=self.toggle_clam_auto,style="Card.TCheckbutton",image=self.art.toggle_spec(),compound="left")
        self.clam_auto_toggle.pack(anchor="w",pady=(0,4))
        self.clam_update_label=ttk.Label(clam,style="CardMuted.TLabel",wraplength=360)
        self.clam_update_label.pack(anchor="w")
        self.card_button(clam,"auto_enable",self.toggle_auto_setup,"Accent.TButton")
        self.card_button(clam,"auto_retry",self.retry_auto_setup,"CardButton.TButton")
        hashes=self.card(engines,0,1,"dash_hashes")
        self.yara_label=self.status_line(hashes,"yara")
        self.card_button(hashes,"hashes",self.import_hashes,"CardButton.TButton")
        self.card_button(hashes,"yara_load",self.load_yara,"CardButton.TButton")
        self.card_button(hashes,"yara_starter_enable",self.enable_starter_yara,"CardButton.TButton")
        self.card_button(hashes,"yara_off",self.unload_yara,"CardButton.TButton")
        self.ai_toggle=ttk.Checkbutton(hashes,variable=self.ai_enabled,command=self.toggle_ai,style="Card.TCheckbutton",image=self.art.toggle_spec(),compound="left")
        self.ai_toggle.pack(anchor="w")
        self.ai_note=ttk.Label(hashes,style="CardMuted.TLabel",wraplength=350)
        self.ai_note.pack(anchor="w",pady=(4,0))
        feed=self.card(engines,1,0,"dash_feed")
        self.feed_label=self.status_line(feed,"feed")
        self.card_button(feed,"feed_import",self.load_feed,"CardButton.TButton")
        self.card_button(feed,"feed_update",self.update_remote_feed,"CardButton.TButton")
        self.card_button(feed,"feed_cancel",self.cancel_feed_update,"CardButton.TButton")
        cert=self.card(engines,1,1,"dash_local_url")
        self.cert_label=self.status_line(cert,"cert")
        self.cert_toggle_var=tk.BooleanVar(value=self.cert.enabled)
        self.widgets["cert_toggle"]=ttk.Checkbutton(cert,variable=self.cert_toggle_var,command=self.toggle_cert,style="Card.TCheckbutton",image=self.art.toggle_spec(),compound="left")
        self.widgets["cert_toggle"].pack(anchor="w",pady=(4,0))

        # Protection tools remain explicit, consent-driven local operations.
        self.section_header(self.protection_tab,"dash_tools","dash_tools_caption")
        protection=self.card_grid(self.protection_tab)
        scam=self.card(protection,0,0,"module_scam")
        self.card_button(scam,"scam_check",self.check_scam,"Accent.TButton")
        self.card_button(scam,"family_senior",lambda:SeniorWindow(self.root,self.tr),"CardButton.TButton")
        passwords=self.card(protection,0,1,"dash_passwords")
        self.card_button(passwords,"password_generate",self.password_dialog,"CardButton.TButton")
        self.card_button(passwords,"vault_preview",self.launch_vault,"CardButton.TButton")
        monitor=self.card(protection,1,0,"dash_monitor")
        self.card_button(monitor,"apk_check",self.apk_dialog,"CardButton.TButton")
        self.card_button(monitor,"monitor_title",self.open_monitor,"CardButton.TButton")
        self.card_button(monitor,"process_title",self.open_process_monitor,"CardButton.TButton")
        isolation=self.card(protection,1,1,"dash_isolation")
        self.card_button(isolation,"isolation_create",self.create_isolation,"CardButton.TButton")
        self.card_button(isolation,"isolation_verify",self.verify_isolation,"CardButton.TButton")
        self.card_button(isolation,"isolation_recover",self.recover_isolation,"CardButton.TButton")

        self.section_header(self.settings_tab,"settings","dash_settings_caption")
        settings_grid=RoundedCard(self.settings_tab,padding=(20,18))
        settings_grid.pack(anchor="n",fill="x",padx=16,pady=8)
        self.language_caption=ttk.Label(settings_grid,style="CardTitle.TLabel")
        self.language_caption.grid(row=0,column=0,sticky="w",padx=(0,16),pady=8)
        self.language_var=tk.StringVar()
        self.language=ttk.Combobox(settings_grid,textvariable=self.language_var,state="readonly",width=23)
        self.language.grid(row=0,column=1,sticky="ew",pady=8)
        self.language.bind("<<ComboboxSelected>>",self.change_language)
        self.theme_caption=ttk.Label(settings_grid,style="CardTitle.TLabel")
        self.theme_caption.grid(row=1,column=0,sticky="w",padx=(0,16),pady=8)
        self.theme_var=tk.StringVar()
        self.theme_select=ttk.Combobox(settings_grid,textvariable=self.theme_var,state="readonly",width=23)
        self.theme_select.grid(row=1,column=1,sticky="ew",pady=8)
        self.theme_select.bind("<<ComboboxSelected>>",self.change_theme)
        self.button(settings_grid,"about",self.about,"CardButton.TButton").grid(row=2,column=0,sticky="ew",padx=(0,10),pady=8)
        self.button(settings_grid,"settings_site",lambda:webbrowser.open(SITE),"CardButton.TButton").grid(row=2,column=1,sticky="ew",pady=8)
        settings_grid.columnconfigure(1,weight=1)

        self.button(settings_grid,"family_apps",lambda:webbrowser.open(CATALOG),"CardButton.TButton").grid(row=3,column=0,sticky="ew",padx=(0,10),pady=8)
        self.button(settings_grid,"feedback",self.open_feedback,"CardButton.TButton").grid(row=3,column=1,sticky="ew",pady=8)
        settings_grid.columnconfigure(0,weight=1)
        for parent,cards in self.responsive_cards:
            for card in cards:
                def bind_wheel(widget):
                    widget.bind("<MouseWheel>",parent._scroll_wheel,add="+")
                    widget.bind("<Button-4>",parent._scroll_wheel,add="+")
                    widget.bind("<Button-5>",parent._scroll_wheel,add="+")
                    for child in widget.winfo_children():bind_wheel(child)
                bind_wheel(card)

    def resize_tree_columns(self,event):
        width=max(0,event.width-5)
        state=max(108,min(180,int(width*.29)))
        size=max(76,min(102,int(width*.15)))
        path=max(120,width-state-size)
        for key,value in (("state",state),("size",size),("path",path)):
            if self.tree.column(key,"width")!=value:self.tree.column(key,width=value)

    def resize_scan_status(self,event=None):
        width=event.width if event is not None else self.scan_tab.winfo_width()
        if width<100:return
        if event is not None and width==self._last_scan_width:return
        self._last_scan_width=width
        def wrap_at(label,value):
            if int(label.cget("wraplength") or 0)!=value:label.configure(wraplength=value)
        wrap_at(self.status,max(180,width-12))
        wrap_at(self.empty_label,max(180,width-48))
        for label in self.metric_labels:
            wrap_at(label,max(74,(width-48)//4-26))
        # Allocate space using the actual localized button requests.
        action_width=self.hero_actions.winfo_reqwidth()
        wide=width>=max(646,action_width+294)
        if self._dashboard_layout!=wide:
            self._dashboard_layout=wide
            if wide:
                self.hero.columnconfigure(0,weight=1)
                self.hero.columnconfigure(1,weight=0)
                self.hero_actions.grid_configure(row=0,column=1,padx=(16,0),pady=0)
            else:
                self.hero.columnconfigure(1,weight=0)
                self.hero_actions.grid_configure(row=1,column=0,padx=0,pady=(12,0))
        wrap=max(155,width-action_width-146 if wide else width-122)
        wrap_at(self.hero_title,wrap)
        wrap_at(self.hero_caption,wrap)

    def update_dashboard(self):
        for label,value in zip(self.metric_values,dashboard_metrics(len(self.results),self.scan_summary,self.running)):
            if label.cget("text")!=metric_text(value):label.configure(text=metric_text(value))
        key,tone=dashboard_status(self.phase,self.running,self.results,self.scan_summary)
        if self.closing:
            key,tone="ui_closing","review"
        elif self.clam_update_stop is not None and self.clam_update_state=="engine_setup" and not self.running:
            key,tone="clam_update_engine_setup","review"
        if self.hero_title.cget("text")!=self.tr(key):self.hero_title.configure(text=self.tr(key))
        p=palette(self.dark())
        shield_state=(tone,p)
        if shield_state!=self._shield_state:
            self._shield_state=shield_state
            color=getattr(p,tone)
            self.hero_shield.configure(bg=p.card)
            draw_icon(self.hero_shield,"shield",color,p.card)
            self.hero_shield.scale("all",0,0,1.35,1.35)
            self.hero_shield.move("all",10,10)
            background=self.hero_shield.create_oval(1,1,63,63,fill=blend(p.card,color,.14),outline=blend(p.card,color,.30))
            self.hero_shield.tag_lower(background)
        visible=bool(self.results) or self.running or self.phase!="ready"
        if visible!=self._execution_visible:
            self._execution_visible=visible
            if visible:self.status.pack(before=self.results_card,fill="x",pady=(0,5))
            else:self.status.pack_forget()
        has_results=bool(self.results) or self.running
        if has_results!=self._results_visible:
            self._results_visible=has_results
            if has_results:
                self.hero.pack_configure(pady=(0,8))
                self.metrics.pack_configure(pady=(0,8))
                self.empty_label.pack_forget()
                self.results_card.pack_configure(fill="both",expand=True)
                self.results_body.pack(fill="both",expand=True)
                self.widgets["export"].pack(side="right")
            else:
                self.hero.pack_configure(pady=(0,16))
                self.metrics.pack_configure(pady=(0,16))
                self.results_body.pack_forget()
                self.results_card.pack_configure(fill="x",expand=False)
                self.widgets["export"].pack_forget()
                if not self.empty_label.winfo_manager():self.empty_label.pack(anchor="w",fill="x")
        if self.running!=self._progress_visible:
            self._progress_visible=self.running
            if self.running:
                self.progress.pack(before=self.results_card,fill="x",pady=(0,8))
                self.widgets["cancel"].grid()
            else:
                self.progress.pack_forget()
                self.widgets["cancel"].grid_remove()

    def show_settings(self):
        self.tabs.select(self.settings_tab)

    def cycle_theme(self):
        options=("system","light","dark")
        self.theme=options[(options.index(self.theme)+1)%3]
        self.theme_select.current(options.index(self.theme))
        self.store()
        self.apply_theme()

    def language_popup(self):
        if str(self.language.cget("state"))=="disabled":return
        menu=tk.Menu(self.root,tearoff=False)
        def select(code):
            self.lang=code
            self.store()
            self.refresh()
        menu.add_command(label=self.tr("system_language"),command=lambda:select("auto"))
        for code,label in LANGUAGES.items():
            menu.add_command(label=label,command=lambda c=code:select(c))
        try:menu.tk_popup(self.toolbar_lang.winfo_rootx(),self.toolbar_lang.winfo_rooty()+36)
        finally:menu.grab_release()

    def open_feedback(self):
        lang=resolve_language(self.lang,system_language())
        platform="Windows" if os.name=="nt" else "Linux"
        webbrowser.open(feedback_url(VERSION,platform,lang))

    def change_theme(self, _event):
        self.theme = ("system","light","dark")[self.theme_select.current()]
        self.store()
        self.apply_theme()

    def change_language(self, _event):
        self.lang = (["auto"]+list(LANGUAGES))[self.language.current()]
        self.store()
        self.refresh()

    def dark(self):
        if self.theme != "system":
            return self.theme == "dark"
        if os.name == "nt":
            try:
                import winreg
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as key:
                    return winreg.QueryValueEx(key,"AppsUseLightTheme")[0] == 0
            except OSError:
                pass
        return False

    def theme_poll(self):
        if self.theme == "system" and self.dark()!=self._last_dark:
            self.apply_theme()
        self.root.after(1500,self.theme_poll)

    def apply_theme(self):
        d=self.dark()
        self._last_dark=d
        p=palette(d)
        self.root.configure(bg=p.bg)
        self.art.apply(p)
        font=("Segoe UI",10)
        for tag in ("TFrame","TLabel"):
            self.style.configure(tag,background=p.bg,foreground=p.ink,font=font)
        self.style.configure("Title.TLabel",font=("Segoe UI",21,"bold"),foreground=p.ink)
        self.style.configure("Section.TLabel",font=("Segoe UI",17,"bold"),foreground=p.ink)
        self.style.configure("SectionSmall.TLabel",font=("Segoe UI",12,"bold"),foreground=p.ink)
        self.style.configure("Sub.TLabel",font=("Segoe UI",10),foreground=p.muted)
        self.style.configure("Status.TLabel",font=("Segoe UI",10),foreground=p.muted)
        self.style.configure("Footer.TLabel",font=("Segoe UI",9),foreground=p.muted)
        self.style.configure("Notice.TLabel",background=p.warm,foreground=p.notice,padding=(10,4),font=("Segoe UI",9))
        self.style.configure("Card.TFrame",background=p.card,bordercolor=p.line,
                             lightcolor=p.line,darkcolor=p.line,borderwidth=1,relief="solid")
        self.style.configure("Surface.TFrame",background=p.card,borderwidth=0)
        self.style.configure("Sidebar.TFrame",background=p.card,bordercolor=p.line,lightcolor=p.line,darkcolor=p.line,borderwidth=1,relief="solid")
        self.style.configure("RoundCard.TFrame",background=p.bg,borderwidth=0)
        self.style.configure("Brand.TLabel",background=p.card,foreground=p.ink,font=("Segoe UI",13,"bold"))
        self.style.configure("SideMuted.TLabel",background=p.card,foreground=p.muted,font=("Segoe UI",9))
        self.style.configure("Link.TButton",background=p.card,foreground=p.ink,font=("Segoe UI",9),padding=3,borderwidth=0)
        self.style.map("Link.TButton",foreground=[("active",p.notice)],background=[("active",p.warm)])
        self.style.configure("TSeparator",background=p.line)
        self.style.configure("CardTitle.TLabel",background=p.card,foreground=p.ink,font=("Segoe UI",12,"bold"))
        self.style.configure("CardSection.TLabel",background=p.card,foreground=p.ink,font=("Segoe UI",17,"bold"))
        self.style.configure("CardMuted.TLabel",background=p.card,foreground=p.muted,font=font)
        for name,fg in (("Metric",p.ink),("Detection",p.danger_text),("Review",p.review_text)):
            self.style.configure(name+".TLabel",background=p.card,foreground=fg,font=("Segoe UI",19,"bold"))
        for style,pad in (("TButton",(12,8)),("CardButton.TButton",(10,7)),("Header.TButton",(5,6)),("Small.TButton",(9,5)),("Nav.TButton",(12,11)),("NavActive.TButton",(12,11))):
            self.style.configure(style,font=font,padding=pad,background=p.card,foreground=p.ink,
                                 bordercolor=p.line,lightcolor=p.line,darkcolor=p.line,
                                 focuscolor=p.brand,focusthickness=2,relief="solid",borderwidth=1)
            self.style.map(style,background=[("disabled",p.bg),("active",p.warm)],
                           foreground=[("disabled",p.muted),("active",p.notice)],
                           bordercolor=[("focus",p.brand),("active",p.edge)])
        nav_size=10
        while nav_size>8 and max(tkfont.Font(root=self.root,family="Segoe UI",size=nav_size,weight="bold").measure(b.cget("text")) for b in self.tabs.buttons.values())>156:
            nav_size-=1
        for style,fg in (("Nav.TButton",p.ink),("NavActive.TButton",p.on_brand)):
            self.style.configure(style,anchor="w",foreground=fg,background=p.brand if style=="NavActive.TButton" else p.card,bordercolor=p.brand if style=="NavActive.TButton" else p.card,lightcolor=p.brand if style=="NavActive.TButton" else p.card,darkcolor=p.brand if style=="NavActive.TButton" else p.card,font=("Segoe UI",nav_size,"bold"),padding=(10,11))
            self.style.map(style,foreground=[("active",fg),("!disabled",fg)],background=[("active",p.hover if style=="NavActive.TButton" else p.bg),("!disabled",p.brand if style=="NavActive.TButton" else p.card)])
        self.style.configure("Accent.TButton",font=("Segoe UI",10,"bold"),padding=(12,8),background=p.brand,
                             foreground=p.on_brand,bordercolor=p.brand,lightcolor=p.brand,darkcolor=p.brand,
                             focuscolor=p.ink,relief="flat",borderwidth=1)
        self.style.map("Accent.TButton",background=[("disabled",p.bg),("active",p.hover)],
                       foreground=[("disabled",p.muted),("active",p.on_brand)],
                       bordercolor=[("disabled",p.line),("focus",p.ink)])
        self.style.configure("TCheckbutton",background=p.bg,foreground=p.ink,indicatorcolor=p.card,font=font,
                             focuscolor=p.brand)
        self.style.configure("Card.TCheckbutton",background=p.card,foreground=p.ink,indicatorcolor=p.card)
        self.style.map("TCheckbutton",background=[("active",p.bg)],foreground=[("disabled",p.muted)],
                       indicatorcolor=[("selected",p.brand),("disabled",p.line)])
        self.style.map("Card.TCheckbutton",background=[("active",p.card)],foreground=[("disabled",p.muted)],
                       indicatorcolor=[("selected",p.brand),("disabled",p.line)])
        self.style.configure("Treeview",background=p.card,fieldbackground=p.card,foreground=p.ink,
                             rowheight=max(27,int(self.root.tk.call("tk","scaling")*22)),
                             bordercolor=p.line,lightcolor=p.line,darkcolor=p.line,font=font)
        self.style.configure("Treeview.Heading",background=p.bg,foreground=p.muted,padding=7,
                             bordercolor=p.line,lightcolor=p.line,darkcolor=p.line,font=("Segoe UI",10,"bold"))
        self.style.map("Treeview",background=[("selected",p.warm)],foreground=[("selected",p.ink)])
        self.tree.tag_configure("detected",foreground=p.danger_text)
        self.tree.tag_configure("review",foreground=p.review_text)
        self.style.configure("TCombobox",fieldbackground=p.card,foreground=p.ink,background=p.card,
                             bordercolor=p.edge,lightcolor=p.line,darkcolor=p.line,padding=5,arrowcolor=p.muted,font=font)
        self.style.map("TCombobox",fieldbackground=[("readonly",p.card)],foreground=[("readonly",p.ink)])
        self.style.configure("Horizontal.TProgressbar",background=p.brand,troughcolor=p.line,
                             bordercolor=p.line,lightcolor=p.brand,darkcolor=p.brand,thickness=7)
        for style in ("Vertical.TScrollbar","Horizontal.TScrollbar"):
            self.style.configure(style,background=p.edge,troughcolor=p.bg,arrowcolor=p.muted,
                                 bordercolor=p.bg,lightcolor=p.edge,darkcolor=p.edge)
            self.style.map(style,background=[("active",p.muted)])
        for canvas in self.scroll_canvases:
            canvas.configure(bg=p.bg)
        self.details.configure(bg=p.card,fg=p.ink,insertbackground=p.ink,selectbackground=p.warm,selectforeground=p.ink)
        self.toolbar_theme.configure(text=("☾" if d else "☀")+" "+self.tr(self.theme))
        draw_icon(self.results_icon,"shield",p.muted,p.card)
        self.results_icon.scale("all",0,0,.72,.72)
        def paint_cards(widget):
            if isinstance(widget,RoundedCard):widget.apply(p)
            for child in widget.winfo_children():paint_cards(child)
        paint_cards(self.root)
        self.update_dashboard()
        self.paint_dot("clam",self.clam is not None,self.clam_connecting or self.clam_update_stop is not None)
        self.paint_dot("yara",self.yara is not None,self.yara_busy)
        self.paint_dot("feed",self.feed is not None and self.feed.info is not None,self.feed_busy)
        self.paint_dot("cert",self.cert.status()=="active",self.cert.enabled and self.cert.status()!="active")

    def refresh(self):
        self.root.title(self.tr("app_name")+f" · {VERSION}"+(" · "+self.tr("ui_closing") if self.closing else ""))
        self.brand_title.configure(text=self.tr("app_name"))
        for key,labels in self.copy_labels.items():
            for label in labels:label.configure(text=self.tr(key))
        for tab,key in zip((self.scan_tab,self.engines_tab,self.protection_tab,self.settings_tab),("tab_scan","tab_engines","tab_protection","settings")):
            self.tabs.tab(tab,text=self.tr(key))
        self.language_caption.configure(text=self.tr("language_label"))
        self.theme_caption.configure(text=self.tr("theme_label"))
        self.language.configure(values=[self.tr("system_language")]+list(LANGUAGES.values()))
        self.toolbar_lang.configure(text=resolve_language(self.lang,system_language()).upper()+" ▾")
        self.subtitle.configure(text=self.tr("subtitle"))
        self.warning.configure(text=self.tr("warning"))
        self.detail_label.configure(text=self.tr("detail"))
        self.ai_toggle.configure(text=self.tr("ai_lab"))
        self.clam_auto_toggle.configure(text=self.tr("clam_auto"))
        self.ai_note.configure(text=self.tr("ai_warning"))
        for key,b in self.widgets.items():
            b.configure(text=self.tr({"files":"ui_files","folder":"ui_folder"}.get(key,key)))
        self.language.current((["auto"]+list(LANGUAGES)).index(self.lang))
        self.theme_select.configure(values=[self.tr("system"),self.tr("light"),self.tr("dark")])
        self.theme_select.current(("system","light","dark").index(self.theme))
        for key in ("state","path","size"):
            self.tree.heading(key,text=self.tr(key))
        for idx,r in enumerate(self.results):
            self.tree.item(str(idx),values=self.row(r),tags=(r.state,))
        self.update_status()
        self.apply_theme()
        self.root.after_idle(self.resize_scan_status)

    def row(self,r):
        return (self.tr(r.state),safe_text(r.path),f"{r.size:,}" if r.size is not None else "—")

    def update_status(self):
        self.status.configure(text=scan_status_text(self.tr,self.phase,len(self.results),self.scan_summary,
                                                   file_limit=self.scan_file_limit_reached))
        self.update_dashboard()
        engine = f"ClamAV: {safe_text(self.clam.executable.name)}" if self.clam else self.tr("engine_off")
        self.engine_label.configure(text=f"{engine}  ·  SHA-256: {len(self.hashes)} + EICAR")
        if self.clam:
            db=self.clam.last_database_status
            summary=self.tr("clam_db_"+db.state)
            if db.daily:
                summary+=" · v"+str(db.daily.version)+" · "+datetime.fromtimestamp(db.daily.timestamp,timezone.utc).strftime("%Y-%m-%d UTC")
            self.clam_label.configure(text=summary)
            if not self.clam_label.winfo_manager():self.clam_label.pack(before=self.clam_connect_row,anchor="w",pady=(0,6))
        else:
            self.clam_label.configure(text="")
            self.clam_label.pack_forget()
        busy = self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting
        for key in ("files","folder","hashes","engine","yara_load","feed_import"):
            self.widgets[key].configure(state="disabled" if busy else "normal")
        for key in ("clam_recheck","clam_disconnect"):
            self.widgets[key].configure(state="normal" if not busy and self.clam is not None else "disabled")
        updater_available=os.name=="nt" and self.clam is not None and not busy
        self.widgets["clam_update"].configure(state="normal" if updater_available and time.monotonic()>=self.clam_manual_after else "disabled")
        self.widgets["clam_update_cancel"].configure(state="normal" if self.clam_update_stop is not None and not self.clam_update_stop.is_set() else "disabled")
        self.clam_auto_toggle.configure(state="normal" if updater_available else "disabled")
        update_text=self.tr("clam_update_"+self.clam_update_state)
        if self.clam_update_exit is not None:
            update_text+=" · "+self.tr("clam_update_code").format(code=self.clam_update_exit)
        if self.clam_update_diagnostic is not None:
            update_text+=" · "+self.tr("clam_update_diagnostic").format(detail=self.clam_update_diagnostic)
        self.clam_update_label.configure(text=update_text)
        self.widgets["auto_enable"].configure(
            text=self.tr("auto_disable" if self.auto_options.network is True else "auto_enable"),
            state="normal" if os.name=="nt" and not busy else "disabled")
        self.widgets["auto_retry"].configure(state="normal" if os.name=="nt" and not busy and
                                             self.auto_options.network is True and self.clam is None else "disabled")
        self.feed_label.configure(text=status_text(self.tr,self.feed))
        self.widgets["feed_update"].configure(state="normal" if not busy and self.feed is not None and self.feed.info is not None else "disabled")
        self.widgets["feed_cancel"].configure(state="normal" if self.feed_network_stop is not None and not self.feed_network_stop.is_set() else "disabled")
        self.cert_status()
        self.ai_toggle.configure(state="disabled" if busy else "normal")
        self.widgets["yara_off"].configure(state="normal" if not busy and self.yara is not None else "disabled")
        self.widgets["yara_starter_enable"].configure(state="normal" if not busy and self.yara is None else "disabled")
        yara_text=self.tr("yara_active").format(digest=self.yara.sha256[:12]) if self.yara else self.tr("yara_inactive")
        if self.yara and self.yara.source==STARTER_RULES:
            yara_text=self.tr("yara_starter")+" · "+self.yara.sha256[:12]
        elif self.starter_yara_failed and not self.yara:
            yara_text=self.tr("yara_starter_failed")
        self.yara_label.configure(text=yara_text)
        self.widgets["monitor_title"].configure(state="disabled" if self.closing or self.running or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting else "normal")
        self.widgets["process_title"].configure(state="normal" if os.name=="nt" and not self.closing else "disabled")
        self.widgets["isolation_create"].configure(state="normal" if not busy and eligible(self.selected_result()) else "disabled")
        self.widgets["isolation_recover"].configure(state="disabled" if busy else "normal")
        self.widgets["isolation_verify"].configure(state="disabled" if busy else "normal")
        self.language.configure(state="disabled" if self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting else "readonly")
        self.widgets["cancel"].configure(state="normal" if self.running else "disabled")
        self.widgets["export"].configure(state="normal" if self.results and not self.running else "disabled")
        self.paint_dot("clam",self.clam is not None and self.clam.last_database_status.state=="recent_header",
                       self.clam_connecting or self.clam_update_stop is not None or self.clam is not None and self.clam.last_database_status.state!="recent_header")
        self.paint_dot("yara",self.yara is not None,self.yara_busy)
        self.paint_dot("feed",self.feed is not None and self.feed.info is not None,self.feed_busy)

    def apk_dialog(self):
        path=filedialog.askopenfilename(parent=self.root,filetypes=[("Android APK","*.apk"),(self.tr("all_files"),"*.*")])
        if not path:return
        try:
            r=inspect_apk(path)
            detail=("\n".join(f"{self.tr('apk_'+key)}: {value}" for key,value in r.items()
                              if key in ("entry_count","dex_entries","manifest_entry_present","legacy_signature_entries","signing_block_marker","flags")))
            messagebox.showinfo(self.tr("module_apk"),self.tr("apk_notice")+"\n\n"+detail,parent=self.root)
        except (OSError,ValueError,SkipFile):
            messagebox.showwarning(self.tr("module_apk"),self.tr("apk_error"),parent=self.root)

    def launch_vault(self):
        if self.closing:return
        language=system_language() if self.lang=="auto" else self.lang
        # The child receives only the locale, never a secret or scan result.
        try:
            cmd,cwd=vault_command(language)
            subprocess.Popen(cmd,cwd=cwd,env=child_environment())
        except OSError:
            messagebox.showwarning(self.tr("vault_preview"),self.tr("vault_error"),parent=self.root)

    def password_dialog(self):
        length=simpledialog.askinteger(self.tr("module_password"),self.tr("password_length"),
            initialvalue=24,minvalue=16,maxvalue=128,parent=self.root)
        if length is None: return
        window=tk.Toplevel(self.root)
        window.title(self.tr("module_password"))
        ttk.Label(window,text=self.tr("password_notice"),wraplength=460).pack(padx=16,pady=12)
        value=tk.StringVar(value=generate_password(length))
        entry=ttk.Entry(window,textvariable=value,width=56,state="readonly")
        entry.pack(padx=16,pady=8,fill="x")
        def close():
            value.set("")
            window.destroy()
        ttk.Button(window,text=self.tr("password_clear"),command=close).pack(pady=12)
        window.protocol("WM_DELETE_WINDOW",close)
        window.transient(self.root)
        window.grab_set()

    def check_scam(self):
        result=ScamInputDialog(self.root,self.tr,lambda raw:inspect_message_with_cert(
            raw,self.cert.snapshot,enabled=self.cert.enabled)).result
        if result is None:return
        status=self.tr("scam_"+result["status"])
        notes="\n".join(self.tr("scam_"+key) for key in result["patterns"])
        tips="\n\n".join(self.tr("scam_action_"+key) for key in result["actions"])
        cert_note=self.tr("cert_result_"+result["cert_list"])
        if result["cert_list"] in ("active","stale") and (result["cert_checked"] or result["cert_unsupported"] or result["cert_truncated"]):
            cert_note+="\n"+self.tr("cert_message_counts").format(matches=result["cert_matches"],checked=result["cert_checked"],unsupported=result["cert_unsupported"])
            if result["cert_truncated"]:cert_note+="\n"+self.tr("cert_message_limit")
        if result["cert_matches"]:cert_note+="\n"+self.tr("cert_result_match")
        msg=status+"\n"+notes+"\n\n"+cert_note+"\n\n"+(tips+"\n\n" if tips else "")+self.tr("scam_guidance")
        if self.process_window is not None and self.process_window.remote_context(result):
            msg+="\n\n"+self.tr("process_scam_context")
        ScamResultDialog(self.root,self.tr,msg)

    def check_url(self):
        raw = simpledialog.askstring(self.tr("app_name"), self.tr("url_prompt"), parent=self.root)
        if raw is None:
            return
        try:
            result = inspect_with_cert(raw,self.cert.snapshot,enabled=self.cert.enabled)
        except (OSError, ValueError):
            messagebox.showwarning(self.tr("app_name"),self.tr("url_error"),parent=self.root)
            return
        status = self.tr("url_"+result["status"])
        notes = "\n".join(self.tr("url_"+k) for k in result["observations"])
        msg = f"{status}\n{self.tr('url_score')}: {result['score']:.3f} / 1\n"
        if notes:
            msg += notes+"\n"
        msg += "\n"+self.tr("cert_result_"+result["cert_list"])+"\n"+self.tr("url_caveat")
        messagebox.showinfo(self.tr("app_name"),msg,parent=self.root)

    def open_process_monitor(self):
        if self.closing or os.name!="nt":
            return
        if self.process_window is not None:
            self.process_window.window.lift()
            return
        self.process_window=ProcessWindow(self)

    def open_monitor(self):
        if self.closing or self.running or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting: return
        if self.monitor_window is not None:
            self.monitor_window.window.lift()
            return
        self.monitor_window = MonitorWindow(self)
        self.update_status()

    def files(self):
        p = filedialog.askopenfilenames(parent=self.root)
        if p:
            self.start(p)
    def folder(self):
        p = filedialog.askdirectory(parent=self.root)
        if p:
            self.start([p])

    def start(self, paths, *, process_image=None):
        if self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting: return False
        ai_model = None
        if self.ai_enabled.get():
            try:
                ai_model = demo_model()
            except (OSError,ValueError) as exc:
                messagebox.showerror(self.tr("app_name"),self.tr("ai_unavailable")+" · "+safe_text(exc),parent=self.root)
                return False
        self.feed = self.feed_store.load()
        feed = self.feed
        self.running = True
        self.phase = "scanning"
        self.results.clear()
        self.scan_summary = None
        self.scan_file_limit_reached = False
        self.tree.delete(*self.tree.get_children())
        self.set_details("")
        self.stop.clear()
        self.tabs.select(self.scan_tab)
        self.progress.configure(mode="indeterminate",value=0)
        self.progress.start(12)
        self.update_status()
        def worker():
            try:
                if process_image is not None:
                    r=scan_observed_image(process_image,hashes=self.hashes,clam=self.clam,stop=self.stop,
                                          ai_model=ai_model,yara=self.yara,signed_feed=feed)
                    self.pending.put(("result",r))
                else:
                    for r in scan_paths(paths,self.hashes,self.clam,self.stop,ai_model=ai_model,yara=self.yara,signed_feed=feed):
                        self.pending.put(("result",r))
            except StopScan:
                self.pending.put(("result",Result(str(process_image.path or "") if process_image else "","cancelled",evidence=[Evidence("Paker","cancelled","cancelled")])))
            except Exception as exc:
                self.pending.put(("result",Result("","incomplete", evidence=[Evidence("Paker","incomplete","unexpected_error",type(exc).__name__)])))
                self.pending.put(("error",type(exc).__name__))
            finally:
                self.pending.put(("done",None))
        threading.Thread(target=worker,daemon=True).start()
        return True

    def poll(self):
        handled=0
        for _ in range(100):
            try: kind,value = self.pending.get_nowait()
            except queue.Empty: break
            handled+=1
            if kind == "result":
                idx = len(self.results)
                self.results.append(value)
                if any(e.engine=="Paker" and e.code=="file_limit" for e in value.evidence):
                    self.scan_file_limit_reached=True
                self.tree.insert("","end",iid=str(idx),values=self.row(value),tags=(value.state,))
            elif kind == "error":
                self.phase = "incomplete"
                if not self.closing:messagebox.showerror(self.tr("app_name"),safe_text(value),parent=self.root)
            elif kind == "starter_yara":
                self.yara_busy=False
                self.yara=value
                self.starter_yara_failed=value is None
                if not self.closing:self.begin_auto_setup()
            elif kind == "managed_clam":
                engine,value=value
                if not self.closing and self.clam_update_stop is not None and not self.clam_update_stop.is_set():
                    self.clam=engine
                self.clam_auto.set(self.clam is not None and self.auto_options.network is True and self.auto_options.clam_refresh)
                # Reuse the normal updater result/cooldown path.
                self.pending.put(("clam_updated",value))
            elif kind == "yara_ready":
                self.yara_busy=False
                self.yara=value
                if not self.closing:messagebox.showinfo("YARA",self.tr("yara_loaded")+"\nSHA-256: "+value.sha256,parent=self.root)
            elif kind == "yara_error":
                self.yara_busy=False
                key="yara_error_"+value
                label=self.tr(key)
                if label==key:label=self.tr("yara_generic_error")
                if not self.closing:messagebox.showwarning("YARA",label+"\n"+self.tr("yara_previous"),parent=self.root)
            elif kind == "clam_updated":
                if self.clam_update_stop is not None and self.clam_update_stop.is_set():
                    value=UpdateResult("cancelled")
                self.clam_update_stop=None
                self.clam_update_state=value.state
                self.clam_update_exit=value.exit_code
                self.clam_update_diagnostic=value.diagnostic
                if value.state in ("updated","current") and self.clam is not None and not self.closing:
                    try:
                        self.clam=ClamAV(self.clam.executable,database=value.database)
                    except (OSError,ValueError,SkipFile):
                        self.clam_update_state="incomplete"
                if self.clam is not None:
                    self.clam.last_database_status=database_status(self.clam.database)
                now=time.monotonic()
                delay=0 if self.clam_update_state=="off" else MANUAL_INTERVAL if self.clam_update_state in ("updated","current") else FAILURE_INTERVAL
                self.clam_manual_after=now+delay
                self.clam_auto_after=now+(max(AUTO_INTERVAL,delay) if delay else 0)
            elif kind == "feed_updated":
                self.feed_busy=False
                self.feed_network_stop=None
                self.feed=value.snapshot
                if not self.closing:
                    messagebox.showinfo(self.tr("feed_title"),self.tr("feed_update_"+value.status)+"\n"+status_text(self.tr,self.feed),parent=self.root)
            elif kind == "feed_update_error":
                self.feed_busy=False
                self.feed_network_stop=None
                self.feed=self.feed_store.load()
                if not self.closing:
                    messagebox.showwarning(self.tr("feed_title"),self.tr("feed_update_failed")+"\n"+status_text(self.tr,self.feed),parent=self.root)
            elif kind == "feed_ready":
                self.feed_busy=False
                self.feed=value
                if not self.closing:messagebox.showinfo(self.tr("feed_title"),status_text(self.tr,value),parent=self.root)
            elif kind == "feed_error":
                self.feed_busy=False
                self.feed=self.feed_store.load()
                key="feed_error_"+value
                label=self.tr(key)
                if label==key:label=self.tr("feed_error_generic")
                if not self.closing:messagebox.showwarning(self.tr("feed_title"),label+"\n"+status_text(self.tr,self.feed),parent=self.root)
            elif kind == "done":
                self.running = False
                self.scan_summary=summarize(self.results)
                if self.phase!="incomplete":
                    self.phase="cancelled" if self.stop.is_set() else self.scan_summary["execution_status"]
                self.progress.stop()
                self.progress.configure(mode="determinate",value=0)
        now=time.monotonic()
        if handled or now-self._last_status_tick>=1.0:
            self.update_status()
            self._last_status_tick=now
        self.root.after(100,self.poll)

    def cancel(self):
        self.stop.set()

    def set_details(self,text):
        self.details.configure(state="normal")
        self.details.delete("1.0","end")
        self.details.insert("1.0",text)
        self.details.configure(state="disabled")

    def selected_result(self):
        selection = self.tree.selection()
        if not selection:return None
        try:return self.results[int(selection[0])]
        except (ValueError,IndexError):return None

    def create_isolation(self):
        if self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting:return
        result=self.selected_result()
        if not eligible(result):return
        self.isolation_busy=True
        self.update_status()
        try:create_dialog(self.root,self.tr,result)
        finally:
            self.isolation_busy=False
            self.update_status()

    def verify_isolation(self):
        if self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting:return
        self.isolation_busy=True
        self.update_status()
        try:verify_dialog(self.root,self.tr)
        finally:
            self.isolation_busy=False
            self.update_status()

    def recover_isolation(self):
        if self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting:return
        self.isolation_busy=True
        self.update_status()
        try:recover_dialog(self.root,self.tr)
        finally:
            self.isolation_busy=False
            self.update_status()

    def show_detail(self,_event=None):
        r=self.selected_result()
        if r is not None:
            lines = [safe_text(r.path),f"SHA-256: {r.sha256 or '—'}"]
            lines += [evidence_text(self.tr,e) for e in r.evidence]
            if r.ai_analysis is not None:
                a = r.ai_analysis
                lines.append(self.tr("ai_warning"))
                if a.score is not None:
                    lines.append(f"{self.tr('ai_score')}: {a.score:.3f} / 1 · H={a.entropy_bits:.3f} · {a.model_id}")
                else:
                    lines.append(f"{self.tr('ai_unavailable')} · {a.code}")
            self.set_details("\n".join(lines))

    def cert_status(self):
        status=self.cert.status()
        self.widgets["cert_toggle"].configure(text=self.tr("cert_disable" if self.cert.enabled else "cert_toggle"),state="disabled" if self.closing else "normal")
        label=self.tr("cert_state_"+status)
        if status=="active":
            label=label.format(count=len(self.cert.snapshot.domains))
        if self.cert.enabled and self.cert.failed:
            label+=" · "+self.tr("cert_refresh_failed")
        self.cert_label.configure(text=label)
        self.cert_toggle_var.set(self.cert.enabled)
        self.paint_dot("cert",status=="active",self.cert.enabled and status!="active")

    def toggle_cert(self):
        if self.closing:return
        if self.cert.enabled:
            self.cert.disable()
            if self.auto_options.network is True:self.auto_options.cert=False;self.store()
        elif messagebox.askyesno(self.tr("module_url"),self.tr("cert_consent")+"\n\n"+CERT_SOURCE,parent=self.root):
            self.cert.enable()
            if self.auto_options.network is True:self.auto_options.cert=True;self.store()
        self.cert_status()

    def cert_tick(self):
        self.cert.tick()
        self.cert_status()
        self.root.after(1000,self.cert_tick)

    def update_remote_feed(self):
        if self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting or self.closing:return
        self.feed=self.feed_store.load()
        if self.feed is None or self.feed.info is None:
            self.update_status()
            messagebox.showwarning(self.tr("feed_title"),self.tr("feed_update_requires_pin"),parent=self.root)
            return
        self.feed_busy=True
        self.update_status()
        raw=simpledialog.askstring(self.tr("feed_title"),self.tr("feed_update_url"),parent=self.root)
        if raw is None:
            self.feed_busy=False
            self.update_status()
            return
        try:url=base_url(raw.strip())
        except ValueError:
            self.feed_busy=False
            self.update_status()
            messagebox.showwarning(self.tr("feed_title"),self.tr("feed_update_bad_url"),parent=self.root)
            return
        if not messagebox.askyesno(self.tr("feed_title"),self.tr("feed_update_confirm")+"\n\n"+url,parent=self.root):
            self.feed_busy=False
            self.update_status()
            return
        stop=threading.Event()
        self.feed_network_stop=stop
        self.update_status()
        def worker():
            try:self.pending.put(("feed_updated",update_feed(self.feed_store,url,stop=stop)))
            except Exception:self.pending.put(("feed_update_error",None))
        threading.Thread(target=worker,daemon=False).start()

    def cancel_feed_update(self):
        if self.feed_network_stop is not None:
            self.feed_network_stop.set()
            self.update_status()

    def load_feed(self):
        if self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting:return
        # Reserve the UI before opening modal dialogs.
        self.feed_busy=True
        self.update_status()
        try:
            choice=choose_import(self.root,self.tr,self.feed_store)
        except (OSError,ValueError,SkipFile):
            choice=None
            self.feed=self.feed_store.load()
            messagebox.showwarning(self.tr("feed_title"),self.tr("feed_error_generic"),parent=self.root)
        if choice is None:
            self.feed_busy=False
            self.update_status()
            return
        def worker():
            try:self.pending.put(("feed_ready",import_selected(self.feed_store,choice)))
            except (OSError,ValueError,SkipFile) as exc:self.pending.put(("feed_error",str(exc) if isinstance(exc,ValueError) else "generic"))
            except Exception:self.pending.put(("feed_error","generic"))
        threading.Thread(target=worker,daemon=True).start()

    def load_yara(self):
        if self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting:return
        path=filedialog.askopenfilename(parent=self.root,filetypes=[("YARA","*.yar *.yara")])
        if not path or self.closing:return
        if not messagebox.askyesno("YARA",self.tr("yara_confirm")+"\n\n"+safe_text(path),parent=self.root) or self.closing:return
        self.yara_busy=True
        self.update_status()
        # Compile in a child thread as well as a child process.
        def worker():
            try:self.pending.put(("yara_ready",YaraEngine.from_file(path)))
            except (YaraError,OSError) as exc:self.pending.put(("yara_error",str(exc)))
            except Exception:self.pending.put(("yara_error","worker_error"))
        threading.Thread(target=worker,daemon=True).start()

    def unload_yara(self):
        if self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or self.feed_busy or self.clam_update_stop is not None or self.clam_connecting:return
        self.yara=None
        self.auto_options.yara=False
        self.starter_yara_failed=False
        self.store()
        self.update_status()

    def import_hashes(self):
        path = filedialog.askopenfilename(parent=self.root,filetypes=[("SHA-256 TSV","*.tsv *.txt"),(self.tr("all_files"),"*")])
        if path:
            try: self.hashes = local_hashes(path)
            except (OSError,ValueError) as exc: messagebox.showerror(self.tr("app_name"),safe_text(exc),parent=self.root)
        self.update_status()

    def toggle_ai(self):
        self.auto_options.ai=bool(self.ai_enabled.get())
        self.store()
        self.update_status()

    def ask_auto_setup(self):
        self.auto_options.network=bool(messagebox.askyesno(
            self.tr("auto_title"),self.tr("auto_consent"),parent=self.root))
        self.store()

    def initial_protection(self):
        if self.closing:return
        if os.name=="nt" and self.auto_options.network is None:
            self.ask_auto_setup()
        if self.closing:return
        if self.auto_options.ai:
            try:demo_model()
            except (OSError,ValueError):pass
            else:self.ai_enabled.set(True)
        if self.auto_options.network is True and self.auto_options.cert:
            self.cert.enable()
        if self.auto_options.yara:self.enable_starter_yara()
        else:self.begin_auto_setup()
        self.update_status()

    def enable_starter_yara(self):
        if not self.clam_idle() or self.yara is not None:return
        self.auto_options.yara=True
        self.store()
        self.yara_busy=True
        self.update_status()
        def worker():
            try:engine=YaraEngine(STARTER_RULES)
            except Exception:engine=None
            self.pending.put(("starter_yara",engine))
        threading.Thread(target=worker,daemon=True).start()

    def begin_auto_setup(self):
        if os.name!="nt" or not self.auto_options.managed_clam or not self.clam_idle() or self.clam:
            return
        stop=threading.Event()
        self.clam_update_stop=stop
        self.clam_update_state="engine_setup"
        self.clam_update_exit=None
        self.clam_update_diagnostic=None
        # Snapshot consent on the UI thread; never read GUI state in a worker.
        network=self.auto_options.network is True
        refresh=self.auto_options.clam_refresh
        self.update_status()
        def worker():
            self.pending.put(("managed_clam",provision_clam(network,refresh,stop)))
        threading.Thread(target=worker,daemon=False).start()

    def toggle_auto_setup(self):
        if not self.clam_idle() or os.name!="nt":return
        if self.auto_options.network is True:
            self.auto_options.network=False
            self.clam_auto.set(False)
            self.cert.disable()
            self.store()
        else:
            self.ask_auto_setup()
            if self.auto_options.network is True:
                self.auto_options.cert=True
                self.auto_options.clam_refresh=True
                self.store()
                self.cert.enable()
                if self.clam:
                    # Do not silently update a manually selected installation.
                    if self.auto_options.managed_clam:self.clam_auto.set(True)
                else:self.retry_auto_setup()
        self.update_status()

    def retry_auto_setup(self):
        if not self.clam_idle() or self.clam or self.auto_options.network is not True:
            return
        self.auto_options.managed_clam=True
        self.auto_options.clam_refresh=True
        self.store()
        self.begin_auto_setup()

    def clam_idle(self):
        return not (self.closing or self.running or self.monitor_window is not None or
                    self.isolation_busy or self.yara_busy or self.feed_busy or
                    self.clam_update_stop is not None or self.clam_connecting)

    def connect_clam(self):
        if not self.clam_idle():
            return
        self.clam_connecting=True
        self.update_status()
        lang=system_language() if self.lang=="auto" else self.lang
        pl=lang=="pl"
        try:
            warning=("Wybierz wyłącznie oficjalnie zainstalowany ClamAV. Silnik i opcjonalny FreshClam działają z Twoimi uprawnieniami."
                     if pl else "Choose only an officially installed ClamAV. The engine and optional FreshClam run with your permissions.")
            if not messagebox.askyesno(self.tr("engine"),warning,parent=self.root):
                return
            path=filedialog.askopenfilename(parent=self.root,title="Wybierz zaufany clamscan" if pl else "Select trusted clamscan")
            if not path:
                return
            try:
                own=False
                if os.name=="nt":
                    own=messagebox.askyesnocancel(self.tr("engine"),self.tr("clam_choose_managed"),parent=self.root)
                    if own is None:return
                if own:
                    # Explicit user choice creates only the app-owned cache; no network.
                    database=str(managed_database(create=True))
                else:
                    database=filedialog.askdirectory(parent=self.root,title="Wybierz katalog bazy sygnatur ClamAV" if pl else "Select ClamAV signature database directory",mustexist=True)
                    if not database:return
                self.clam=ClamAV(Path(path),database=database)
                self.auto_options.managed_clam=False
                self.store()
                self.clam_auto.set(False)
                self.clam_update_state="off"
                self.clam_update_exit=None
                self.clam_update_diagnostic=None
            except (OSError,ValueError,SkipFile) as exc:
                messagebox.showerror(self.tr("app_name"),("Nie można podłączyć silnika: " if pl else "Cannot connect engine: ")+safe_text(exc),parent=self.root)
        finally:
            self.clam_connecting=False
            self.update_status()

    def recheck_clam(self):
        if not self.clam_idle() or not self.clam:
            return
        self.clam.last_database_status=database_status(self.clam.database)
        self.update_status()
        messagebox.showinfo(self.tr("clam_recheck"),self.tr("clam_db_"+self.clam.last_database_status.state)+"\n\n"+self.tr("clam_db_explanation"),parent=self.root)

    def disconnect_clam(self):
        if not self.clam_idle():
            return
        self.clam=None
        self.auto_options.managed_clam=False
        self.store()
        self.clam_auto.set(False)
        self.clam_update_state="off"
        self.clam_update_exit=None
        self.clam_update_diagnostic=None
        self.update_status()

    def request_clam_update(self):
        if not self.clam_idle() or not self.clam or os.name!="nt" or time.monotonic()<self.clam_manual_after:
            return
        self.clam_connecting=True
        self.update_status()
        try:
            consent=messagebox.askyesno(self.tr("clam_update"),self.tr("clam_update_consent"),parent=self.root)
        finally:
            self.clam_connecting=False
        if consent:self.begin_clam_update()
        self.update_status()

    def toggle_clam_auto(self):
        if not self.clam_auto.get():
            if self.auto_options.network is True:
                self.auto_options.clam_refresh=False
                self.store()
            return
        if not self.clam_idle() or not self.clam or os.name!="nt":
            self.clam_auto.set(False)
            return
        self.clam_connecting=True
        self.update_status()
        try:
            consent=messagebox.askyesno(self.tr("clam_auto"),self.tr("clam_update_consent")+"\n\n"+self.tr("clam_auto_consent"),parent=self.root)
        finally:
            self.clam_connecting=False
        if not consent:self.clam_auto.set(False)
        elif self.auto_options.network is True:
            self.auto_options.clam_refresh=True
            self.store()
        self.update_status()

    def clam_update_tick(self):
        if time.monotonic()>=self.clam_auto_after and not self.root.grab_current():
            if self.clam_auto.get():
                self.begin_clam_update()
            elif (self.automatic_setup and self.auto_options.network is True and
                  self.auto_options.managed_clam and self.auto_options.clam_refresh and self.clam is None):
                self.begin_auto_setup()
        self.root.after(30000,self.clam_update_tick)

    def begin_clam_update(self):
        if not self.clam_idle() or not self.clam or os.name!="nt" or time.monotonic()<self.clam_manual_after:
            return
        stop=threading.Event()
        executable=self.clam.executable
        self.clam_update_stop=stop
        self.clam_update_state="running"
        self.clam_update_exit=None
        self.clam_update_diagnostic=None
        self.update_status()
        def worker():
            try:result=update_database(executable,stop)
            except Exception:result=UpdateResult("failed")
            self.pending.put(("clam_updated",result))
        threading.Thread(target=worker,daemon=False).start()

    def cancel_clam_update(self):
        if self.clam_update_stop is not None:
            self.clam_update_stop.set()
            self.update_status()

    def export(self):
        path = filedialog.asksaveasfilename(parent=self.root,defaultextension=".json",filetypes=[("JSON","*.json")])
        if path:
            try:
                # Create new report only. Never replace an existing file.
                with Path(path).open("x",encoding="utf-8") as file:
                    json.dump(report(self.results),file,ensure_ascii=True,indent=2)
            except OSError as exc: messagebox.showerror(self.tr("app_name"),safe_text(exc),parent=self.root)

    def about(self):
        messagebox.showinfo(self.tr("app_name"),f"{VERSION}\nPakerSoft.com · jkusa87-art · GPL-3.0-only\n"
            "https://pakersoft.com/ai-security/\n\n"+self.tr("warning"),parent=self.root)

    def close(self):
        # A click during initial YARA compilation/local import must not be lost.
        # Keep the window visible until all owned workers finish; never kill
        # an independent vault process (it may contain unsaved entries).
        if self.closing:return
        self.closing=True
        self.root.title(self.tr("app_name")+f" · {VERSION} · "+self.tr("ui_closing"))
        self.cert.disable()
        self._finish_close()

    def _finish_close(self):
        if self.feed_network_stop is not None:self.feed_network_stop.set()
        if self.clam_update_stop is not None:self.clam_update_stop.set()
        if self.running:self.cancel()
        # Do not destroy a modal dialog during a local write or user decision.
        modal=self.root.grab_current() is not None
        if not modal:
            for window in (self.process_window,self.monitor_window):
                if window is not None and not window.closing:window.close()
        if (modal or self.isolation_busy or self.yara_busy or self.clam_connecting or
                self.feed_busy or self.cert.busy or self.clam_update_stop is not None or
                self.running or self.process_window is not None or self.monitor_window is not None):
            self.update_status()
            self.root.after(200,self._finish_close)
            return
        self.root.destroy()

def main():
    root=tk.Tk()
    App(root)
    root.mainloop()

if __name__ == "__main__":
    main()
