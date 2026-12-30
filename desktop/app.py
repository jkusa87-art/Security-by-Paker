"""AI Security by Paker desktop alpha. GPL-3.0-only."""
from __future__ import annotations
import json
from dataclasses import replace
import os
from pathlib import Path
import queue
import threading
import time
import subprocess
import webbrowser
from shared.brand import feedback_url,resolve_language
from shared.system_language import system_language as os_language
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
from shared.worker_launch import vault_command,child_environment
from shared.ai import demo_model
from shared.cert_feed import SOURCE as CERT_SOURCE
from shared.quarantine import Quarantine
from shared import windows_integration as windows
from shared.feed_update import update_feed, base_url
from .cert_session import CertSession
from .site_guard_session import SiteGuardSession
from .auto_setup import SetupOptions, provision_clam
from shared.starter_rules import RULES as STARTER_RULES
from shared.apk import inspect_apk
from shared.scanner import SkipFile, StopScan
from shared.process_monitor import scan_observed_image
from shared.passwords import generate_password
from shared.scanner import Evidence, Result, VERSION, ClamAV, aggregate, local_hashes, scan_file, scan_paths, report, summarize
from .i18n import LANGUAGES, STRINGS
from .senior_window import SeniorWindow
from .monitor_window import MonitorWindow
from .process_window import ProcessWindow
from .safe_text import safe_text
from .evidence_text import evidence_text
from .scan_status import scan_status_text
from .appearance import ControlArt, palette, primary_work_area, fitted_window, system_dark
from .pages import Pages
from .banner import Feed
from .session_store import History, KnownFiles
from .ui_copy import UI_STRINGS
from shared.clam_database import database_status
from shared.clam_worker import managed_database
from shared.clam_update import update_database, UpdateResult, AUTO_INTERVAL, retry_delay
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
    return os_language()



