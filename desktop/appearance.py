"""Desktop appearance aligned with the PakerSoft website design tokens."""
from dataclasses import dataclass
import math
import tkinter as tk
from tkinter import ttk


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
    on_brand: str = "#110b04"
    danger: str = "#ef4444"
    review: str = "#f59e0b"
    success: str = "#10b981"
    danger_text: str = "#b91c1c"
    review_text: str = "#92400e"


LIGHT = Palette("#f8fafc", "#ffffff", "#e2e8f0", "#0f172a", "#475569",
                "#fff7ed", "#9a3412", "#8491a4")
DARK = Palette("#0b1120", "#111827", "#1f2937", "#f8fafc", "#94a3b8",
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


class RoundedCard(ttk.Frame):
    """Rounded panel drawn behind ordinary native controls (no image theme)."""
    def __init__(self,parent,**kwargs):
        super().__init__(parent,style="RoundCard.TFrame",**kwargs)
        self.colors=LIGHT
        self.back=tk.Canvas(self,bd=0,highlightthickness=0,takefocus=False)
        self.back.place(x=0,y=0,relwidth=1,relheight=1,bordermode="outside")
        self.back.tk.call("lower",self.back._w)
        self.back.bind("<Configure>",self.render)
        self.last_render=None

    def apply(self,p):
        self.colors=p
        self.render()

    def render(self,_event=None):
        p=self.colors
        w,h=self.back.winfo_width(),self.back.winfo_height()
        if (w,h,p)==self.last_render:return
        self.last_render=(w,h,p)
        self.back.configure(bg=p.bg)
        self.back.delete("all")
        if min(w,h)<4:return
        r=min(12,w//2,h//2)
        points=(r,1,w-r,1,w-1,1,w-1,r,w-1,h-r,w-1,h-1,w-r,h-1,r,h-1,1,h-1,1,h-r,1,r,1,1)
        self.back.create_polygon(points,smooth=True,splinesteps=20,fill=p.card,outline=p.line,width=1)


def _paint_raster(image,w,h,pixel):
    image.configure(width=w,height=h)
    image.blank()
    for y in range(h):
        run=[]
        start=0
        for x in range(w+1):
            color=pixel(x,y) if x<w else None
            if color:
                if not run:start=x
                run.append(color)
            elif run:
                image.put("{"+" ".join(run)+"}",(start,y))
                run=[]


def _distance(px,py,x1,y1,x2,y2):
    dx,dy=x2-x1,y2-y1
    t=max(0,min(1,((px-x1)*dx+(py-y1)*dy)/(dx*dx+dy*dy or 1)))
    return math.hypot(px-x1-t*dx,py-y1-t*dy)


class ControlArt:
    """Small raster images on native ttk controls, independent of panel geometry."""
    PATHS=(
        (((4,5),(10,2),(16,5),(15,12),(10,17),(5,12),(4,5)),),
        (((2,6),(10,2),(18,6),(10,10),(2,6)),((2,10),(10,14),(18,10)),((2,14),(10,18),(18,14))),
        (((3,17),(5,19),(13,11),(17,11),(19,7),(15,9),(12,6),(14,2),(10,4),(9,9),(3,17)),),
        (((10,1),(12,4),(15,3),(16,6),(19,8),(17,11),(18,14),(14,15),(12,19),(9,17),(6,18),(5,15),(2,12),(4,9),(2,6),(6,5),(7,2),(10,1)),),
    )

    def __init__(self,root,style):
        self.root,self.style=root,style
        self.images={}
        self.current=None
        self.built=False

    def image(self,name):
        if name not in self.images:self.images[name]=tk.PhotoImage(master=self.root)
        return self.images[name]

    def nav(self,index,active):
        return self.image("navIcon"+str(index)+("on" if active else "off"))

    def toggle_spec(self):
        return (str(self.image("toggleOff")),"disabled selected",str(self.image("toggleOnDisabled")),
                "disabled",str(self.image("toggleOffDisabled")),"selected",str(self.image("toggleOn")))

    def apply(self,p):
        if p==self.current:return
        self.current=p
        for i,paths in enumerate(self.PATHS):
            for active in (False,True):
                ink=p.on_brand if active else p.muted
                lines=[(a,b) for path in paths for a,b in zip(path,path[1:])]
                def pixel(x,y):
                    if any(_distance(x,y,*a,*b)<.9 for a,b in lines):return ink
                    if i==3 and abs(math.hypot(x-10,y-10)-3)<.8:return ink
                    return None
                _paint_raster(self.nav(i,active),20,20,pixel)
        for key,selected,disabled in (("toggleOff",False,False),("toggleOn",True,False),
                                     ("toggleOffDisabled",False,True),("toggleOnDisabled",True,True)):
            track=p.success if selected else p.edge
            if disabled:track=blend(track,p.card,.6)
            def pixel(x,y):
                if math.hypot(x-(24 if selected else 9),y-9.5)<=6.8:return p.card if selected else p.ink
                if math.hypot(max(9-x,x-24,0),y-9.5)<=9.5:return track
                return None
            _paint_raster(self.image(key),34,20,pixel)
        # Native checkbutton label accepts the state-dependent image and retains focus.
        if not self.built:
            self.style.layout("Card.TCheckbutton",[("Checkbutton.padding",{"sticky":"nsew","children":[
                ("Checkbutton.focus",{"sticky":"w","children":[("Checkbutton.label",{"sticky":"w"})]})
            ]})])
            self.built=True


class SidebarPages(ttk.Frame):
    """Four persistent pages with a Notebook-compatible navigation surface."""
    def __init__(self,parent,sidebar,art):
        super().__init__(parent)
        self.sidebar=sidebar
        self.art=art
        self.pages=[]
        self.buttons={}
        self.selected=None
        self.rowconfigure(0,weight=1)
        self.columnconfigure(0,weight=1)

    def add(self,page):
        self.pages.append(page)
        button=ttk.Button(self.sidebar,style="Nav.TButton",command=lambda:self.select(page),compound="left",image=self.art.nav(len(self.pages)-1,False))
        button.pack(fill="x",pady=3)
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
        for i,p in enumerate(self.pages):
            self.buttons[str(p)].configure(style="NavActive.TButton" if p==page else "Nav.TButton",image=self.art.nav(i,p==page))
        self.event_generate("<<PageChanged>>")

    def move(self,step):
        self.select(self.pages[(self.pages.index(self.selected)+step)%len(self.pages)])
        self.buttons[str(self.selected)].focus_set()
        return "break"


def draw_icon(canvas,name,color,bg):
    """Small vector strokes on Tk canvas, not external assets."""
    canvas.delete("all")
    canvas.configure(bg=bg)
    if name=="shield":
        canvas.create_polygon(16,3,27,8,26,18,23,24,16,29,9,24,6,18,5,8,
                              outline=color,fill="",width=2,joinstyle="round")
    elif name=="layers":
        for y in (8,15,22):
            canvas.create_line(5,y,16,y-5,27,y,16,y+5,5,y,fill=color,width=2,joinstyle="round")
    elif name=="tools":
        canvas.create_line(7,26,21,12,fill=color,width=3,capstyle="round")
        canvas.create_arc(15,3,29,17,start=40,extent=280,style="arc",outline=color,width=2)
    elif name=="gear":
        canvas.create_oval(8,8,24,24,outline=color,width=2)
        canvas.create_oval(13,13,19,19,outline=color,width=2)
        for a in range(0,360,45):
            t=math.radians(a)
            canvas.create_line(16+10*math.cos(t),16+10*math.sin(t),16+13*math.cos(t),16+13*math.sin(t),fill=color,width=2)
