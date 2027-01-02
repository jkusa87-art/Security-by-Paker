"""Capture only our own synthetic Windows app client area for design review."""
from __future__ import annotations

import ctypes
from ctypes import wintypes as W
import os
from pathlib import Path
import struct
import sys
import tempfile
import time
import tkinter as tk
import zlib
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from desktop.app import App
from desktop.appearance import primary_work_area


def png_chunk(kind,data):
    return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)


def save_picture(root,path,expected_bg):
    """No desktop capture: read pixels only from the actual Tk client HWND."""
    user=ctypes.WinDLL("user32",use_last_error=True)
    gdi=ctypes.WinDLL("gdi32",use_last_error=True)
    def signature(dll,name,args,result):
        fn=getattr(dll,name);fn.argtypes=args;fn.restype=result;return fn
    ptr=ctypes.c_void_p
    rect=signature(user,"GetClientRect",[W.HWND,ctypes.POINTER(W.RECT)],W.BOOL)
    dc=signature(user,"GetDC",[W.HWND],ptr)
    release=signature(user,"ReleaseDC",[W.HWND,ptr],ctypes.c_int)
    print_window=signature(user,"PrintWindow",[W.HWND,ptr,W.UINT],W.BOOL)
    make_dc=signature(gdi,"CreateCompatibleDC",[ptr],ptr)
    make_bmp=signature(gdi,"CreateCompatibleBitmap",[ptr,ctypes.c_int,ctypes.c_int],ptr)
    select=signature(gdi,"SelectObject",[ptr,ptr],ptr)
    delete_dc=signature(gdi,"DeleteDC",[ptr],W.BOOL)
    delete_obj=signature(gdi,"DeleteObject",[ptr],W.BOOL)
    bitblt=signature(gdi,"BitBlt",[ptr,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,ptr,
                                    ctypes.c_int,ctypes.c_int,W.DWORD],W.BOOL)
    get_bits=signature(gdi,"GetDIBits",[ptr,ptr,W.UINT,W.UINT,ptr,ptr,W.UINT],ctypes.c_int)
    class BitmapInfo(ctypes.Structure):
        _fields_=[("size",W.DWORD),("width",W.LONG),("height",W.LONG),("planes",W.WORD),
                  ("bitcount",W.WORD),("compression",W.DWORD),("image_size",W.DWORD),
                  ("xppm",W.LONG),("yppm",W.LONG),("used",W.DWORD),("important",W.DWORD)]
    hwnd=root.winfo_id()
    area=W.RECT()
    if not rect(hwnd,ctypes.byref(area)):
        raise RuntimeError("GetClientRect failed")
    width,height=area.right-area.left,area.bottom-area.top
    if not (700<=width<=2400 and 500<=height<=1800):
        raise RuntimeError(f"Unexpected client size: {width} x {height}")
    source=dc(hwnd)
    if not source:raise RuntimeError("GetDC failed")
    memory=bmp=old=None
    try:
        memory=make_dc(source)
        bmp=make_bmp(source,width,height)
        if not memory or not bmp:raise RuntimeError("Unable to allocate screenshot buffer")
        old=select(memory,bmp)
        if not old:raise RuntimeError("SelectObject failed")
        info=BitmapInfo(ctypes.sizeof(BitmapInfo),width,-height,1,32,0,width*height*4,0,0,0,0)
        data=ctypes.create_string_buffer(width*height*4)
        raw=None
        for render in (lambda:print_window(hwnd,memory,1),lambda:bitblt(memory,0,0,width,height,source,0,0,0x00CC0020)):
            if not render():continue
            select(memory,old)
            rows=get_bits(source,bmp,0,height,data,ctypes.byref(info),0)
            select(memory,bmp)
            if rows!=height:continue
            candidate=data.raw
            # Some varied content (BGRX). Reject blank captures.
            colors={(candidate[j],candidate[j+1],candidate[j+2]) for j in range(0,len(candidate),124)}
            # The side menu reaches both left corners; the page may show a scroll
            # bar on the right.
            sidebar={"#0b101b":(0x2a,0x1b,0x14),"#f6f7fa":(255,255,255)}[expected_bg]
            corners=[(4,4),(width-5,4),(4,height-5),(width-5,height-5)]
            corner_colors=[tuple(candidate[(y*width+x)*4:(y*width+x)*4+3]) for x,y in corners]
            if len(colors)>8 and corner_colors[0]==corner_colors[2]==sidebar:
                raw=candidate
                break
        if raw is None:raise RuntimeError("Window capture blank or clipped at client edges")
        rgb=bytearray(width*height*3)
        rgb[0::3]=raw[2::4];rgb[1::3]=raw[1::4];rgb[2::3]=raw[0::4]
        stride=width*3
        scanlines=b"".join(b"\0"+rgb[i:i+stride] for i in range(0,len(rgb),stride))
        png=b"\x89PNG\r\n\x1a\n"+png_chunk(b"IHDR",struct.pack(">IIBBBBB",width,height,8,2,0,0,0))
        png+=png_chunk(b"IDAT",zlib.compress(scanlines,9))+png_chunk(b"IEND",b"")
        path.write_bytes(png)
        print(f"Captured {path.name}: {width}x{height}, {len(png)} bytes")
    finally:
        if memory and old:select(memory,old)
        if bmp:delete_obj(bmp)
        if memory:delete_dc(memory)
        release(hwnd,source)


