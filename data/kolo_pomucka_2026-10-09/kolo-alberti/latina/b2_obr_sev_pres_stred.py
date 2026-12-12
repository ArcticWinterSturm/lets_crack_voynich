"""
Picture to the play "the seam across the centre" (b2_sev_pres_stred.py): the scan of the wheel of f57v with our
readings; a band over each single sign of ring 4 that stands under 171 of the row (s in quarter 1, y in quarter
2, s and l in quarter 4), a line from it through the centre to the other side, the borders of the quarters, and
a band over the items the seam of the text asks for in the quarter across: qokar (the only q of the wheel),
chedaiin (the only ch), the mark a.

Written to the folder of this file, nothing to the repository.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import math
import latlib
import f57v_reading as reading
import f57v_turntable as turntable
import theory_page_figures as figures
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont

HERE = Path(__file__).parent
PANEL = 900
MARGIN = 16
STEPS = 12
RAY_INK = "#1e88e5"
SIGN_INK = "#d81b60"
GOAL_INK = "#2e7d32"
BORDER_INK = "#444444"
FROM = (("s", 0), ("y", 1), ("l", 3))
GOALS = ((latlib.OUTER, "qokar"), (latlib.THIRD, "chedaiin"), (latlib.OUTER, "a"))


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = latlib.new_wheel()
    row = wheel.standing(latlib.ROW)
    shapes: list[str] = []
    for index in range(4):
        bound = ((row[index * 17 - 1].end + row[index * 17].start) / 2) % 360 if index else ((row[-1].end + row[0].start) / 2) % 360
        (x1, y1), (x2, y2) = point(bound, 0), point(bound, turntable.OUTER - MARGIN)
        shapes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BORDER_INK}" stroke-width="4" stroke-dasharray="18 14"/>')

    for text, quarter in FROM:
        index_sign = row[quarter * 17 + 13]
        sign = next(item for item in wheel.standing(latlib.INNER) if item.text == text and item.covers(index_sign.middle) or item.text == text and index_sign.covers(item.middle))
        shapes.append(band_over(latlib.INNER, sign, SIGN_INK))
        shapes.append(band_over(latlib.ROW, index_sign, "#fb8c00"))
        (x1, y1), (x2, y2) = point(sign.middle, figures.RING_INK[latlib.INNER][0] - MARGIN), point(sign.middle + 180, turntable.OUTER - MARGIN)
        shapes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RAY_INK}" stroke-width="7" stroke-opacity="0.75"/>')
        print(f"{text} of ring 4 under 171 of quarter {quarter + 1}: {sign.start:.1f} to {sign.end:.1f}; straight across the centre lies {(sign.middle + 180) % 360:.1f}")
        for name in (latlib.OUTER, latlib.THIRD, latlib.INNER):
            there = [item.shown for item in wheel.standing(name) if item.covers((sign.middle + 180) % 360)]
            print(f"    on that line, {name}: {' '.join(there) or 'nothing'}")

    for name, text in GOALS:
        goal = next(item for item in wheel.standing(name) if item.text == text)
        shapes.append(band_over(name, goal, GOAL_INK))
        print(f"{text} ({name}): {goal.start:.1f} to {goal.end:.1f}")

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")
    sheet = Image.new("RGB", (square.width + PANEL, square.height), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters = ImageFont.truetype(figures.MONO, 34), ImageFont.truetype(figures.MONO, 28)
    left, top = square.width + 30, 60
    for line, font, ink in (
        ("Seam across the middle (play, not measured)", title, "black"),
        ("", letters, "black"),
        ("orange    171 of the row (index)", letters, "#fb8c00"),
        ("pink      sign of the 4th ring under it", letters, SIGN_INK),
        ("blue      line from it across the middle", letters, RAY_INK),
        ("green     what the text starts with after that sign", letters, GOAL_INK),
        ("dashed    quadrant borders", letters, BORDER_INK),
        ("", letters, "black"),
        ("y (2nd quadrant) -> opposite 4th:", letters, "black"),
        ("   qokar, the only q of the wheel", letters, GOAL_INK),
        ("   (the line itself falls on sher and v)", letters, "black"),
        ("l (4th quadrant) -> opposite 2nd:", letters, "black"),
        ("   chedaiin, the only ch of the wheel,", letters, GOAL_INK),
        ("   right on the line", letters, GOAL_INK),
        ("s (1st quadrant) -> opposite 3rd:", letters, "black"),
        ("   mark a; on the line sh and okeey", letters, GOAL_INK),
        ("", letters, "black"),
        ("in the text: after -y starts q,", letters, "black"),
        ("after -l o or ch, after -s a", letters, "black"),
    ):
        pen.text((left, top), line, font=font, fill=ink)
        top += 50
    small = sheet.resize((sheet.width * 2 // 3, sheet.height * 2 // 3), Image.LANCZOS)
    small.save(HERE / "b2_sev_pres_stred.jpg", quality=88)
    print("b2_sev_pres_stred.jpg", small.size)


def band_over(name: str, item, ink: str) -> str:
    inner, outer = figures.RING_INK[name]
    span = (item.end - item.start) % 360
    angles = [item.start + span * step / STEPS for step in range(STEPS + 1)]
    outline = [point(angle, outer + MARGIN) for angle in angles] + [point(angle, inner - MARGIN) for angle in reversed(angles)]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in outline)}" fill="{ink}" fill-opacity="0.4" stroke="{ink}" stroke-width="5"/>'


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


if __name__ == "__main__":
    main()
