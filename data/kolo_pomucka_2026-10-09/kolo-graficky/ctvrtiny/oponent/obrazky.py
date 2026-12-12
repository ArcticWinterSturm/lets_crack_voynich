"""
Two pictures of the opponent of the direction "quarters as four rule sets" (f57v):

obr_k1_presne.jpg       ring 3 turned so that its beak stands under the y of the third quarter of the row (the
                        position of the candidate K1), straightened over the fourth quarter, with what stands
                        there and what does not.
obr_ctvrtiny_delka.jpg  the four repetitions of the row straightened at one scale, each from its first sign:
                        they are not of one length, so a stiff quarter turn does not keep the places.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import oplib

GREEN = "#00a651"
RED = "#d00000"
ORANGE = "#ff8c00"
VIOLET = "#7b1fa2"
PINK = "#e6007e"
PER_DEGREE = 15


def main() -> None:
    pixels = oplib.scan_pixels()
    made = oplib.wheel()
    beak = [item for item in made.standing("prstenec3") if item.text == "v"][0]
    third_y = [item for item in made.standing("prstenec2") if item.text == "y"][2]
    back = (third_y.middle - beak.middle + 180) % 360 - 180

    frames = (
        ("prstenec2", third_y.start, third_y.end, PINK),
        ("prstenec3", (beak.start + back) % 360, (beak.end + back) % 360, PINK),
        ("prstenec1", 281.6, 287.4, GREEN),
        ("prstenec3", 281.3, 287.2, GREEN),
        ("prstenec4", 298.85, 302.35, GREEN),
        ("prstenec3", 299.6, 302.1, GREEN),
        ("prstenec2", 251.85, 257.95, ORANGE),
        ("prstenec3", 245.6, 247.9, ORANGE),
        ("prstenec2", 297.3, 300.0, VIOLET),
        ("prstenec2", 308.55, 310.1, VIOLET),
        ("prstenec2", 312.95, 314.7, VIOLET),
        ("prstenec1", 297.55, 306.1, VIOLET),
    )
    notes = (
        f"pink: beak of ring 3 under the y of the third quadrant, turn {back:+.2f}°",
        "green, fits: o k (ring 1) above ok of the word okeeod; o of ring 4 under the o of the pair l o",
        "red line, does not fit: under the beak of ring 1 stands the left leg of the k of the word lkeeol; the mark o is 7° earlier, the o of the word lkeeol 5° further",
        "orange, does not fit: the f of the word ofchey stands under the gap between k and m, one place before the p of the row",
        "violet: 172 | o l are three neighboring signs of the row across the start line and saiin stands above the first of them; no turning is needed for that",
    )
    oplib.sector(
        pixels,
        203,
        119,
        {"prstenec3": back},
        "f57v, candidate K1: third ring with the beak under the y of the third quadrant, sector over the fourth quadrant of the row",
        oplib.HERE / "obr_k1_presne.jpg",
        rays=((309.15, RED),),
        frames=frames,
        per_degree=PER_DEGREE,
        notes=notes,
    )
    lengths(pixels, made)


def lengths(pixels, made) -> None:
    row = made.standing("prstenec2")
    font = ImageFont.truetype(oplib.MONO, 17)
    small = ImageFont.truetype(oplib.MONO, 14)
    inner, outer = oplib.BANDS["prstenec2"]
    tall = outer - inner
    span = 100
    sheet = Image.new("RGB", (oplib.LEFT * 2 + 130 + span * PER_DEGREE, 46 + 4 * (tall + 30) + 50), "#ffffff")
    pen = ImageDraw.Draw(sheet)
    pen.text((oplib.LEFT, 8), "f57v: the four repetitions of the row at one scale, each from its first sign", fill="#000000", font=font)
    left = oplib.LEFT + 130
    ends = []
    for quarter in range(4):
        signs = row[quarter * 17 : quarter * 17 + 17]
        first, last = signs[0].start, signs[-1].end
        length = (last - first) % 360
        top = 46 + quarter * (tall + 30) + 24
        sheet.paste(oplib.straightened(pixels, first, span, inner, outer, 0.0, PER_DEGREE), (left, top))
        pen.text((oplib.LEFT, top + tall // 2 - 20), f"quadrant {quarter + 1}", fill="#000000", font=font)
        pen.text((oplib.LEFT, top + tall // 2 + 2), f"{length:.1f}°", fill=RED, font=font)
        for sign in signs:
            across = left + ((sign.middle - first) % 360) * PER_DEGREE
            numbered = sign.text.rstrip("v?").isdigit()
            pen.text((across, top - 4), sign.shown, fill=VIOLET if numbered else "#b00000", font=small, anchor="ms")
        end = left + length * PER_DEGREE
        ends.append(end)
        pen.line((end, top, end, top + tall), fill=RED, width=3)
    bottom = 46 + 4 * (tall + 30)
    pen.line((ends[0], 46, ends[0], bottom), fill="#999999", width=1)
    pen.line((ends[3], 46, ends[3], bottom), fill="#999999", width=1)
    pen.text((oplib.LEFT, bottom + 6), "red line: end of the seventeenth sign. The first quadrant is 14.4° (three places of the fourth quadrant) longer than the fourth.", fill="#000000", font=small)
    pen.text((oplib.LEFT, bottom + 26), "A stiff quarter turn therefore does not keep the places of the row: at most 21 of 68 signs fall within 1.5° onto the same sign.", fill="#000000", font=small)
    sheet.save(oplib.HERE / "obr_ctvrtiny_delka.jpg", quality=92)
    print("obr_ctvrtiny_delka.jpg", sheet.size)


if __name__ == "__main__":
    main()
