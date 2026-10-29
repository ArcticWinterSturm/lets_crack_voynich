"""
Is sal,y at the start of ring 1 of the wheel of f57v one word or three items, by the gaps in the ink? (the
fourth review of FAKTA I85: the gaps between sa, l and y, 16,7 and 20,6 points, lie between the gap inside
a word, which was only guessed, and the gap between items)

Strip     Ring 1 unrolled from the scan: a column of the strip is one direction from the centre of the
          wheel (STEP degrees), a row one radius between INNER and OUTER. Ink is what is darker than its
          surroundings by DARKER (the mean of AROUND points), with specks smaller than SPECK points
          across taken off; runs of ink longer than LINE points along a radius are the drawn circles and
          are left out. A column has ink when FILLED points or more of it are ink.
Gaps      A gap is a run of columns of the strip with no ink, at least LEAST points wide along the ring. A
          gap whose middle lies inside an item of the reading (f57v_reading.joined with saly written out
          as its pieces sa, l, y by in_pieces; s,aiin is read saiin) is a gap inside an item; one whose
          middle lies between two items is a gap between items.
Asked     Where the two gaps inside sal,y stand among the gaps inside items that are words (three glyphs or
          more) and among the gaps between items.

No test; a measure of the scan. The gaps inside words are gaps between glyphs and between the strokes of a
glyph alike; a glyph leaning over its neighbour hides the gap between them.

Run from data/ (a picture of the strip at the start of the ring is written to
images/teorie/f57v_prstenec1_mezery.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_ring1_gaps.py > f57v_ring1_gaps_run.txt
"""

from __future__ import annotations

import statistics
import numpy as np
import f57v_turntable as wheel
import f66r_wheel_match as match
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFilter
from f57v_reading import joined
from f57v_reading import in_pieces
from theory_page_figures import code

RING = "prstenec1"
INNER, OUTER = 1078, 1172
RADIUS = 1125
STEP = 0.02
AROUND = 24
DARKER = 26
LINE = 260
SPECK = 5
FILLED = 2
LEAST = 3.0
WORD = 3
START = ("sa", "l", "y")
SHOWN = (300.0, 330.0)


def main() -> None:
    ring = in_pieces(joined(wheel.ring_items()))[RING]
    ink = unrolled()
    point = STEP * np.pi / 180 * RADIUS
    filled = ink.sum(axis=0) >= FILLED
    gaps = gaps_of(filled, point)

    inside, between, asked = [], [], {}
    named_inside, named_between = [], []
    for start, end in gaps:
        middle = (start + end) / 2 * STEP
        wide = (end - start) * point
        holder = next((item for item in ring if (middle - item[1]) % 360 <= (item[2] - item[1]) % 360), None)
        if holder is None:
            before = max(ring, key=lambda item: -((middle - item[2]) % 360))
            after = min(ring, key=lambda item: (item[1] - middle) % 360)
            between.append(wide)
            named_between.append((wide, before[0], after[0], middle))
            if before[0] in START and after[0] in START:
                asked[(before[0], after[0])] = wide
        elif len(match.glyphs(holder[0])) >= WORD and "@" not in holder[0]:
            inside.append(wide)
            named_inside.append((wide, holder[0], middle))

    print("### Mezery v inkoustu prvního prstence\n")
    print(f"Pás má {ink.shape[1]} sloupců po {czech(point, 2)} bodu; mezera je aspoň {czech(LEAST, 0)} body bez inkoustu.\n")
    print("| mezery | počet | medián | devět z deseti je do | největší |")
    print("|---|---|---|---|---|")
    for said, found in (("uvnitř položek, které jsou slova (tři glyfy a víc)", inside), ("mezi položkami", between)):
        ordered = sorted(found)
        print(f"| {said} | {len(found)} | {czech(statistics.median(found), 1)} | {czech(ordered[int(len(ordered) * 0.9) - 1], 1)} | {czech(ordered[-1], 1)} |")
    print()
    print("| mezera | bodů | mezer uvnitř slov stejně velkých nebo větších | mezer mezi položkami stejně velkých nebo menších |")
    print("|---|---|---|---|")
    for (one, other), wide in asked.items():
        print(f"| mezi {code(one)} a {code(other)} | {czech(wide, 1)} | {sum(1 for found in inside if found >= wide)} z {len(inside)} | {sum(1 for found in between if found <= wide)} z {len(between)} |")
    print()
    print("Mezery uvnitř slov od největší: " + ", ".join(f"{code(word)} {czech(wide, 1)}" for wide, word, _ in sorted(named_inside, reverse=True)[:10]) + ".")
    print("Mezery mezi položkami od nejmenší: " + ", ".join(f"{code(one)} a {code(other)} {czech(wide, 1)}" for wide, one, other, _ in sorted(named_between)[:14]) + ".\n")
    print(f"U začátku prstence ({czech(SHOWN[0] - 4, 0)}° až {czech(SHOWN[1] - 4, 0)}°), v pořadí zápisu:\n")
    print("| kde | mezera v bodech |")
    print("|---|---|")
    around = [(middle, f"uvnitř {code(word)}", wide) for wide, word, middle in named_inside if SHOWN[0] - 4 <= middle <= SHOWN[1] - 4]
    around += [(middle, f"mezi {code(one)} a {code(other)}", wide) for wide, one, other, middle in named_between if SHOWN[0] - 4 <= middle <= SHOWN[1] - 4]
    for _, said, wide in sorted(around):
        print(f"| {said} | {czech(wide, 1)} |")

    picture(ink, gaps)


