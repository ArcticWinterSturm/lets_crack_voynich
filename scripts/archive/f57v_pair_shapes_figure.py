"""
The groups of marks of rings 1 and 3 of the wheel of f57v with the word after them, cut from the scan: the
picture of the section "Dva příklady pravidla" of remotefox_analyza_kola.md and of the entry I68 in remotefox_analyza_kola_pokusy.md.

Shown     The eleven groups of two or three single marks (SHOWN), in the order of the first picture of 6 Oct
          2026: the groups that stand in both rings one under the other (`o d`, `s y`), the two that begin
          with `l`, then the rest of ring 1 round the wheel. Each is looked up in the reading of the wheel
          (f57v_reading.joined), so the labels are the reading of the day; a group the reading no longer has
          stops the script.
Cut       The band of the ring (BANDS) from MARGIN points of the scan before the first mark to MARGIN points
          after the end of the word, straightened (the angle runs to the right, the outer edge is at the top)
          and enlarged ZOOM times; all strips at one scale. Over each strip its ring, the marks in brackets,
          the word after them and the angle where the group starts.

A picture, nothing is measured. The first picture was drawn without a script kept in the repository and read
the mark of ring 1 at 11.6 to 13.9 degrees as `g`; it is read `m` since 9 Oct 2026 (RemoteFox).

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_pair_shapes_figure.py > f57v_pair_shapes_figure_run.txt
"""

from __future__ import annotations

import math
import numpy as np
import f57v_turntable as wheel
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from f57v_reading import Item
from f57v_reading import joined
from dataclasses import dataclass
from f57v_ring_order import things
from f57v_ring_order import mark_groups

PICTURE = Path("../images/znacky/f57v_dvojice_tvary.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BANDS = {"prstenec1": (1190, 1066), "prstenec3": (788, 672)}
NAMES = {"prstenec1": "prstenec 1", "prstenec3": "prstenec 3"}
SHOWN = (
    ("prstenec1", "o d"),
    ("prstenec3", "o d"),
    ("prstenec1", "s y"),
    ("prstenec3", "s y"),
    ("prstenec1", "l m"),
    ("prstenec3", "l o"),
    ("prstenec1", "f o"),
    ("prstenec1", "a r"),
    ("prstenec1", "v r"),
    ("prstenec1", "d o l"),
    ("prstenec1", "o k"),
)
MARGIN = 40
ZOOM = 2.5
LETTERS = 26
INK = "#8b0000"
PAD = 20
GAP = 14


def main() -> None:
    items = joined(wheel.ring_items())
    found = {(group.ring, group.marks): group for name in BANDS for group in groups_of(name, items[name])}
    shown = [found[place] for place in SHOWN]
    scan = np.asarray(Image.open(wheel.SCAN).convert("RGB"))
    print("| prstenec | značky | slovo za nimi | skupina začíná | slovo končí |")
    print("|---|---|---|---|---|")
    for group in shown:
        print(f"| {NAMES[group.ring][-1]} | `{group.marks}` | `{group.word}` | {group.start:.2f}° | {group.end:.2f}° |")

    sheet([(label(group), straightened(scan, group)) for group in shown]).save(PICTURE, quality=90)
    left = sorted(place for place in found if place not in SHOWN)
    print(f"\n{PICTURE.name}: {len(shown)} strips")
    print("groups of marks not shown: " + ", ".join(f"{NAMES[ring][-1]} `{marks}`" for ring, marks in left))


def groups_of(name: str, ring: list[Item]) -> list[Group]:
    """
    Every group of marks of a ring with the word after it: from the start of the first mark to the end of
    the word.
    """
    row = things(name, ring)
    marked = mark_groups(name, ring)
    found = []
    for place, thing in enumerate(row):
        if thing not in marked:
            continue

        word = row[(place + 1) % len(row)]
        found.append(Group(name, thing[0], word[0], thing[1], word[2]))

    return found


def label(group: Group) -> str:
    return f"{NAMES[group.ring]}: [{group.marks}] {group.word}   ({group.start:.0f}°)"


def straightened(scan: np.ndarray, group: Group) -> Image.Image:
    """
    The band of the ring under the group and its word, straightened: the angle runs to the right, the outer
    edge is at the top; a point of the scan is ZOOM points of the strip.
    """
    outer, inner = BANDS[group.ring]
    middle = (outer + inner) / 2
    margin = math.degrees(MARGIN / middle)
    span = (group.end - group.start) % 360 + 2 * margin
    wide = round(math.radians(span) * middle)
    tall = outer - inner
    across_centre, down_centre = wheel.CENTRE
    angle = np.radians(group.start - margin + span * (np.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - np.arange(tall) - 0.5)[:, None]
    across = np.clip(np.rint(across_centre + radius * np.sin(angle)).astype(int), 0, scan.shape[1] - 1)
    down = np.clip(np.rint(down_centre - radius * np.cos(angle)).astype(int), 0, scan.shape[0] - 1)
    return Image.fromarray(scan[down, across]).resize((round(wide * ZOOM), round(tall * ZOOM)), Image.LANCZOS)


def sheet(strips: list[tuple[str, Image.Image]]) -> Image.Image:
    letters = ImageFont.truetype(FONT, LETTERS)
    line = LETTERS + GAP
    wide = max(strip.width for _, strip in strips) + 2 * PAD
    tall = sum(line + strip.height + GAP for _, strip in strips) + PAD
    page = Image.new("RGB", (wide, tall), "white")
    pen = ImageDraw.Draw(page)
    top = PAD // 2
    for text, strip in strips:
        pen.text((PAD, top), text, font=letters, fill=INK)
        page.paste(strip, (PAD, top + line))
        top += line + strip.height + GAP

    return page


@dataclass
class Group:
    ring: str
    marks: str
    word: str
    start: float
    end: float


if __name__ == "__main__":
    main()
