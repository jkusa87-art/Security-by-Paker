"""Desktop appearance aligned with the PakerSoft website design tokens."""
import base64
from dataclasses import dataclass
import math
import os
import struct
import tkinter as tk
import zlib
from tkinter import ttk


FONT = "Segoe UI"


@dataclass(frozen=True)
class Palette:
    bg: str
    card: str
    line: str
    ink: str
    muted: str
    warm: str
    notice: str
    edge: str
    brand: str = "#f97316"
    hover: str = "#ea580c"
    on_brand: str = "#101828"
    danger: str = "#ef4444"
    review: str = "#f59e0b"
    success: str = "#10b981"
    danger_text: str = "#b91c1c"
    review_text: str = "#92400e"


LIGHT = Palette("#f6f7fa", "#ffffff", "#e1e6ee", "#101828", "#4b5870",
                "#fff7ed", "#9a3412", "#8491a4")
DARK = Palette("#0b101b", "#141b2a", "#263147", "#f3f6fb", "#b3bfd3",
               "#251b19", "#fdba74", "#64748b", danger_text="#fca5a5", review_text="#fcd34d")


def normalize_work_area(screen_width, screen_height, monitor, work):
    """Express a primary monitor's work area in the same units as Tk."""
    ml, mt, mr, mb = monitor
    wl, wt, wr, wb = work
    if not (ml <= wl < wr <= mr and mt <= wt < wb <= mb):
        raise ValueError("Invalid monitor work area")
    sx = screen_width / (mr - ml)
    sy = screen_height / (mb - mt)
    return (math.ceil((wl - ml) * sx), math.ceil((wt - mt) * sy),
            math.floor((wr - ml) * sx), math.floor((wb - mt) * sy))


def primary_work_area(root):
    """Query the taskbar-aware Windows work area without changing DPI settings."""
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    if root.tk.call("tk", "windowingsystem") == "win32":
        try:
            import ctypes
            from ctypes import wintypes

            class MonitorInfo(ctypes.Structure):
                _fields_ = [("cbSize", wintypes.DWORD),
                            ("rcMonitor", wintypes.RECT),
                            ("rcWork", wintypes.RECT),
                            ("dwFlags", wintypes.DWORD)]

            user32 = ctypes.WinDLL("user32", use_last_error=True)
            monitor_from_point = user32.MonitorFromPoint
            monitor_from_point.argtypes = [wintypes.POINT, wintypes.DWORD]
            monitor_from_point.restype = wintypes.HANDLE
            get_monitor_info = user32.GetMonitorInfoW
            get_monitor_info.argtypes = [wintypes.HANDLE, ctypes.POINTER(MonitorInfo)]
            get_monitor_info.restype = wintypes.BOOL
            info = MonitorInfo()
            info.cbSize = ctypes.sizeof(info)
            primary = monitor_from_point(wintypes.POINT(0, 0), 1)
            if primary and get_monitor_info(primary, ctypes.byref(info)) and info.dwFlags & 1:
                def rect(r):
                    return r.left, r.top, r.right, r.bottom
                return normalize_work_area(sw, sh, rect(info.rcMonitor), rect(info.rcWork))
        except (OSError, AttributeError, ValueError, ZeroDivisionError):
            pass
    # Reserve space for desktop panels even when a native query is unavailable.
    return (0, 0, sw, sh - min(48, sh // 8))


def fitted_window(area):
    """Client size, upper-left position and flexible minimum for a work area."""
    left, top, right, bottom = area
    available_w, available_h = right - left, bottom - top
    if min(available_w, available_h) <= 0:
        raise ValueError("Empty window work area")
    # Leave room for title bar, frame and a little breathing space.
    width = max(1, min(1120, available_w - 32))
    height = max(1, min(790, available_h - 52))
    x = left + max(0, (available_w - width - 12) // 2)
    y = top + min(8, max(0, available_h - height - 38))
    # The standard dashboard is intentionally not shrunk in both axes.
    # Compact displays get a wider minimum so their results remain readable.
    min_width = min(980 if height < 700 else 850, width)
    return width, height, x, y, min_width, min(700, height)


def palette(dark):
    return DARK if dark else LIGHT


def system_dark():
    """The Windows setting for apps; light where it cannot be read."""
    if os.name == "nt":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as key:
                return winreg.QueryValueEx(key,"AppsUseLightTheme")[0] == 0
        except OSError:
            pass
    return False


def scan_metrics(result_count, summary):
    """No inferred protection status. During scans incomplete counts stay unknown."""
    if summary is None:
        return (result_count, None, None, None) if result_count else (0, None, None, None)
    if summary["result_count"] != result_count:
        return (result_count, None, None, None)
    states = summary["state_counts"]
    return (result_count, states["detected"], states["review"], summary["limited_results"])


def metric_text(value):
    return "—" if value is None else f"{value:,}".replace(",", " ")


def dashboard_metrics(result_count, summary, running):
    """Idle zero means no observations; pending coverage is never a clean verdict."""
    if not result_count and not running and summary is None:
        return (0, 0, 0, 0)
    _, detected, review, limited = scan_metrics(result_count, summary)
    hashed = summary["hashed_files"] if summary and summary["result_count"] == result_count else None
    return (hashed, detected, review, limited)


def dashboard_status(phase, running, results, summary):
    """Presentation only. Green means ready, never system-wide protection."""
    if any(r.state == "detected" for r in results):
        return "detected", "danger"
    if running:
        return "scanning", "review"
    if phase == "ready" and not results:
        return "ui_ready", "success"
    if phase in ("cancelled", "incomplete"):
        return phase, "review"
    if summary and (summary["state_counts"]["unknown"] or summary["state_counts"]["review"]
                    or summary["limited_results"]):
        return phase, "review"
    if summary and phase=="finished" and summary["state_counts"]["no_detections"]:
        return phase, "success"
    return phase, "muted"


def blend(a, b, ratio):
    return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-ratio)+int(b[i:i+2],16)*ratio):02x}"
                         for i in (1,3,5))


