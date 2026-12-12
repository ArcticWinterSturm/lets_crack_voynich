"""
Picture of the wheel of f57v with ring 3 turned a quarter back (its beak under the y of the third quarter of
the row), straightened over the fourth quarter: what then stands on one ray in rings 1, 3 and 4.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import kvlib

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
BANDS = [("prstenec1", 1065, 1195), ("prstenec2", 865, 990), ("prstenec3", 655, 795), ("prstenec4", 500, 615)]
SAID = {"prstenec1": "ring 1", "prstenec2": "row", "prstenec3": "ring 3, turned", "prstenec4": "ring 4"}
PER_DEGREE = 15
LABEL = 30
LEFT = 10


def strip(pixels: np.ndarray, first: float, span: float, inner: float, outer: float, turn: float) -> Image.Image:
    cx, cy = kvlib.CENTRE
    wide, tall = round(span * PER_DEGREE), round(outer - inner)
    angle = np.radians(first - turn + span * (np.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (outer - inner) * (np.arange(tall) + 0.5) / tall)[:, None]
    column = np.rint(cx + radius * np.sin(angle)).astype(int)
    line = np.rint(cy - radius * np.cos(angle)).astype(int)
    on_scan = (column >= 0) & (column < pixels.shape[1]) & (line >= 0) & (line < pixels.shape[0])
    band = np.full((tall, wide, 3), 255, dtype=np.uint8)
    band[on_scan] = pixels[line[on_scan], column[on_scan]]
    return Image.fromarray(band)


def figure(first: float, span: float, turn: float, frames: list[tuple[str, float, float, str]], rays: list[tuple[float, float, str, str]], title: str, out: str) -> None:
    pixels = np.asarray(Image.open(kvlib.SCAN).convert("RGB"))
    made = kvlib.wheel()
    made.turn("prstenec3", turn)
    font = ImageFont.truetype(MONO, 19)
    small = ImageFont.truetype(MONO, 16)
    tops = {}
    y = 44
    for name, inner, outer in BANDS:
        tops[name] = y + LABEL
        y += LABEL + (outer - inner) + 6
    foot = 30 + 24 * len(rays)
    sheet = Image.new("RGB", (LEFT * 2 + round(span * PER_DEGREE), y + foot), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    pen.text((LEFT, 8), title, fill="#000000", font=font)

    def across(angle: float) -> float:
        return LEFT + ((angle - first) % 360) * PER_DEGREE

    for name, inner, outer in BANDS:
        band = strip(pixels, first, span, inner, outer, turn if name == "prstenec3" else 0.0)
        sheet.paste(band, (LEFT, tops[name]))
        pen.text((LEFT + 4, tops[name] - LABEL + 2), SAID[name], fill="#777777", font=small)
        for item in made.standing(name):
            where = (item.middle - first) % 360
            if not 0.5 < where < span - 0.5:
                continue
            numbered = item.text.rstrip("v?").isdigit()
            colour = "#7b1fa2" if numbered else "#b00000" if len(item.text.rstrip("?")) <= 2 else "#0b2a8a"
            pen.text((across(item.middle), tops[name] - 5), item.shown, fill=colour, font=font, anchor="ms")
    for low, high, colour, _ in rays:
        box = (across(low), tops["prstenec1"] - 2, across(high), tops["prstenec4"] + (BANDS[3][2] - BANDS[3][1]) + 2)
        shade = Image.new("RGBA", sheet.size, (0, 0, 0, 0))
        ImageDraw.Draw(shade).rectangle(box, fill=tuple(int(colour[i : i + 2], 16) for i in (1, 3, 5)) + (46,))
        sheet.paste(Image.alpha_composite(sheet.convert("RGBA"), shade).convert("RGB"))
        pen = ImageDraw.Draw(sheet)
        pen.rectangle(box, outline=colour, width=2)
    for name, low, high, colour in frames:
        inner, outer = next((i, o) for n, i, o in BANDS if n == name)
        pen.rectangle((across(low) - 3, tops[name] + 3, across(high) + 3, tops[name] + (outer - inner) - 3), outline=colour, width=4)
    for at, (_, _, colour, said) in enumerate(rays):
        pen.rectangle((LEFT, y + 10 + 24 * at, LEFT + 26, y + 26 + 24 * at), fill=colour)
        pen.text((LEFT + 36, y + 9 + 24 * at), said, fill="#000000", font=small)
    sheet.save(kvlib.HERE / out, quality=90)
    print(out, sheet.size)


if __name__ == "__main__":
    turn = -86.5
    frames = [
        ("prstenec3", 205.9, 209.1, "#e6007e"),
        ("prstenec2", 206.25, 208.0, "#e6007e"),
        ("prstenec1", 281.6, 287.4, "#00a651"),
        ("prstenec3", 281.6, 285.8, "#00a651"),
        ("prstenec3", 219.2, 255.4, "#1565c0"),
        ("prstenec1", 222.3, 231.45, "#00838f"),
        ("prstenec4", 228.85, 243.85, "#00838f"),
        ("prstenec4", 248.85, 269.0, "#00838f"),
    ]
    rays = [
        (251.85, 257.95, "#ff8c00", "ray p (place 9): d o l / ofchey / oteeody  = words of the line with the sign f: tocpheey dol kchody qokeody"),
        (297.3, 302.2, "#7b1fa2", "ray 172: saiin / 172 / l o / o  = the word of the column saiin with the signs o 172 l"),
    ]
    figure(198.0, 124.0, turn, frames, rays, "f57v: third ring a quarter of the wheel back (beak under the y of the third quadrant); sector over the fourth quadrant of the row", "obr_ctvrt_zpet.jpg")
