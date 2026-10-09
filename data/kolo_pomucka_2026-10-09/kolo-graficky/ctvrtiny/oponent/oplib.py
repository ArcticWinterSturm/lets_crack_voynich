"""
Helpers of the opponent of the direction "quarters as four rule sets": the wheel of f57v straightened from the
scan with every ring turned by itself, so that what stands over what is read from the ink and not from the
table of angles.
"""

from __future__ import annotations

import numpy as np
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

HERE = Path(__file__).parent
SCAN = Path("scans/f57v.jpg")
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
BANDS = {"prstenec1": (1040, 1215), "prstenec2": (850, 1000), "prstenec3": (648, 805), "prstenec4": (495, 625)}
SAID = {"prstenec1": "1. prstenec", "prstenec2": "řada", "prstenec3": "3. prstenec", "prstenec4": "4. prstenec"}
LABEL = 26
LEFT = 10


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def scan_pixels() -> np.ndarray:
    return np.asarray(Image.open(SCAN).convert("RGB"))


def straightened(pixels: np.ndarray, first: float, span: float, inner: float, outer: float, turn: float, per_degree: float) -> Image.Image:
    """
    The band between two radii from the angle first on, clockwise, as a strip; the band is taken as if its ring
    were turned by turn degrees clockwise (the ink that stands at an angle a on the scan is drawn at a + turn).
    """
    cx, cy = turntable.CENTRE
    wide, tall = round(span * per_degree), round(outer - inner)
    angle = np.radians(first - turn + span * (np.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (outer - inner) * (np.arange(tall) + 0.5) / tall)[:, None]
    column = np.rint(cx + radius * np.sin(angle)).astype(int)
    line = np.rint(cy - radius * np.cos(angle)).astype(int)
    on_scan = (column >= 0) & (column < pixels.shape[1]) & (line >= 0) & (line < pixels.shape[0])
    band = np.full((tall, wide, 3), 255, dtype=np.uint8)
    band[on_scan] = pixels[line[on_scan], column[on_scan]]
    return Image.fromarray(band)


def sector(
    pixels: np.ndarray,
    first: float,
    span: float,
    turns: dict[str, float],
    title: str,
    out: Path,
    rays: tuple[tuple[float, str], ...] = (),
    frames: tuple[tuple[str, float, float, str], ...] = (),
    per_degree: float = 22,
    rings: tuple[str, ...] = RINGS,
    notes: tuple[str, ...] = (),
) -> None:
    """
    The sector of the wheel straightened ring under ring, each ring turned by its own turn, with the reading of
    the virtual wheel over every item, a ruler of degrees, rays (angle, colour) drawn through all the rings and
    frames (ring, from, to, colour) round places of one ring; the angles of rays and frames are those of the
    turned wheel.
    """
    made = wheel()
    for name, turn in turns.items():
        made.turn(name, turn)

    font = ImageFont.truetype(MONO, 17)
    small = ImageFont.truetype(MONO, 13)
    tops = {}
    y = 40
    for name in rings:
        inner, outer = BANDS[name]
        tops[name] = y + LABEL
        y += LABEL + (outer - inner) + 4

    ruler = y
    foot = 26 + 20 * len(notes)
    sheet = Image.new("RGB", (LEFT * 2 + round(span * per_degree), y + 22 + foot), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    pen.text((LEFT, 8), title, fill="#000000", font=font)

    def across(angle: float) -> float:
        return LEFT + ((angle - first) % 360) * per_degree

    for name in rings:
        inner, outer = BANDS[name]
        turn = turns.get(name, 0.0)
        sheet.paste(straightened(pixels, first, span, inner, outer, turn, per_degree), (LEFT, tops[name]))
        said = SAID[name] + (f", otočený o {turn:+.1f}°" if turn else "")
        pen.text((LEFT + 4, tops[name] - LABEL + 1), said, fill="#777777", font=small)
        for item in made.standing(name):
            where = (item.middle - first) % 360
            if not 0.3 < where < span - 0.3:
                continue

            numbered = item.text.rstrip("v?").isdigit()
            colour = "#7b1fa2" if numbered else "#b00000" if len(item.text.rstrip("?")) <= 2 else "#0b2a8a"
            pen.text((across(item.middle), tops[name] - 4), item.shown, fill=colour, font=font, anchor="ms")

    step = 1 if span <= 40 else 5
    degree = int(first // step * step)
    while (degree - first) % 360 <= span or degree < first:
        if 0 <= (degree - first) % 360 <= span and degree >= first - 0.01:
            x = across(degree)
            pen.line((x, ruler, x, ruler + 6), fill="#000000")
            if degree % (5 if step == 1 else 10) == 0:
                pen.text((x, ruler + 7), str(degree % 360), fill="#000000", font=small, anchor="ma")
        degree += step
        if degree > first + span + step:
            break

    bottom = tops[rings[-1]] + (BANDS[rings[-1]][1] - BANDS[rings[-1]][0])
    for angle, colour in rays:
        x = across(angle)
        pen.line((x, tops[rings[0]] - 2, x, bottom + 2), fill=colour, width=2)

    for name, low, high, colour in frames:
        inner, outer = BANDS[name]
        pen.rectangle((across(low) - 2, tops[name] + 2, across(high) + 2, tops[name] + (outer - inner) - 2), outline=colour, width=3)

    for at, note in enumerate(notes):
        pen.text((LEFT, ruler + 26 + 20 * at), note, fill="#000000", font=small)

    sheet.save(out, quality=92)
    print(out.name, sheet.size)
