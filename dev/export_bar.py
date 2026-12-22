"""Draw the shared Paker top-bar pictures and the offline banner snapshot.

Same geometry as FlagButtons.cs in Paker programs. Run once after a change:
python dev/export_bar.py <path to the website repository>
"""
import io
import json
import math
from pathlib import Path
import sys

import cairocffi as cairo
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "shared/assets/bar"
ADS = ROOT / "shared/assets/ads"
CODES = ("pl", "en", "de", "fr", "es", "it", "pt", "nl", "cs", "sk", "uk", "ru", "tr", "zh")
INK = {"light": "#0f172a", "dark": "#f8fafc"}


def flag(c, code):
    def color(value):
        c.set_source_rgb(*(int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)))

    def rect(value, x, y, w, h):
        color(value); c.rectangle(x, y, w, h); c.fill()

    def bars(*values):
        for i, value in enumerate(values):
            rect(value, 0, 13.33 * i, 60, 13.5)

    def columns(*values):
        for i, value in enumerate(values):
            rect(value, 20 * i, 0, 20.5, 40)

    def disc(value, x, y, r):
        color(value); c.arc(x, y, r, 0, 2 * math.pi); c.fill()

    def line(value, width, *p):
        color(value); c.set_line_width(width); c.move_to(*p[:2]); c.line_to(*p[2:]); c.stroke()

    def polygon(value, *points):
        color(value); c.move_to(*points[0])
        for p in points[1:]:
            c.line_to(*p)
        c.close_path(); c.fill_preserve()

    def star(value, x, y, r):
        polygon(value, *[(x + (r * .4 if i % 2 else r) * math.cos(-math.pi / 2 + i * math.pi / 5),
                          y + (r * .4 if i % 2 else r) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)])
        c.new_path()

    if code == "pl": rect("#ffffff", 0, 0, 60, 20); rect("#dc143c", 0, 20, 60, 20)
    elif code == "en":
        rect("#012169", 0, 0, 60, 40)
        for value, width in (("#ffffff", 8), ("#c8102e", 3)):
            line(value, width, 0, 0, 60, 40); line(value, width, 60, 0, 0, 40)
        for value, width in (("#ffffff", 13), ("#c8102e", 7)):
            line(value, width, 30, 0, 30, 40); line(value, width, 0, 20, 60, 20)
    elif code == "de": bars("#000000", "#dd0000", "#ffce00")
    elif code == "fr": columns("#0055a4", "#ffffff", "#ef4135")
    elif code == "es": rect("#c60b1e", 0, 0, 60, 40); rect("#ffc400", 0, 10, 60, 20)
    elif code == "it": columns("#009246", "#ffffff", "#ce2b37")
    elif code == "pt": rect("#ff0000", 0, 0, 60, 40); rect("#006600", 0, 0, 24, 40); disc("#ffd400", 24, 20, 7); disc("#ffffff", 24, 20, 4)
    elif code == "nl": bars("#ae1c28", "#ffffff", "#21468b")
    elif code == "cs":
        rect("#ffffff", 0, 0, 60, 20); rect("#d7141a", 0, 20, 60, 20); polygon("#11457e", (0, 0), (34, 20), (0, 40)); c.new_path()
    elif code == "sk":
        bars("#ffffff", "#0b4ea2", "#ee1c25"); polygon("#ee1c25", (20, 9), (32, 9), (32, 22), (26, 30), (20, 22))
        color("#ffffff"); c.set_line_width(1.2); c.stroke()
        line("#ffffff", 2.2, 26, 12, 26, 25); line("#ffffff", 2.2, 22, 17, 30, 17)
    elif code == "uk": rect("#0057b7", 0, 0, 60, 20); rect("#ffd700", 0, 20, 60, 20)
    elif code == "ru": bars("#ffffff", "#0039a6", "#d52b1e")
    elif code == "tr": rect("#e30a17", 0, 0, 60, 40); disc("#ffffff", 27, 20, 10); disc("#e30a17", 30, 20, 8); star("#ffffff", 38, 20, 5)
    elif code == "zh":
        rect("#de2910", 0, 0, 60, 40); star("#ffde00", 22, 13, 7)
        for x, y in ((33, 5), (37, 11), (37, 18), (33, 24)):
            star("#ffde00", x, y, 2.2)


