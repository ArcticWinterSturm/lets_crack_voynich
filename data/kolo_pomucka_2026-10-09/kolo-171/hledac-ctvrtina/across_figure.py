"""
The line from the y under 171 through the centre of the wheel of f57v, drawn into the scan with our readings,
and what every single sign of ring 4 faces across the centre.

Faces     For every single sign of ring 4: the items of rings 1, 3 and 4 that the line from its middle
          through the centre crosses (the ink of the item, to within NEAR degrees), with the beaks (v, vs,
          vo) marked. How many of the signs face a beak, and which.
Picture   The scan with the readings; the line of RemoteFox from the s under 171 (first quarter) to sh, and
          the line from the y under 171 (second quarter), which ends on the v that closes ring 3; the three
          words that follow that v marked. Beside it the first line of f66r cut from its scan with its
          sign, and the two ends of the line of y cut large from the scan of the wheel.

Run from data/ (written beside this script):
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/across_figure.py
"""

from __future__ import annotations

import math
import common
import numpy as np
import f66r_figure as leaf
import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

HERE = Path(__file__).parent
PICTURE = HERE / "f57v_y_pres_stred.jpg"
BEAKS = ("v", "vs", "vo")
NEAR = 1.0
MARGIN = 16
STEPS = 12
PANEL = 900
Y_INK = "#1e88e5"
S_INK = "#8e8e8e"
SIGN_INK = "#d81b60"
BEAK_INK = "#fb8c00"
WORD_INK = "#2e7d32"
OPENING = ("daiin", "otey", "ofchey")


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    faces(found)

    ring_4 = [item for item in found if item.ring == "prstenec4"]
    ring_3 = [item for item in found if item.ring == "prstenec3"]
    y = next(item for item in ring_4 if item.text == "y" and item.quarter == 2 and item.place == 14)
    s = next(item for item in ring_4 if item.text == "s" and item.quarter == 1 and item.place == 14)
    sh = next(item for item in ring_3 if item.text == "sh")
    beak = next(item for item in ring_3 if item.text == "v")
    start = ring_3.index(beak)
    opening = [ring_3[(start + step) % len(ring_3)] for step in range(1, len(OPENING) + 1)]
    print(f"\ny of ring 4 stands at {y.start:.1f} to {y.end:.1f}; across the centre that is {(y.start + 180) % 360:.1f} to {(y.end + 180) % 360:.1f}; the v of ring 3 stands at {beak.start:.1f} to {beak.end:.1f}")
    print(f"s of ring 4 stands at {s.start:.1f} to {s.end:.1f}; across the centre that is {(s.start + 180) % 360:.1f} to {(s.end + 180) % 360:.1f}; the sh of ring 3 stands at {sh.start:.1f} to {sh.end:.1f}")
    print("after the v ring 3 reads: " + " ".join(item.text for item in opening))

    shapes = [line_across(s.middle, S_INK), line_across(y.middle, Y_INK)]
    shapes += [band_over(s, S_INK), band_over(sh, S_INK), band_over(y, SIGN_INK), band_over(beak, BEAK_INK)]
    shapes += [band_over(item, WORD_INK) for item in opening]

    items = reading.joined(turntable.ring_items())
    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")
    sheet = Image.new("RGB", (square.width + PANEL, square.height), "white")
    sheet.paste(square, (0, 0))
    panel(sheet, square.width + 30, np.asarray(scan), y, beak)
    sheet.save(PICTURE, quality=88)
    print(PICTURE, sheet.size)


def faces(found: list[common.Item]) -> None:
    singles = [item for item in found if item.ring == "prstenec4" and item.single]
    print("== what every single sign of ring 4 faces across the centre ==")
    facing_beak = []
    for item in singles:
        across = (item.middle + 180) % 360
        there = [other for other in found if (across - other.start + NEAR) % 360 <= (other.end - other.start) % 360 + 2 * NEAR]
        if any(other.text in BEAKS for other in there):
            facing_beak.append(item)
        print(f"  {item.text:<3} q{item.quarter} under place {item.place:>2} at {item.middle:5.1f}   across {across:5.1f}: " + ", ".join(f"ring {other.ring[-1]} {other.text}{' (beak)' if other.text in BEAKS else ''}" for other in there))
    beak_span = sum((item.end - item.start) % 360 + 2 * NEAR for item in found if item.text in BEAKS)
    print(f"  signs of ring 4 that face a beak: {len(facing_beak)} of {len(singles)} ({', '.join(f'{item.text} q{item.quarter}' for item in facing_beak)}); the beaks of rings 1, 3 and 4 with {NEAR:g} degree to each side take {beak_span:.0f} of 360 degrees")