class App(Pages):
    # Defaults keep optional parts harmless in partially built test doubles.
    defender_running = False
    defender_tool = None
    antivirus = None
    last_paths = ()
    update_yielded = False
    update_asked = False
    last_kind = "ui_files"

    @staticmethod
    def system_language():
        return system_language()

    def busy(self):
        return (self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or
                self.feed_busy or self.clam_update_stop is not None or self.clam_connecting)

    def scan_blocked(self):
        """Preparing the ClamAV database never blocks a scan: the other engines work."""
        return (self.closing or self.running or self.monitor_window is not None or self.isolation_busy or self.yara_busy or
                self.feed_busy or self.clam_connecting)

    def store(self):
        try:
            p = settings_path()
            p.parent.mkdir(parents=True, exist_ok=True)
            tmp = p.with_suffix(".tmp")
            tmp.write_text(json.dumps({"language": self.lang, "theme": self.theme,
                                       "defender_scan": bool(self.defender_enabled.get()),
                                       "clipboard_guard": bool(self.clip_enabled.get()),
                                       "auto_protection_v1": self.auto_options.as_preferences()}), encoding="utf-8")
            tmp.replace(p)
        except OSError:
            # A failed preference write must not fabricate a saved choice.
            pass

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
        self.site_guard = SiteGuardSession()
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
        self.twins = []
        self.copy_labels = {}
        self.resolved = set()
        self.last_paths = []
        self.last_kind = "ui_files"
        self.defender_tool = windows.defender_tool()
        self.antivirus = windows.antivirus_health()
        self.quarantine = Quarantine()
        self.history = History(settings_path().parent)
        self.known = KnownFiles(settings_path().parent)
        self.scam_outcome = None
        self._findings_key = None
        self._hero_action = None
        self._clip_seen = None
        self._clip_number = None
        self._last_dark = None
        self._last_status_tick = 0.0
        self.banner_feed = Feed(settings_path().parent)
        self.banner_stop = threading.Event()
        self.build()
        self.refresh()
        self.root.after(100, self.poll)
        self.root.after(1500, self.theme_poll)
        self.root.after(1000, self.cert_tick)
        self.root.after(30000,self.clam_update_tick)
        self.root.after(2000,self.clipboard_tick)
        if self.automatic_setup:self.root.after_idle(self.initial_protection)
        self.root.after(3000,self.banner_tick)

    def tr(self, key):
        lang = resolve_language(self.lang,system_language())
        return STRINGS.get(lang, STRINGS["en"]).get(key, UI_STRINGS[lang].get(key, STRINGS["en"].get(key, key)))

    def banner_tick(self):
        """Refresh the banner list once per start, only with download consent."""
        if self.closing:return
        if self.auto_options.network is not True:
            self.root.after(30000,self.banner_tick)
            return
        def worker():
            if self.banner_feed.refresh(self.banner_stop):self.pending.put(("banner",None))
        threading.Thread(target=worker,daemon=True).start()

    def cycle_theme(self):
        options=("system","light","dark")
        self.theme=options[(options.index(self.theme)+1)%3]
        self.theme_select.current(options.index(self.theme))
        self.store()
        self.apply_theme()

    def language_popup(self):
        p=palette(self.dark())
        menu=tk.Menu(self.root,tearoff=False,bg=p.card,fg=p.ink,activebackground=p.warm,activeforeground=p.ink,
                     selectcolor=p.brand,bd=1,relief="solid",font=("Segoe UI",10))
        chosen=tk.StringVar(master=self.root,value=self.lang)
        self._language_menu=(menu,chosen)
        def select(code):
            self.lang=code
            self.store()
            self.refresh()
        for code,label in (("auto",self.tr("system_language")),*LANGUAGES.items()):
            menu.add_radiobutton(label="  "+label,image=self.bar_image("menu-"+code),compound="left",variable=chosen,value=code,
                                 command=lambda c=code:select(c))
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
        return system_dark()

    def theme_poll(self):
        if self.theme == "system" and self.dark()!=self._last_dark:
            self.apply_theme()
        self.root.after(1500,self.theme_poll)

    def update_status(self):
        self.status.configure(text=scan_status_text(self.tr,self.phase,len(self.results),self.scan_summary,
                                                   file_limit=self.scan_file_limit_reached))
        self.update_overview()
        engine = f"ClamAV: {safe_text(self.clam.executable.name)}" if self.clam else self.tr("engine_off")
        self.engine_label.configure(text=f"{engine}  ·  SHA-256: {len(self.hashes)} + EICAR")
        if self.clam:
            db=self.clam.last_database_status
            summary=self.tr("clam_db_"+db.state)
            if db.daily:
                summary+=" · v"+str(db.daily.version)+" · "+datetime.fromtimestamp(db.daily.timestamp,timezone.utc).strftime("%Y-%m-%d UTC")
            self.clam_label.configure(text=summary)
            if not self.clam_label.winfo_manager():self.clam_label.pack(before=self.clam_connect_row,fill="x",pady=(0,6))
        else:
            self.clam_label.configure(text="")
            self.clam_label.pack_forget()
        busy = self.busy()
        for key in ("hashes","engine","yara_load","feed_import"):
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
        self.menu_switch.configure(state="normal" if windows.scan_command() and os.name=="nt" else "disabled")
        self.defender_switch.configure(state="normal" if self.defender_tool is not None and not busy else "disabled")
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
        self.language.configure(state="disabled" if self.closing else "readonly")
        self.widgets["cancel"].configure(state="normal" if self.running else "disabled")
        self.widgets["export"].configure(state="normal" if self.results and not self.running else "disabled")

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
            process=subprocess.Popen(cmd,cwd=cwd,env=child_environment())
        except OSError:
            self.vault_failed()
            return
        windows.allow_foreground(process.pid)
        self.watch_vault(process)

    def watch_vault(self,process,checks=60):
        """Report a vault process that ends with an error instead of showing a window."""
        code=process.poll()
        if code is None:
            if checks>0 and not self.closing:self.root.after(500,self.watch_vault,process,checks-1)
        elif code!=0 and not self.closing:
            self.vault_failed()

    def vault_failed(self):
        messagebox.showwarning(self.tr("vault_preview"),self.tr("vault_start_failed"),parent=self.root)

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

    def result_row(self,r):
        return (self.tr(r.state),safe_text(r.path),f"{r.size:,}".replace(","," ") if r.size is not None else "—")

    def open_senior(self, call=False):
        window=SeniorWindow(self.root,self.tr)
        if call:window.tabs.select(window.call_frame)

    def scan_when_ready(self, paths, attempts=600):
        """Explorer's "Scan" command: wait for local start-up work to finish."""
        if self.closing or attempts<=0:return
        if self.busy() or self.root.grab_current() is not None or not self.start(paths):
            self.root.after(500,self.scan_when_ready,paths,attempts-1)

    def files(self):
        p = filedialog.askopenfilenames(parent=self.root)
        if p:
            self.start(p)
    def folder(self):
        p = filedialog.askdirectory(parent=self.root)
        if p:
            self.start([p], kind="ui_folder")

    def start(self, paths, *, process_image=None, kind="ui_files"):
        if self.scan_blocked(): return False
        # An engine without signatures cannot check anything: leave its download alone.
        clam = self.clam
        if clam is not None and clam.last_database_status.state=="missing":clam=None
        if clam is not None and self.clam_update_stop is not None:
            # A scan matters more than refreshing signatures that are already here.
            self.clam_update_stop.set()
            self.update_yielded=True
            self.root.after(200,lambda:self.closing or self.start(paths,process_image=process_image,kind=kind))
            return True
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
        self.resolved = set()
        self.last_paths = [] if process_image is not None else list(paths)
        self.last_kind = kind
        self.scan_summary = None
        self.scan_file_limit_reached = False
        self.tree.delete(*self.tree.get_children())
        self.set_details("")
        self.stop.clear()
        self.tabs.select(self.scan_tab)
        self.progress.configure(mode="indeterminate",value=0)
        self.progress.start(12)
        self.update_status()
        defender=self.defender_tool if self.defender_ready() else None
        def worker():
            seen={}
            try:
                if process_image is not None:
                    r=scan_observed_image(process_image,hashes=self.hashes,clam=clam,stop=self.stop,
                                          ai_model=ai_model,yara=self.yara,signed_feed=feed)
                    self.pending.put(("result",r))
                else:
                    for r in scan_paths(paths,self.hashes,clam,self.stop,ai_model=ai_model,yara=self.yara,signed_feed=feed):
                        seen[os.path.normcase(r.path)]=(len(seen),r)
                        self.pending.put(("result",r))
                    if defender is not None and not self.stop.is_set():
                        self.pending.put(("defender_running",True))
                        self.defender_pass(defender,paths,seen)
            except StopScan:
                self.pending.put(("result",Result(str(process_image.path or "") if process_image else "","cancelled",evidence=[Evidence("Paker","cancelled","cancelled")])))
            except Exception as exc:
                self.pending.put(("result",Result("","incomplete", evidence=[Evidence("Paker","incomplete","unexpected_error",type(exc).__name__)])))
                self.pending.put(("error",type(exc).__name__))
            finally:
                self.pending.put(("done",None))
        threading.Thread(target=worker,daemon=True).start()
        return True

    def defender_pass(self, tool, paths, seen):
        """Second opinion from the engine built into Windows; it only reports."""
        everything_clean=True
        found={}
        for path in paths:
            state,threats=windows.defender_scan(path,self.stop,tool=tool)
            if state=="cancelled":return
            if state=="error":everything_clean=False
            for name,files in threats:
                for file in files or [str(path)]:found.setdefault(os.path.normcase(file),(file,name))
        for key,(file,name) in found.items():
            test="eicar" in name.lower()
            evidence=Evidence("Microsoft Defender","test" if test else "detected","eicar" if test else "engine_match",name)
            index,result=seen.get(key,(None,None))
            if result is None:
                result=scan_file(file,self.hashes)
            changed=replace(result,evidence=[*result.evidence,evidence])
            changed.state=aggregate(changed.evidence)
            self.pending.put(("result",changed) if index is None else ("replaced",(index,changed)))
        if everything_clean:
            self.pending.put(("defender_clean",set(found)))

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
                self.tree.insert("","end",iid=str(idx),values=self.result_row(value),tags=(value.state,))
            elif kind == "defender_running":
                self.defender_running=True
            elif kind == "replaced":
                idx,result=value
                self.results[idx]=result
                self.tree.item(str(idx),values=self.result_row(result),tags=(result.state,))
            elif kind == "defender_clean":
                for idx,result in enumerate(self.results):
                    if result.sha256 is None or os.path.normcase(result.path) in value:continue
                    result.evidence.append(Evidence("Microsoft Defender","no_detections","engine_no_match"))
                    result.state=aggregate(result.evidence)
                    self.tree.item(str(idx),values=self.result_row(result),tags=(result.state,))
            elif kind == "error":
                self.phase = "incomplete"
                if not self.closing:messagebox.showerror(self.tr("app_name"),safe_text(value),parent=self.root)
            elif kind == "starter_yara":
                self.yara_busy=False
                self.yara=value
                self.starter_yara_failed=value is None
                if not self.closing:self.begin_auto_setup()
            elif kind == "clam_ready":
                # Local engine and signatures work at once; the refresh continues.
                if not self.closing and self.clam_update_stop is not None and not self.clam_update_stop.is_set():
                    self.clam=value
                    self.clam_update_state="running"
            elif kind == "banner":
                self.banner.reload()
            elif kind == "managed_clam":
                engine,value=value
                if engine is not None and not self.closing and self.clam_update_stop is not None and not self.clam_update_stop.is_set():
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
                done=self.clam_update_state in ("updated","current")
                delay=retry_delay(self.clam_update_state)
                self.clam_manual_after=now+delay
                self.clam_auto_after=now+(max(AUTO_INTERVAL,delay) if done else delay)
                self.update_yielded=False
                asked,self.update_asked=self.update_asked,False
                if asked and not done and self.clam_update_state!="cancelled" and not self.closing:
                    messagebox.showwarning(self.tr("s_db"),self.tr("clam_update_"+self.clam_update_state),parent=self.root)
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
                self.defender_running = False
                self.scan_summary=summarize(self.results)
                if not self.stop.is_set() and self.last_paths:
                    flagged=[self.results[i].state for i in self.attention()]
                    self.history.add(self.last_kind,time.time(),self.scan_summary["hashed_files"],
                                     sum(x!="review" for x in flagged),sum(x=="review" for x in flagged))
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

    def toggle_cert(self):
        if self.closing:return
        if self.cert.enabled:
            self.cert.disable()
            if self.auto_options.network is True:self.auto_options.cert=False;self.store()
        elif messagebox.askyesno(self.tr("module_url"),self.tr("cert_consent")+"\n\n"+CERT_SOURCE,parent=self.root):
            self.cert.enable()
            if self.auto_options.network is True:self.auto_options.cert=True;self.store()
        self.cert_status()

    def toggle_site_guard(self):
        if self.closing or self.site_guard.busy:return
        self.site_guard.refresh()
        if self.site_guard.state=="on":self.site_guard.change(False)
        elif self.site_guard.state=="off":
            if messagebox.askyesno(self.tr("d_title"),self.tr("d_ask"),parent=self.root):self.site_guard.change(True)
        elif self.site_guard.state=="other":
            messagebox.showwarning(self.tr("d_title"),self.tr("d_other"),parent=self.root)
        self.update_status()

    def cert_tick(self):
        if not self.closing:
            done,problem=self.site_guard.tick()
            if done:self.update_status()
            if problem:
                messagebox.showwarning(self.tr("d_title"),self.tr(problem),parent=self.root)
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
            self.pending.put(("managed_clam",provision_clam(network,refresh,stop,ready=lambda engine:self.pending.put(("clam_ready",engine)))))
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
        try:
            if not messagebox.askyesno(self.tr("engine"),self.tr("clam_connect_warning"),parent=self.root):
                return
            path=filedialog.askopenfilename(parent=self.root,title=self.tr("clam_select_scanner"))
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
                    database=filedialog.askdirectory(parent=self.root,title=self.tr("clam_select_database"),mustexist=True)
                    if not database:return
                self.clam=ClamAV(Path(path),database=database)
                self.auto_options.managed_clam=False
                self.store()
                self.clam_auto.set(False)
                self.clam_update_state="off"
                self.clam_update_exit=None
                self.clam_update_diagnostic=None
            except (OSError,ValueError,SkipFile) as exc:
                messagebox.showerror(self.tr("app_name"),self.tr("clam_connect_error")+" "+safe_text(exc),parent=self.root)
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
        if not self.clam_idle() or not self.clam or os.name!="nt":
            return
        wait=self.clam_manual_after-time.monotonic()
        if wait>0:
            # Never ignore the click silently.
            when=datetime.fromtimestamp(time.time()+wait+60).strftime("%H:%M")
            messagebox.showinfo(self.tr("s_db"),self.tr("s_wait").format(when=when),parent=self.root)
            return
        # Downloads for Paker's own engine were already accepted once.
        consent=self.auto_options.network is True and self.auto_options.managed_clam
        if not consent:
            self.clam_connecting=True
            self.update_status()
            try:
                consent=messagebox.askyesno(self.tr("clam_update"),self.tr("clam_update_consent"),parent=self.root)
            finally:
                self.clam_connecting=False
        if consent:
            self.update_asked=True
            self.begin_clam_update()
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
        messagebox.showinfo(self.tr("app_name"),f"{VERSION}\nPakerSoft · pakersoft.com · GPL-3.0-only\n"
            "https://pakersoft.com/ai-security/\n\n"+self.tr("warning"),parent=self.root)

    def close(self):
        # A click during initial YARA compilation/local import must not be lost.
        # Keep the window visible until all owned workers finish; never kill
        # an independent vault process (it may contain unsaved entries).
        if self.closing:return
        self.closing=True
        if getattr(self,"banner_stop",None) is not None:self.banner_stop.set()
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

def main(paths=()):
    root=tk.Tk()
    app=App(root)
    if paths:app.scan_when_ready(list(paths))
    root.mainloop()

if __name__ == "__main__":
    main()
