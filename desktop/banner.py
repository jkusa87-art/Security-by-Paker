"""Family banner at the bottom of the window: one Paker program per start.

The list comes from the PakerSoft website. It is refreshed only after the user
allowed automatic downloads; otherwise the snapshot shipped with the program is
used. The request carries no user data and clicks are not counted.
GPL-3.0-only.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import tkinter as tk
from tkinter import font as tkfont
import webbrowser

from shared.brand import APP_ID
from shared.feed_transport import download
from .appearance import palette, rounded_png

SITE = "https://pakersoft.com/"
SOURCE = SITE + "banners.json"
HOSTS = (SITE, "https://jkusa87-art.github.io/")
BUNDLED = Path(__file__).resolve().parents[1] / "shared/assets/ads"
LIST_LIMIT = 300_000
ICON_LIMIT = 200_000
HEIGHT = 44
FONT = "Segoe UI"
SEE = {"pl": "Zobacz", "en": "Open", "de": "Ansehen", "fr": "Voir", "es": "Ver", "it": "Vedi", "pt": "Ver", "nl": "Bekijken",
       "cs": "Zobrazit", "sk": "Zobraziť", "uk": "Переглянути", "ru": "Открыть", "tr": "Gör", "zh": "查看"}


def parse(raw, platform):
    """Only short plain texts and addresses of our own website are accepted."""
    data = json.loads(raw)
    result = []
    for item in data["banners"][:100]:
        try:
            name = item["id"]
            if name == APP_ID or platform not in item.get("platforms", [platform]):
                continue
            if not (isinstance(name, str) and name.isascii() and name.replace("-", "").isalnum() and len(name) < 60):
                continue
            titles = {k: str(v)[:80] for k, v in item["titles"].items()}
            texts = {k: str(v)[:120] for k, v in item["text"].items()}
            url = item["url"]
            if not titles.get("en") or not texts.get("en") or not url.startswith(HOSTS):
                continue
            icon = item.get("icon", "").split("?")[0]
            for host in HOSTS:
                icon = icon.removeprefix(host)
            if "://" in icon or ".." in icon or not icon.endswith(".png"):
                icon = ""
            result.append({"id": name, "titles": titles, "text": texts, "url": url, "icon": icon})
        except (KeyError, TypeError, AttributeError):
            continue
    return result


class Feed:
    def __init__(self, folder):
        self.folder = Path(folder) / "banners"
        self.platform = "windows" if os.name == "nt" else "linux"

    def items(self):
        for source in (self.folder / "banners.json", BUNDLED / "banners.json"):
            try:
                if source.stat().st_size <= LIST_LIMIT:
                    return parse(source.read_text(encoding="utf-8"), self.platform)
            except (OSError, ValueError, KeyError, TypeError):
                continue
        return []

    def turn(self):
        """Next program at each start."""
        path = self.folder / "turn.txt"
        try:
            number = int(path.read_text(encoding="ascii")[:6])
        except (OSError, ValueError):
            number = 0
        try:
            self.folder.mkdir(parents=True, exist_ok=True)
            path.write_text(str((number + 1) % 1000), encoding="ascii")
        except OSError:
            pass
        return number

    def picture(self, item):
        for path in (self.folder / (item["id"] + ".png"), BUNDLED / (item["id"] + ".png")):
            if path.is_file():
                return path
        return None

    def refresh(self, stop=None):
        """Runs in a worker thread. True when a new list was stored."""
        try:
            raw = download(SOURCE, LIST_LIMIT, stop=stop)
            fresh = parse(raw.decode("utf-8"), self.platform)
            if not fresh:
                return False
            self.folder.mkdir(parents=True, exist_ok=True)
            for item in fresh:
                # Known pictures are shipped with the program; fetch only new ones.
                if item["icon"] and self.picture(item) is None:
                    data = download(SITE + item["icon"], ICON_LIMIT, stop=stop)
                    if data.startswith(b"\x89PNG\r\n\x1a\n"):
                        (self.folder / (item["id"] + ".png")).write_bytes(data)
            temporary = self.folder / "banners.tmp"
            temporary.write_bytes(raw)
            temporary.replace(self.folder / "banners.json")
            return True
        except (OSError, ValueError, KeyError, TypeError):
            return False


class BannerBar(tk.Canvas):
    def __init__(self, parent, feed):
        super().__init__(parent, height=HEIGHT, highlightthickness=0, bd=0, cursor="hand2")
        self.feed = feed
        self.number = feed.turn()
        self.item = None
        self.icon = None
        self.hover = False
        self.lang, self.dark = "en", False
        self.bold = tkfont.Font(self, family=FONT, size=10, weight="bold")
        self.plain = tkfont.Font(self, family=FONT, size=10)
        self.bind("<Configure>", lambda _e: self.draw())
        self.bind("<Button-1>", lambda _e: self.open())
        self.bind("<Enter>", lambda _e: self.point(True))
        self.bind("<Leave>", lambda _e: self.point(False))
        self.reload()

    def reload(self):
        items = self.feed.items()
        self.item = items[self.number % len(items)] if items else None
        self.icon = None
        path = self.feed.picture(self.item) if self.item else None
        if path:
            try:
                image = tk.PhotoImage(master=self, file=str(path))
                self.icon = image.subsample(max(1, round(image.width() / 32)))
            except tk.TclError:
                pass
        self.draw()

    def show(self, lang, dark):
        self.lang, self.dark = lang, dark
        self.draw()

    def point(self, hover):
        self.hover = hover
        self.draw()

    def open(self):
        if self.item:
            webbrowser.open(self.item["url"])

    def draw(self):
        self.delete("all")
        p = palette(self.dark)
        self.configure(bg=p.card)
        width = self.winfo_width()
        self.create_line(0, 0, width, 0, fill=p.line)
        if not self.item or width < 60:
            return
        title = self.item["titles"].get(self.lang) or self.item["titles"]["en"]
        text = self.item["text"].get(self.lang) or self.item["text"]["en"]
        see = SEE.get(self.lang, SEE["en"])
        gap = 10
        sizes = [32 if self.icon else 0, self.bold.measure(title), self.plain.measure(text), self.bold.measure(see) + 28]
        if sum(sizes) + 3 * gap > width - 24:
            text, sizes[2] = "", 0  # a narrow window keeps the name and the button
        x = max(12, (width - sum(sizes) - gap * (sum(s > 0 for s in sizes) - 1)) // 2)
        middle = HEIGHT // 2 + 1
        if self.icon:
            self.create_image(x, middle, image=self.icon, anchor="w")
            x += sizes[0] + gap
        self.create_text(x, middle, text=title, font=self.bold, fill=p.ink, anchor="w")
        x += sizes[1] + gap
        if text:
            self.create_text(x, middle, text=text, font=self.plain, fill=p.muted, anchor="w")
            x += sizes[2] + gap
        self.pill = tk.PhotoImage(master=self, data=rounded_png(28, 14, p.brand if self.hover else p.card, p.brand, 2, (sizes[3] - 28, 0)))
        self.create_image(x, middle, image=self.pill, anchor="w")
        self.create_text(x + sizes[3] // 2, middle, text=see, font=self.bold, fill=p.on_brand if self.hover else p.ink)