def _png(w,h,pixel,stretch=(0,0)):
    """RGBA PNG from pixel(x,y)->(r,g,b,alpha 0..1). Used for smooth small art.

    stretch repeats the middle column and row. Tk paints a panel by tiling the
    middle of its image, so a small middle would need thousands of copies.
    """
    rows=[]
    for y in range(h):
        row=[]
        for x in range(w):
            r,g,b,a=pixel(x,y)
            row.append(bytes((r,g,b,round(max(0,min(1,a))*255))))
        row[w//2]*=1+stretch[0]
        rows.append(b"\0"+b"".join(row))
    rows[h//2:h//2+1]=[rows[h//2]]*(1+stretch[1])
    w,h=w+stretch[0],h+stretch[1]
    def chunk(kind,data):
        return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
    return base64.b64encode(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,6,0,0,0))
                            +chunk(b"IDAT",zlib.compress(b"".join(rows)))+chunk(b"IEND",b""))


def _rgb(value):
    return tuple(int(value[i:i+2],16) for i in (1,3,5))


def rounded_png(size,radius,fill,line,width=1.0,stretch=(0,0)):
    """Nine-slice source: an antialiased rounded rectangle with an outline."""
    inner,outer=_rgb(fill),_rgb(line)
    c=size/2
    def pixel(x,y):
        dx=max(abs(x+.5-c)-(c-radius),0)
        dy=max(abs(y+.5-c)-(c-radius),0)
        edge=radius-math.hypot(dx,dy)              # distance inside the border
        cover=max(0,min(1,edge+.5))
        mix=max(0,min(1,edge-width+.5))
        return (*(round(o*(1-mix)+i*mix) for i,o in zip(inner,outer)),cover)
    return _png(size,size,pixel,stretch)


def _distance(px,py,x1,y1,x2,y2):
    dx,dy=x2-x1,y2-y1
    t=max(0,min(1,((px-x1)*dx+(py-y1)*dy)/(dx*dx+dy*dy or 1)))
    return math.hypot(px-x1-t*dx,py-y1-t*dy)


