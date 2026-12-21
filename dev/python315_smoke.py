"""Reproduce the Windows 11 / Python 3.15 startup path in an isolated CI profile."""
from pathlib import Path
import os
import sys
import tempfile
import time
import tkinter as tk

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from desktop.app import App
from shared.scanner import scan_file


def main():
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        os.environ["APPDATA"] = str(base)
        os.environ["LOCALAPPDATA"] = str(base)
        sample = base / "normal.txt"
        sample.write_text("Paker harmless test", encoding="utf-8")
        root = tk.Tk()
        def settle():
            root.after(100,root.quit)
            root.mainloop()
        def wait_visible(predicate):
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline:
                settle()
                if predicate():
                    return True
            return False
        try:
            root.withdraw()
            app = App(root,automatic_setup=False)
            settle()
            assert app.cert.enabled is False
            assert app.clam is None and not app.clam_auto.get()
            assert root.title().startswith(app.tr("app_name"))
            assert scan_file(sample).state == "unknown"
            app.lang = "pl"
            app.refresh()
            root.geometry("960x700+0+0")
            settle()
            root.deiconify()
            assert wait_visible(lambda: app.empty_label.winfo_ismapped()), (
                root.state(), root.winfo_geometry(), app.scan_tab.winfo_geometry(),
                app.results_card.winfo_geometry())
            assert app.status.master is app.scan_tab
            assert app.empty_label.winfo_ismapped()
            assert not app.tree.winfo_ismapped() and not app.details.winfo_ismapped()
            assert not app.widgets["cancel"].winfo_ismapped()
            app.tabs.select(app.engines_tab)
            settle()
            assert not app.tree.winfo_ismapped()
            assert app.start([sample])
            deadline = time.monotonic() + 15
            while app.running and time.monotonic() < deadline:
                settle()
                time.sleep(0.02)
            assert not app.running and len(app.results) == 1
            assert app.tabs.select() == str(app.scan_tab)
            assert app.results[0].state == "unknown"
            assert wait_visible(lambda: app.tree.winfo_ismapped() and app.details.winfo_ismapped())
            assert not app.empty_label.winfo_ismapped()
            assert not app.widgets["cancel"].winfo_ismapped()
            assert app.tr("scan_unknown_notice") in app.status.cget("text")
            assert str(app.progress.cget("mode")) == "determinate"
            assert float(app.progress.cget("value")) == 0
            print("Startup, visible scan panel, feed store, real GUI scan and coverage explanation passed", sys.version)
        finally:
            root.destroy()


if __name__ == "__main__":
    main()