def unrolled(inner: int = INNER, outer: int = OUTER, radius: int = RADIUS) -> np.ndarray:
    """
    The ink of the band of a ring as a strip: a row a radius (the outer at the top), a column a direction.
    """
    scan = Image.open(wheel.SCAN).convert("L")
    dark = np.asarray(scan, dtype=float) < np.asarray(scan.filter(ImageFilter.GaussianBlur(AROUND)), dtype=float) - DARKER
    dark = np.asarray(Image.fromarray(dark.astype(np.uint8) * 255).filter(ImageFilter.MedianFilter(SPECK))) > 127
    cx, cy = wheel.CENTRE
    angles = np.deg2rad(np.arange(0, 360, STEP))
    radii = np.arange(outer, inner, -1)
    across = np.rint(cx + radii[:, None] * np.sin(angles)[None, :]).astype(int)
    down = np.rint(cy - radii[:, None] * np.cos(angles)[None, :]).astype(int)
    strip = dark[down.clip(0, dark.shape[0] - 1), across.clip(0, dark.shape[1] - 1)]
    return without_lines(strip, radius)


def without_lines(strip: np.ndarray, radius: int = RADIUS) -> np.ndarray:
    """
    The strip without the rows where ink runs on for more than LINE points: the drawn circles.
    """
    point = STEP * np.pi / 180 * radius
    out = strip.copy()
    for row in range(strip.shape[0]):
        filled = strip[row]
        start = None
        for column in range(len(filled) + 1):
            if column < len(filled) and filled[column]:
                start = column if start is None else start
            elif start is not None:
                if (column - start) * point > LINE:
                    out[row, start:column] = False
                start = None
    return out


def gaps_of(filled: np.ndarray, point: float) -> list[tuple[int, int]]:
    found, start = [], None
    for column in range(len(filled) + 1):
        if column < len(filled) and not filled[column]:
            start = column if start is None else start
        elif start is not None:
            if (column - start) * point >= LEAST:
                found.append((start, column))
            start = None
    return found


def picture(ink: np.ndarray, gaps: list[tuple[int, int]]) -> None:
    first, last = int(SHOWN[0] / STEP), int(SHOWN[1] / STEP)
    piece = Image.fromarray((~ink[:, first:last]).astype(np.uint8) * 255).convert("RGB")
    pen = ImageDraw.Draw(piece)
    for start, end in gaps:
        if first <= start and end <= last:
            pen.rectangle((start - first, ink.shape[0] - 6, end - first, ink.shape[0] - 1), fill="#b00000")
    piece.resize((piece.width, piece.height * 2), Image.NEAREST).save(figures.FOLDER / "f57v_prstenec1_mezery.jpg", quality=92)


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