def line_across(angle: float, ink: str) -> str:
    (x1, y1), (x2, y2) = point(angle, turntable.OUTER - MARGIN), point(angle + 180, turntable.OUTER - MARGIN)
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="7" stroke-opacity="0.75"/>'


def band_over(item: common.Item, ink: str) -> str:
    inner, outer = figures.RING_INK[item.ring]
    span = (item.end - item.start) % 360
    angles = [item.start + span * step / STEPS for step in range(STEPS + 1)]
    outline = [point(angle, outer + MARGIN) for angle in angles] + [point(angle, inner - MARGIN) for angle in reversed(angles)]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in outline)}" fill="{ink}" fill-opacity="0.35" stroke="{ink}" stroke-width="5"/>'


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def panel(sheet: Image.Image, left: int, scan: np.ndarray, y: common.Item, beak: common.Item) -> None:
    pen = ImageDraw.Draw(sheet)
    title, letters = ImageFont.truetype(figures.MONO, 32), ImageFont.truetype(figures.MONO, 26)
    top = 40
    for said, ink in (("Grey: RemoteFox's line,", S_INK), ("s under 171 (1st quadrant) -> sh", S_INK), ("", "black"), ("Blue: the same from y under 171", Y_INK), ("(2nd quadrant): ends at v,", Y_INK), ("which ends the 3rd ring.", Y_INK), ("After it stand daiin otey ofchey.", WORD_INK)):
        pen.text((left, top), said, font=title, fill=ink)
        top += 44

    top += 30
    pen.text((left, top), "Line 1 of f66r, sign y:", font=title, fill="black")
    top += 50
    row = leaf.read_rows()["radek"][0]
    cut = Image.open(leaf.SCAN).convert("RGB").crop((215, row.top - 100, 1010, row.bottom + 30))
    cut = cut.resize((PANEL - 60, round(cut.height * (PANEL - 60) / cut.width)), Image.LANCZOS)
    sheet.paste(cut, (left, top))
    top += cut.height + 10
    pen.text((left, top), "y   pdaiin   oteedy   opchedy", font=letters, fill="black")
    top += 70

    for said, names, middle, span, high in (("row (171 in the middle) and under it y of the 4th ring:", ("prstenec2", "prstenec3", "prstenec4"), y.middle, 20, 620), ("opposite: 3rd ring, v and after it daiin otey:", ("prstenec3",), beak.middle + 11, 19, 380)):
        pen.text((left, top), said, font=letters, fill="black")
        top += 38
        tile = unrolled(scan, names, middle, span)
        scale = min((PANEL - 60) / tile.width, high / tile.height)
        tile = tile.resize((round(tile.width * scale), round(tile.height * scale)), Image.LANCZOS)
        sheet.paste(tile, (left, top))
        top += tile.height + 24


def unrolled(scan: np.ndarray, names: tuple[str, ...], middle: float, span: float) -> Image.Image:
    """
    The rings named, from the outermost to the innermost, straightened round one angle: the outer edge at
    the top, the angle running to the right (after f57v_beaks_figure.unrolled).
    """
    cx, cy = turntable.CENTRE
    outer = max(turntable.CUTS[name][1] for name in names)
    inner = min(turntable.CUTS[name][0] for name in names)
    angles = np.deg2rad(np.arange(middle - span, middle + span, 0.02))
    radii = np.arange(outer + 12, inner - 12, -0.5)
    across = np.rint(cx + radii[:, None] * np.sin(angles)[None, :]).astype(int)
    down = np.rint(cy - radii[:, None] * np.cos(angles)[None, :]).astype(int)
    cut = Image.fromarray(scan[down.clip(0, scan.shape[0] - 1), across.clip(0, scan.shape[1] - 1)])
    wide = int(2 * span * np.pi / 180 * (inner + outer) / 2)
    return cut.resize((wide, outer - inner + 24), Image.LANCZOS)


if __name__ == "__main__":
    main()