def picture(size, draw):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    draw(cairo.Context(surface))
    data = io.BytesIO(surface.write_to_png())
    return Image.open(data).convert("RGBA")


def flag_picture(code, size):
    def draw(c):
        scale = (size - 2) / 40
        c.save(); c.arc(size / 2, size / 2, size / 2 - 1, 0, 2 * math.pi); c.clip()
        c.translate(1, 1); c.scale(scale, scale); c.translate(-10, 0); flag(c, code); c.restore()
        c.arc(size / 2, size / 2, size / 2 - 1, 0, 2 * math.pi); c.set_line_width(max(1, size / 18))
        c.set_source_rgba(.52, .57, .64, .6); c.stroke()
    return picture(size, draw)


def icon(kind, size, ink):
    def draw(c):
        s = size / 24
        c.set_source_rgb(*(int(ink[i:i + 2], 16) / 255 for i in (1, 3, 5)))
        c.scale(s, s); c.set_line_width(1.8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        full = 2 * math.pi
        if kind == "light":
            c.arc(12, 12, 4, 0, full); c.fill()
            for i in range(8):
                a = i * math.pi / 4
                c.move_to(12 + 7 * math.cos(a), 12 + 7 * math.sin(a)); c.line_to(12 + 10 * math.cos(a), 12 + 10 * math.sin(a)); c.stroke()
        elif kind == "dark":
            c.push_group(); c.arc(12, 12, 8, 0, full); c.fill()
            c.set_operator(cairo.OPERATOR_CLEAR); c.arc(16.5, 9, 7.5, 0, full); c.fill(); c.pop_group_to_source(); c.paint()
        elif kind == "system":
            c.arc(12, 12, 9, 0, full); c.stroke(); c.arc(12, 12, 9, math.pi / 2, 1.5 * math.pi); c.close_path(); c.fill()
        elif kind == "auto":
            c.arc(12, 12, 9, 0, full); c.stroke(); c.move_to(3, 12); c.line_to(21, 12); c.stroke()
            c.save(); c.translate(12, 12); c.scale(.45, 1); c.arc(0, 0, 9, 0, full); c.restore(); c.stroke()
        else:
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            for i in range(8):
                t = i * math.pi / 4
                for radius, a in ((8, -.30), (10.6, -.19), (10.6, .19), (8, .30)):
                    c.line_to(12 + radius * math.cos(t + a), 12 + radius * math.sin(t + a))
            c.close_path(); c.arc(12, 12, 3.6, 0, full); c.fill()
    return picture(size, draw)


def own_path(url):
    return url.split("?")[0].removeprefix("https://jkusa87-art.github.io/").removeprefix("https://pakersoft.com/")


def main(site):
    for folder in (OUT, ADS):
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.iterdir():
            old.unlink()
    for code in CODES:
        flag_picture(code, 26).save(OUT / f"flag-{code}.png")
        flag_picture(code, 18).save(OUT / f"menu-{code}.png")
    for mode, ink in INK.items():
        for kind in ("system", "light", "dark", "settings"):
            icon(kind, 22, ink).save(OUT / f"{kind}-{mode}.png")
    icon("auto", 18, INK["light"]).save(OUT / "menu-auto.png")
    data = json.loads((site / "banners.json").read_text(encoding="utf-8"))
    for item in data["banners"]:
        Image.open(site / own_path(item["icon"])).convert("RGBA").resize((32, 32), Image.LANCZOS).save(ADS / (item["id"] + ".png"), optimize=True)
    (ADS / "banners.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    # Installer welcome picture: the approved animation on the family background.
    source = Image.open(ROOT / "web/security-anim.webp")
    for number in range(source.n_frames):
        source.seek(number)
        page = Image.new("RGB", (164, 314))
        for y in range(314):
            t = y / 313
            page.paste(tuple(round(a + (b - a) * t) for a, b in zip((255, 247, 237), (253, 220, 188))), (0, y, 164, y + 1))
        mark = source.convert("RGBA").resize((140, 140), Image.LANCZOS)
        page.paste(mark, (12, 87), mark)
        page.save(ROOT / f"installer/art/welcome-{number + 1}.bmp")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(strict=True))
