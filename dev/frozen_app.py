"""Windows GUI entry point with a fixed, local, non-destructive smoke test."""
import sys

def smoke_test():
    from shared.ai import demo_model
    from shared.url_ai import inspect_url
    from shared.scam import inspect_message
    from shared.vault import encrypt_vault,decrypt_vault
    from shared.yara_adapter import YaraEngine
    from shared.worker_launch import worker_command,child_environment
    import subprocess
    import tempfile
    import time
    from pathlib import Path
    import tkinter as tk
    from desktop.app import App
    demo_model()
    if inspect_url("https://example.org/")["network_used"] is not False:
        return 3
    if inspect_message("Hej, wyślij mi pilnie kod BLIK, zaraz oddam")["status"]!="strong_signals":
        return 4
    master="synthetic test passphrase only"
    if decrypt_vault(encrypt_vault([],master),master)!=[]:
        return 5
    rule=b'rule CI_Harmless { strings: $a = "CI harmless marker" condition: $a }'
    y=YaraEngine(rule)
    if y.scan(b"CI harmless marker").state!="review":
        return 6
    # Invalid scheme is rejected before contacting any host.
    cmd,cwd=worker_command("feed",Path(__file__),["http://127.0.0.1/","32"])
    p=subprocess.run(cmd,cwd=cwd,env=child_environment(),capture_output=True,timeout=12,
                     creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    if p.returncode!=2 or p.stdout or p.stderr:
        return 7
    root=tk.Tk()
    errors=[]
    root.report_callback_exception=lambda t,v,tb:errors.append(str(v))
    def settle():
        root.after(100,root.quit)
        root.mainloop()
    def wait_visible(predicate):
        deadline=time.monotonic()+5
        while time.monotonic()<deadline:
            settle()
            if predicate():return True
        return False
    try:
        root.withdraw()
        app=App(root,automatic_setup=False)
        if (app._brand_image.width(),app._brand_image.height())!=(48,48):return 15
        from desktop.i18n import LANGUAGES,STRINGS
        for lang in LANGUAGES:
            app.lang=lang
            for theme in ("light","dark","system"):
                app.theme=theme
                app.refresh()
                root.update_idletasks()
                if not root.title().startswith(STRINGS[lang]["app_name"]):
                    return 13
                if len(app.tabs.tabs())!=9+(app.parental_tab is not None) or len(app.tabs.buttons)!=7+(app.parental_tab is not None):
                    return 14
        print("14 localized window titles and 3 themes smoke tested")
        if app.cert.enabled or app.clam is not None or app.clam_auto.get() or app.clam_update_stop is not None:
            return 8
        app.lang="pl"
        app.theme="dark"
        app.refresh()
        root.geometry("960x700+0+0")
        settle()
        root.deiconify()
        if not wait_visible(lambda: app.hero_title.winfo_ismapped()) or app.tree.winfo_ismapped():return 16
        if not wait_visible(lambda: app.warning.winfo_reqwidth()<=app.warning.winfo_width()+2):return 17
        app.defender_enabled.set(False)
        for page in app.tabs.tabs():
            app.tabs.select(page)
            settle()
            if errors:return 29
        with tempfile.TemporaryDirectory() as test_dir:
            sample=Path(test_dir)/"harmless.txt"
            sample.write_text("Paker harmless package smoke test",encoding="utf-8")
            if not app.start([sample]):return 18
            deadline=time.monotonic()+15
            while app.running and time.monotonic()<deadline:settle()
            if app.running or len(app.results)!=1 or app.results[0].state!="unknown":return 19
            app.toggle_details()
            if not wait_visible(lambda: app.tree.winfo_ismapped() and app.details.winfo_ismapped()):return 20
            if app.tr("scan_unknown_notice") not in app.status.cget("text"):return 21
        # Real quarantine round trip in the packaged app, in a disposable folder.
        from shared.quarantine import Quarantine
        from shared.scanner import scan_file
        with tempfile.TemporaryDirectory() as test_dir:
            sample=Path(test_dir).resolve()/"faktura.pdf.exe"
            content=b"MZ harmless packaged smoke test"*40
            sample.write_bytes(content)
            store=Quarantine(Path(test_dir).resolve()/"store")
            item=store.add(scan_file(sample))
            if sample.exists() or [i.id for i in store.items()]!=[item.id]:return 30
            store.restore(item.id)
            if sample.read_bytes()!=content or store.items():return 31
        print("Quarantine round trip passed")
        # Exercise the default local engine startup in the actual packaged app;
        # record a deliberate network opt-out, not a bypass of the consent check.
        app.auto_options.network=False
        app.auto_options.managed_clam=False
        app.initial_protection()
        deadline=time.monotonic()+15
        while app.yara_busy and time.monotonic()<deadline:settle()
        if app.yara_busy or app.yara is None or not app.ai_enabled.get():return 23
        if app.cert.enabled or app.clam is not None or app.clam_update_stop is not None:return 24
        if app.yara.scan(b"ordinary smoke fixture").state!="unknown":return 25
        if errors:return 22
        print("Visible packaged dashboard, local scan, bundled YARA/AI startup with network opt-out passed")
        # A real packaged YARA child is still starting when the X is clicked.
        # The close request must survive and terminate the GUI without a
        # modal completion popup or a new automatic provisioning task.
        app.yara=None
        app.enable_starter_yara()
        if not app.yara_busy:return 26
        destroyed=[]
        root.bind("<Destroy>",lambda event:destroyed.append(True) if event.widget is root else None)
        app.close()
        if not app.closing:return 27
        root.after(20000,root.quit)
        root.mainloop()
        if not destroyed or errors:return 28
        print("Packaged app closed gracefully while real YARA worker was starting")
    finally:
        try:root.destroy()
        except tk.TclError:pass
    return 0

def main():
    args=sys.argv[1:]
    if args==["--smoke-test"]:
        try:return smoke_test()
        except Exception:return 1
    if len(args)==2 and args[0]=="--smoke-freshclam":
        from shared.clam_update import update_database
        return 0 if update_database(args[1],probe=True,timeout=30).state=="probe_ok" else 12
    if len(args)==5 and args[0]=="--smoke-clam":
        # Explicit test invocation with a pinned external engine and temporary DB.
        from pathlib import Path
        from shared.scanner import ClamAV
        try:
            engine=ClamAV(Path(args[1]),timeout=60,database=Path(args[2]))
            from shared.clam_session import ClamSession,parse_reply
            session=ClamSession(engine.executable,engine.database).start()
            try:
                if parse_reply(session.scan(Path(args[3])))[0]!="found":return 13
                if parse_reply(session.scan(Path(args[4])))[0]!="clean":return 14
            finally:session.close()
            if engine.scan(Path(args[3])).state!="detected":return 9
            negative=engine.scan(Path(args[4]))
            # Synthetic custom signatures deliberately cannot attest daily freshness.
            if (negative.state,negative.code)!=("incomplete","clam_db_missing"):return 10
            return 0
        except Exception:return 11
    if len(args)==2 and args[0]=="--vault":
        from desktop.i18n import STRINGS
        if args[1] not in STRINGS:return 2
        from desktop.vault_app import main as vault_main
        sys.argv=[sys.argv[0],args[1]]
        vault_main()
        return 0
    paths=[]
    if len(args)==2 and args[0]=="--scan":
        # "%1" for a drive root arrives as E:" because of the trailing backslash.
        value=args[1].rstrip('"')
        paths=[value+"\\" if len(value)==2 and value[1]==":" else value]
    elif args:return 2
    from desktop.app import main as gui_main
    gui_main(paths)
    return 0

if __name__=="__main__":
    sys.exit(main())