class RoundedCard(ttk.Frame):
    """Rounded panel. tone: line (neutral), danger or review."""
    STYLES={"line":"Face.TFrame","danger":"FaceDanger.TFrame","review":"FaceReview.TFrame"}
    def __init__(self,parent,tone="line",**kwargs):
        super().__init__(parent,style=self.STYLES[tone],**kwargs)


def _circle(cx,cy,r,start=0,end=360,step=30):
    return tuple((cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in range(start,end+1,step))


class ControlArt:
    """Images for native ttk controls: icons, switches, buttons and cards.

    Images keep their names, so a theme change only replaces their pixels.
    """
    ICONS={
        "start":(((2,10),(10,3),(18,10)),((4.5,8.5),(4.5,17),(15.5,17),(15.5,8.5))),
        "scan":(_circle(8.5,8.5,5.5),((12.6,12.6),(17.5,17.5))),
        "scam":(((3,4),(17,4),(17,14),(10,14),(6,17.5),(6,14),(3,14),(3,4)),((10,6.5),(10,9)),((10,11.4),(10,11.5))),
        "quarantine":(((2.5,4),(17.5,4),(17.5,8),(2.5,8),(2.5,4)),((4,8),(4,17),(16,17),(16,8)),((8,11.5),(12,11.5))),
        "history":(_circle(10,10,7.5),((10,5.5),(10,10),(13,12))),
        "family":(_circle(7,5.5,2.8),((2,17),(2,13.5),(4,11),(10,11),(12,13.5),(12,17)),_circle(14.8,9.5,2),((14,13.6),(16.4,13.6),(18,15.4),(18,17))),
        "tools":(((3,17),(5,19),(13,11),(17,11),(19,7),(15,9),(12,6),(14,2),(10,4),(9,9),(3,17)),),
        "settings":(((3,5.5),(17,5.5)),((3,14.5),(17,14.5)),_circle(7,5.5,2.2),_circle(13,14.5,2.2)),
        "theme":(_circle(10,10,7.5),_circle(10,10,5.5,-90,90),_circle(10,10,3.5,-90,90),_circle(10,10,1.5,-90,90),((10,2.5),(10,17.5))),
        "language":(_circle(10,10,7.5),((2.5,10),(17.5,10)),tuple((10+3.2*math.cos(math.radians(a)),10+7.5*math.sin(math.radians(a))) for a in range(0,361,30))),
        "site":(((11.5,3),(17,3),(17,8.5)),((17,3),(9,11)),((8,5),(3,5),(3,17),(15,17),(15,12))),
    }

    def __init__(self,root,style):
        self.root,self.style=root,style
        self.images={}
        self.current=None
        self.built=False

    def image(self,name):
        if name not in self.images:self.images[name]=tk.PhotoImage(master=self.root)
        return self.images[name]

    def nav(self,name,active):
        return self.image("nav-"+name+("-on" if active else "-off"))

    def toggle_spec(self):
        return (str(self.image("toggleOff")),"disabled selected",str(self.image("toggleOnDisabled")),
                "disabled",str(self.image("toggleOffDisabled")),"selected",str(self.image("toggleOn")))

    def shield(self,color,back,mark):
        """Status badge: tinted disc, solid shield, white mark (check, !, or arrow)."""
        name="shield"+color+back+mark
        image=self.image(name)
        if not image.width():
            outline=((36,17),(52,23),(52,36),(48,46),(36,54),(24,46),(20,36),(20,23),(36,17))
            marks={"check":(((29,36),(34.5,41.5),(43.5,30.5)),),"alert":(((36,27),(36,37)),((36,43.6),(36,43.7))),
                   "down":(((36,27),(36,41)),((30.5,36),(36,41.5),(41.5,36))),"scan":(((30,36),(42,36)),((36,30),(36,42)))}[mark]
            lines=[(a,b) for path in marks for a,b in zip(path,path[1:])]
            edges=list(zip(outline,outline[1:]))
            disc=_rgb(blend(back,color,.14));solid=_rgb(color)
            def pixel(px,py):
                x,y=px+.5,py+.5
                inside=False
                for (x1,y1),(x2,y2) in edges:
                    if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1:inside=not inside
                near=min(_distance(x,y,*a,*b) for a,b in edges)
                s=max(0,min(1,(near if inside else -near)+1.5))
                m=max(0,min(1,2.4-min(_distance(x,y,*a,*b) for a,b in lines)))
                c=[d*(1-s)+v*s for d,v in zip(disc,solid)]
                c=[v*(1-m*s)+255*m*s for v in c]
                return (*map(round,c),max(0,min(1,36.5-math.hypot(x-36,y-36))))
            image.configure(data=_png(72,72,pixel))
        return image

    def _icon(self,name,color):
        rgb=_rgb(color)
        lines=[(a,b) for path in self.ICONS[name] for a,b in zip(path,path[1:])]
        def pixel(x,y):
            return (*rgb,1.35-min(_distance(x+.5,y+.5,*a,*b) for a,b in lines))
        return _png(20,20,pixel)

    def _faces(self,p):
        """style -> state -> (fill, outline). The empty state is the normal look."""
        soft=blend(p.card,p.edge,.10)
        off=blend(p.card,p.edge,.12)
        plain={"":(p.card,blend(p.card,p.edge,.75)),"disabled":(p.card,p.line),"active":(soft,p.edge),"focus":(p.card,p.brand)}
        return {
            "Plain":plain,
            "Accent":{"":(p.brand,p.brand),"disabled":(off,off),"active":(p.hover,p.hover),"focus":(p.brand,p.ink)},
            "Dark":{"":(p.ink,p.ink),"disabled":(off,off),"active":(blend(p.ink,p.card,.18),)*2,"focus":(p.ink,p.brand)},
            "Quiet":{"":(p.card,p.card),"active":(soft,soft),"focus":(p.card,p.brand)},
            "Nav":{"":(p.card,p.card),"active":(soft,soft),"focus":(p.card,p.brand)},
            "NavActive":{"":(p.warm,p.warm),"focus":(p.warm,p.brand)},
        }

    def _element(self,element,states,border):
        spec=[(state,self.image(element+"-"+state)) for state in ("disabled","active","focus") if state in states]
        self.style.element_create(element,"image",self.image(element+"-"),*spec,border=border,sticky="nsew",width=2*border+4,height=2*border+4)

    def apply(self,p):
        if p==self.current:return
        self.current=p
        for name in self.ICONS:
            self.nav(name,False).configure(data=self._icon(name,p.muted))
            self.nav(name,True).configure(data=self._icon(name,p.notice))
        for key,selected,disabled in (("toggleOff",False,False),("toggleOn",True,False),
                                     ("toggleOffDisabled",False,True),("toggleOnDisabled",True,True)):
            track=_rgb(blend(p.success if selected else p.edge,p.card,.55 if disabled else 0))
            def pixel(x,y,cx=26 if selected else 10):
                x,y=x+.5,y+.5
                knob=max(0,min(1,7.5-math.hypot(x-cx,y-10)))
                cover=10-math.hypot(max(10-x,x-26,0),y-10)
                return (*(round(t*(1-knob)+255*knob) for t in track),cover)
            self.image(key).configure(data=_png(44,20,pixel))   # 8 px gap before the label
        faces=self._faces(p)
        for name,states in faces.items():
            for state,(fill,line) in states.items():
                self.image("Face"+name+"-"+state).configure(data=rounded_png(28,9,fill,line,1.6 if state=="focus" else 1,(180,30)))
        for state,(fill,line) in {"":(p.card,p.line),"active":(blend(p.card,p.edge,.18),p.edge),"focus":(p.card,p.brand)}.items():
            self.image("FaceRound-"+state).configure(data=rounded_png(36,18,fill,line,1.6 if state=="focus" else 1))
        cards={"FaceLine":p.line,"FaceDangerCard":p.danger,"FaceReviewCard":p.review}
        for name,line in cards.items():
            self.image(name+"-").configure(data=rounded_png(36,14,p.card,line,1,(1200,400)))
        if not self.built:
            self.built=True
            for name,states in faces.items():self._element("Face"+name,states,10)
            for name in cards:self._element(name,{},15)
            self.style.element_create("FaceRound","image",self.image("FaceRound-"),("active",self.image("FaceRound-active")),
                                      ("focus",self.image("FaceRound-focus")),sticky="",width=36,height=36)
            self.style.layout("Round.TButton",[("FaceRound",{"sticky":"nsew","children":[("Button.label",{"sticky":""})]})])
            self.style.layout("TEntry",[("FacePlain",{"sticky":"nsew","children":[
                ("Entry.padding",{"sticky":"nsew","children":[("Entry.textarea",{"sticky":"nsew"})]})]})])
            self.style.layout("Field.TFrame",[("FacePlain",{"sticky":"nsew"})])
            content=[("Button.padding",{"sticky":"nsew","children":[("Button.label",{"sticky":"nsew"})]})]
            for style,face in (("TButton","Plain"),("CardButton.TButton","Plain"),("Header.TButton","Plain"),
                               ("Accent.TButton","Accent"),("Dark.TButton","Dark"),("Link.TButton","Quiet"),
                               ("Nav.TButton","Nav"),("NavActive.TButton","NavActive")):
                self.style.layout(style,[("Face"+face,{"sticky":"nsew","children":content})])
            for style,face in (("Face.TFrame","FaceLine"),("FaceDanger.TFrame","FaceDangerCard"),
                               ("FaceReview.TFrame","FaceReviewCard")):
                self.style.layout(style,[(face,{"sticky":"nsew"})])
            # Native checkbutton label accepts the state-dependent image and retains focus.
            self.style.layout("Card.TCheckbutton",[("Checkbutton.padding",{"sticky":"nsew","children":[
                ("Checkbutton.focus",{"sticky":"w","children":[("Checkbutton.label",{"sticky":"w"})]})
            ]})])


class SidebarPages(ttk.Frame):
    """Persistent pages with a Notebook-compatible navigation surface."""
    def __init__(self,parent,sidebar,art):
        super().__init__(parent)
        self.sidebar=sidebar
        self.art=art
        self.pages=[]
        self.icons={}
        self.buttons={}
        self.selected=None
        self.rowconfigure(0,weight=1)
        self.columnconfigure(0,weight=1)

    def add(self,page,icon=None,parent=None):
        """Without an icon the page has no button of its own and marks parent."""
        self.pages.append(page)
        if icon is None:
            self.icons[str(page)]=parent
            return
        self.icons[str(page)]=icon
        button=ttk.Button(self.sidebar,style="Nav.TButton",command=lambda:self.select(page),compound="left",image=self.art.nav(icon,False))
        button.pack(fill="x",pady=1)
        self.buttons[str(page)]=button
        button.bind("<Down>",lambda e:self.move(1))
        button.bind("<Up>",lambda e:self.move(-1))
        if self.selected is None:self.select(page)

    def tab(self,page,**options):
        self.buttons[str(page)].configure(**options)

    def tabs(self):
        return tuple(str(p) for p in self.pages)

    def select(self,page=None):
        if page is None:return str(self.selected)
        page=next(p for p in self.pages if str(p)==str(page))
        if self.selected is not None:self.selected.grid_remove()
        self.selected=page
        page.grid(row=0,column=0,sticky="nsew")
        current=str(page) if str(page) in self.buttons else str(self.icons[str(page)])
        for name,button in self.buttons.items():
            on=name==current
            button.configure(style="NavActive.TButton" if on else "Nav.TButton",image=self.art.nav(self.icons[name],on))
        self.event_generate("<<PageChanged>>")

    def move(self,step):
        names=list(self.buttons)
        current=str(self.selected) if str(self.selected) in names else str(self.icons[str(self.selected)])
        target=names[(names.index(current)+step)%len(names)]
        self.select(target)
        self.buttons[target].focus_set()
        return "break"


class ScrollPage(ttk.Frame):
    """Vertically scrollable page; the bar appears only when it is needed."""
    def __init__(self,parent):
        super().__init__(parent)
        self.canvas=tk.Canvas(self,highlightthickness=0,bd=0)
        self.bar=ttk.Scrollbar(self,orient="vertical",command=self.canvas.yview)
        self.canvas.pack(side="left",fill="both",expand=True)
        self.canvas.configure(yscrollcommand=self._moved)
        self.body=ttk.Frame(self.canvas)
        # A fixed width from the start: a page that was never shown would
        # otherwise follow its own text, which wraps to the page, endlessly.
        self.window=self.canvas.create_window(0,0,anchor="nw",window=self.body,width=700)
        self.canvas.bind("<Configure>",self._resize)
        self.body.bind("<Configure>",self._resize)
        self.needed=False

    def _resize(self,_event=None):
        width,height=self.canvas.winfo_width(),self.canvas.winfo_height()
        if width<10:return
        self.canvas.itemconfigure(self.window,width=width)
        need=self.body.winfo_reqheight()
        self.canvas.configure(scrollregion=(0,0,width,max(need,height)))
        needed=need>height+1
        if needed!=self.needed:
            self.needed=needed
            # Over the page's right margin: showing the bar must not change the
            # width, or text could wrap, fit again and flicker without end.
            if needed:self.bar.place(relx=1,rely=0,relheight=1,anchor="ne")
            else:
                self.bar.place_forget()
                self.canvas.yview_moveto(0)

    def _moved(self,first,last):
        self.bar.set(first,last)

    def wheel(self,event):
        if self.needed:
            self.canvas.yview_scroll(-2 if event.num==4 or event.delta>0 else 2,"units")
            return "break"
        return None

    def bind_wheel(self,widget=None):
        """Bind this page's own children only, never other windows."""
        widget=widget or self
        if not isinstance(widget,(tk.Text,ttk.Treeview,ttk.Combobox)):
            for name in ("<MouseWheel>","<Button-4>","<Button-5>"):widget.bind(name,self.wheel)
        for child in widget.winfo_children():self.bind_wheel(child)


def fill_wrap(label,margin=4,minimum=120):
    """Keep a label's line length equal to the width it is actually given."""
    def fit(event):
        width=max(minimum,event.width-margin)
        if int(str(label.cget("wraplength")) or 0)!=width:label.configure(wraplength=width)
    label.bind("<Configure>",fit)
    return label


def style_widgets(root, style, p, dark):
    """Colours and fonts shared by the main window and the separate vault window."""
    font = (FONT, 10)
    style.configure(".", background=p.bg, foreground=p.ink, font=font)
    style.configure("Title.TLabel", font=(FONT, 20, "bold"))
    style.configure("Sub.TLabel", foreground=p.muted)
    style.configure("Notice.TLabel", background=p.warm, foreground=p.notice, padding=(10, 6))
    for name in ("Face", "FaceDanger", "FaceReview"):
        style.configure(name + ".TFrame", background=p.bg)
    for name in ("Surface.TFrame", "Sidebar.TFrame", "Card.TFrame"):
        style.configure(name, background=p.card, borderwidth=0)
    for name, size, weight, color in (("Card", 10, "normal", p.ink), ("CardStrong", 10, "bold", p.ink),
                                      ("CardTitle", 12, "bold", p.ink), ("CardMuted", 10, "normal", p.muted),
                                      ("Hero", 18, "bold", p.ink), ("Brand", 12, "bold", p.ink),
                                      ("SideMuted", 9, "normal", p.muted), ("Danger", 10, "bold", p.danger_text),
                                      ("Review", 10, "bold", p.review_text), ("DangerHero", 15, "bold", p.danger_text),
                                      ("ReviewHero", 15, "bold", p.review_text), ("PlainHero", 15, "bold", p.ink),
                                      ("Good", 10, "bold", "#34d399" if dark else "#047857")):
        style.configure(name + ".TLabel", background=p.card, foreground=color, font=(FONT, size, weight))
    style.configure("Field.TFrame", background=p.card)
    style.configure("TSeparator", background=p.line)
    # Buttons: the face is an image, the colour behind it is the parent's.
    for name, color, pad, size, weight, back in (
            ("TButton", p.ink, (12, 5), 10, "normal", p.card), ("Header.TButton", p.ink, (6, 2), 9, "normal", p.card),
            ("Link.TButton", p.notice, (8, 4), 10, "bold", p.card), ("Accent.TButton", p.on_brand, (14, 6), 10, "bold", p.card),
            ("Dark.TButton", p.card, (16, 6), 10, "bold", p.card), ("Big.TButton", p.ink, (14, 11), 11, "bold", p.bg),
            ("Big.Accent.TButton", p.on_brand, (22, 11), 12, "bold", p.card)):
        style.configure(name, background=back, foreground=color, padding=pad, font=(FONT, size, weight), anchor="center")
        style.map(name, foreground=[("disabled", blend(p.muted, p.card, .25))], background=[])
    style.configure("Link.TButton", width=0)
    style.configure("Round.TButton", background=p.bg, padding=0, width=0)
    style.map("Round.TButton", background=[])
    for name, color, weight in (("Nav.TButton", p.ink, "normal"), ("NavActive.TButton", p.notice, "bold")):
        style.configure(name, background=p.card, foreground=color, padding=(4, 1), font=(FONT, 10, weight), anchor="w")
        style.map(name, foreground=[], background=[])
    style.configure("Card.TCheckbutton", background=p.card, foreground=p.ink, font=font, focuscolor=p.brand, padding=2)
    style.map("Card.TCheckbutton", background=[("active", p.card)], foreground=[("disabled", p.muted)])
    style.configure("Treeview", background=p.card, fieldbackground=p.card, foreground=p.ink, bordercolor=p.line,
                    lightcolor=p.line, darkcolor=p.line, font=font, rowheight=max(27, int(root.tk.call("tk", "scaling") * 22)))
    style.configure("Treeview.Heading", background=p.bg, foreground=p.muted, padding=7, relief="flat",
                    bordercolor=p.line, lightcolor=p.bg, darkcolor=p.bg, font=(FONT, 9, "bold"))
    style.map("Treeview.Heading", background=[("active", p.bg)])
    style.map("Treeview", background=[("selected", p.warm)], foreground=[("selected", p.ink)])
    field = dict(fieldbackground=p.card, foreground=p.ink, bordercolor=p.edge, lightcolor=p.card, darkcolor=p.card)
    style.configure("TCombobox", background=p.card, arrowcolor=p.muted, padding=5, selectbackground=p.card,
                    selectforeground=p.ink, **field)
    style.map("TCombobox", fieldbackground=[("readonly", p.card)], foreground=[("disabled", p.muted), ("readonly", p.ink)],
              background=[("active", p.card)], bordercolor=[("focus", p.brand)])
    style.configure("TEntry", padding=(6, 3), insertcolor=p.ink, background=p.card, selectbackground=p.warm,
                    selectforeground=p.ink, **field)
    for option, value in (("background", p.card), ("foreground", p.ink), ("selectBackground", p.warm), ("selectForeground", p.ink)):
        root.option_add("*TCombobox*Listbox." + option, value)
    style.configure("Horizontal.TProgressbar", background=p.brand, troughcolor=p.line, bordercolor=p.bg,
                    lightcolor=p.brand, darkcolor=p.brand, thickness=6)
    for name in ("Vertical.TScrollbar", "Horizontal.TScrollbar"):
        style.configure(name, background=blend(p.bg, p.edge, .6), troughcolor=p.bg, arrowcolor=p.muted, bordercolor=p.bg,
                        lightcolor=p.bg, darkcolor=p.bg, gripcount=0, relief="flat")
        style.map(name, background=[("active", p.edge)])
