"""Standalone local test vault process. Only a locale may be passed.
GPL-3.0-only.
"""
import sys
import tkinter as tk
from tkinter import messagebox
from .i18n import STRINGS
from .vault_window import VaultWindow
from shared.vault import backend_available

def main():
    language=sys.argv[1] if len(sys.argv)==2 and sys.argv[1] in STRINGS else "en"
    texts=STRINGS[language]
    tr=lambda key:texts.get(key,STRINGS["en"].get(key,key))
    root=tk.Tk()
    if not backend_available():
        root.withdraw()
        messagebox.showwarning(tr("vault_preview"),tr("vault_missing"),parent=root)
        root.destroy()
        return
    VaultWindow(root,tr,standalone=True)
    root.mainloop()

if __name__=="__main__":
    main()
