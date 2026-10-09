"""
Ring 1 over the four 171 of the row, cut upright and laid side by side: what the outer ring writes at 171 in
every quarter (okey, otey, okeey and the marks o k), and where the o of each stands against the ink of 171.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/ring1_over_171.py
"""

from __future__ import annotations

import cuts
import kolo
import math
import f57v_turntable as turntable
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

FOLDER = Path(__file__).parent / "vyrezy"
NUMBER = "171"
HALF_WIDE = 170
INNER = 850
OUTER = 1215
ZOOM = 3


def main() -> None:
    scan = Image.open(turntable.SCAN).convert("RGB")
    wheel = kolo.drawn_wheel()
    ring = kolo.placed_items(wheel, "prstenec1")
    cx, cy = turntable.CENTRE
    tiles = []
    for quarter, window in kolo.places_of(wheel, NUMBER):
        over = [item for item in ring if kolo.gap_between(item, window) <= 0]
        turned = scan.rotate(window.middle, resample=Image.BICUBIC, center=(cx, cy))
        box = (cx - HALF_WIDE, cy - OUTER, cx + HALF_WIDE, cy - INNER)
        cut = turned.crop(box)
        pen = ImageDraw.Draw(cut)
        for angle in (window.start, window.end):
            turn = math.radians(angle - window.middle)
            pen.line([(cx + INNER * math.sin(turn) - box[0], cy - INNER * math.cos(turn) - box[1]), (cx + OUTER * math.sin(turn) - box[0], cy - OUTER * math.cos(turn) - box[1])], fill=(0, 90, 220), width=1)
        said = " ".join(item.text for item in over)
        tiles.append((f"{quarter}. ctvrtina: {said}", cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS)))
        print(f"quarter {quarter}: 171 at {window.start:.2f} to {window.end:.2f}; ring 1 over it: " + "; ".join(f"{item.text} {item.start:.2f} to {item.end:.2f}" for item in over))

    cuts.sheet_of(tiles, across=4).save(FOLDER / "prstenec1_nad_171.png")


if __name__ == "__main__":
    main()