def main():
    if os.name!="nt" or len(sys.argv)!=2:
        raise SystemExit("Windows client review only; output directory required")
    out=Path(sys.argv[1]).resolve();out.mkdir(exist_ok=False)
    with tempfile.TemporaryDirectory() as temp:
        os.environ["APPDATA"]=temp;os.environ["LOCALAPPDATA"]=temp
        root=tk.Tk(); errors=[]
        root.report_callback_exception=lambda t,v,tb:errors.append(str(v))
        def settle():
            root.after(80,root.quit)
            root.mainloop()
        def capture(*args):
            # Let queued drawing finish; the picture is for people to review.
            root.after(900,root.quit)
            root.mainloop()
            save_picture(*args)
        try:
            app=App(root,automatic_setup=False);app.lang="pl";app.theme="dark";app.refresh()
            print("App constructed",flush=True)
            settle();settle()
            left,top,right,bottom=primary_work_area(root)
            assert root.winfo_rootx() >= left and root.winfo_rooty() >= top
            assert root.winfo_rootx()+root.winfo_width() <= right
            assert root.winfo_rooty()+root.winfo_height() <= bottom
            for child in app.sidebar_footer.winfo_children():
                assert child.winfo_ismapped() and child.winfo_height()>1
                assert child.winfo_rooty()+child.winfo_height() <= root.winfo_rooty()+root.winfo_height()
            print("Startup geometry fits the Windows work area:",root.winfo_geometry(),(left,top,right,bottom),flush=True)
            app.defender_enabled.set(False)
            assert app.tabs.select()==str(app.start_tab)
            assert app.warning.winfo_reqwidth()<=app.warning.winfo_width()+2
            capture(root,out/"Start-ciemny.png","#0b101b")
            app.theme="light";app.refresh();settle();capture(root,out/"Start-jasny.png","#f6f7fa")
            for expected in ("system","light","dark"):
                app.change_theme(expected);settle();assert app.theme==expected
            # The gear menu: one button cycles the look, the language list opens on click.
            app.change_theme("system");app.toolbar_settings.invoke();settle();menu=app.settings_menu
            for expected in ("light","dark","system","light"):
                menu.rows[0].event_generate("<Return>",when="now") if root.focus_get() is menu.rows[0] else menu._next_theme()
                settle();assert app.theme==expected and menu.card is not None
            capture(root,out/"Menu-ustawien.png","#f6f7fa")
            menu._toggle_languages();settle();assert len(menu.rows)==19
            for row in menu.rows:assert row.winfo_rooty()+row.winfo_height()<=root.winfo_rooty()+root.winfo_height()
            capture(root,out/"Menu-jezyki.png","#f6f7fa")
            menu._pick("de");settle();assert menu.card is None and app.lang=="de"
            app.change_language("pl");app.toolbar_settings.invoke();settle();menu._leave(lambda:app.tabs.select(app.settings_tab))
            assert app.tabs.select()==str(app.settings_tab) and menu.card is None
            app.tabs.select(app.start_tab);app.theme="light";app.refresh()
            with patch("desktop.app.messagebox.askyesno",return_value=False):
                app.widgets["cert_toggle"].invoke()
            assert not app.cert.enabled and not app.cert_toggle_var.get()
            app.scam_text.insert("1.0","Mamo, to mój nowy numer. Wyślij mi pilnie kod BLIK, zaraz oddam.")
            app.tabs.select(app.scam_tab);app.check_scam();settle();capture(root,out/"Oszustwa.png","#f6f7fa")
            assert app.scam_outcome[0]=="danger"
            folder=Path(temp)/"Pobrane";folder.mkdir()
            (folder/"umowa.txt").write_text("Harmless Paker test",encoding="utf-8")
            (folder/"faktura.pdf.exe").write_bytes(b"MZ harmless"*50)
            assert app.start([folder.resolve()]);settle()
            deadline=time.monotonic()+20
            while app.running and time.monotonic()<deadline:
                settle();time.sleep(.02)
            assert not app.running and sorted(r.state for r in app.results)==["review","unknown"]
            settle();capture(root,out/"Wynik.png","#f6f7fa")
            app.phase="cancelled";app.refresh();app.resolved=set(range(len(app.results)));app.update_status();settle()
            capture(root,out/"Przerwany.png","#f6f7fa")
            app.phase="finished";app.resolved=set();app.refresh();settle()
            index=app.attention()[0]
            app.move_to_quarantine(index);settle()
            assert not (folder/"faktura.pdf.exe").exists() and not app.attention()
            app.tabs.select(app.scam_tab);app.clear_scam();app.site_guard.state="on";app.site_guard.next_check=float("inf")
            app.update_status();settle();app.scam_tab.canvas.yview_moveto(1);settle();capture(root,out/"Blokada.png","#f6f7fa")
            app.tabs.select(app.start_tab);settle();app.start_tab.canvas.yview_moveto(1);settle();capture(root,out/"Start-blokada.png","#f6f7fa")
            app.site_guard.refresh();app.update_status()
            for name,tab in (("Kwarantanna",app.quarantine_tab),("Historia",app.history_tab),("Dzieci",app.parental_tab),("Narzedzia",app.tools_tab),
                             ("Autostart",app.startup_tab),("Ustawienia",app.settings_tab),("Zaawansowane",app.engines_tab)):
                app.tabs.select(tab);settle();settle();capture(root,out/(name+".png"),"#f6f7fa")
            app.quarantine.restore(app.quarantine.items()[0].id)
            assert (folder/"faktura.pdf.exe").exists()
            mw,mh=root.minsize()
            root.geometry(f"{mw}x{mh}+{left}+{top}")
            # Exercise each locale and theme at the minimum permitted size.
            for lang in ("pl","en","de","fr","es","it","pt","nl","cs","sk","uk","ru","tr","zh"):
                app.lang=lang
                for theme in ("light","dark"):
                    app.theme=theme;app.refresh();settle()
                    assert root.title().startswith(app.tr("app_name"))
                    for button in app.tabs.buttons.values():
                        assert button.winfo_ismapped()
                    last=list(app.tabs.buttons.values())[-1]
                    # A clipped entry ends above the footer too, so its full height is checked.
                    assert last.winfo_height()>=last.winfo_reqheight(), (lang,last.winfo_height(),last.winfo_reqheight())
                    assert last.winfo_rooty()+last.winfo_height()<=app.sidebar_footer.winfo_rooty()
                    assert app.sidebar_footer.winfo_rooty()+app.sidebar_footer.winfo_height()<=root.winfo_rooty()+root.winfo_height()
                    if theme=="light":
                        for page in app.tabs.tabs():app.tabs.select(page);settle()
            if errors:raise RuntimeError("Tk callbacks failed: "+repr(errors))
        finally:
            root.destroy()
    print("Rendered real Polish UI in both themes; smoke test and 14-language checks passed")


if __name__=="__main__":
    main()
