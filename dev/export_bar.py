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
INK = {"light": "#0f172a", "dark": "#f8fafc"}


def picture(size, draw):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    draw(cairo.Context(surface))
    data = io.BytesIO(surface.write_to_png())
    return Image.open(data).convert("RGBA")


def gear(size, ink):
    def draw(c):
        s = size / 24
        c.set_source_rgb(*(int(ink[i:i + 2], 16) / 255 for i in (1, 3, 5)))
        c.scale(s, s); c.set_line_width(1.8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        full = 2 * math.pi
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
    for mode, ink in INK.items():
        gear(22, ink).save(OUT / f"settings-{mode}.png")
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
