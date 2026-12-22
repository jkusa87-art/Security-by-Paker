"""Standalone local test vault process. Only a locale may be passed.
The theme comes from the settings file; it is read, never written, here.
GPL-3.0-only.
"""
import json
import os
from pathlib import Path
import sys
import tkinter as tk
from tkinter import messagebox
from .i18n import STRINGS
from .vault_window import VaultWindow
from shared.vault import backend_available

def saved_dark():
    """True, False or None (follow the system), as chosen in the main window."""
    try:
        path=Path(os.environ.get("APPDATA",Path.home()/".config"))/"Security-by-Paker"/"preferences.json"
        if path.stat().st_size>8192:return None
        theme=json.loads(path.read_text(encoding="utf-8")).get("theme")
    except (OSError,ValueError,AttributeError):
        return None
    return {"dark":True,"light":False}.get(theme)

def show_in_front(root):
    """The window opens above the main one even if the computer was busy."""
    root.lift()
    root.attributes("-topmost",True)
    root.after(400,lambda:root.attributes("-topmost",False))
    root.focus_force()

def main():
    language=sys.argv[1] if len(sys.argv)==2 and sys.argv[1] in STRINGS else "en"
    texts=STRINGS[language]
    tr=lambda key:texts.get(key,STRINGS["en"].get(key,key))
    root=tk.Tk()
    icon=tk.PhotoImage(master=root,file=str(Path(__file__).resolve().parents[1]/'shared/assets/security-48.png'))
    root.iconphoto(True,icon)
    if not backend_available():
        root.withdraw()
        messagebox.showwarning(tr("vault_preview"),tr("vault_missing"),parent=root)
        root.destroy()
        return
    VaultWindow(root,tr,standalone=True,dark=saved_dark())
    root.after(50,show_in_front,root)
    root.mainloop()

if __name__=="__main__":
    main()
