"""
The wheel of f57v as strips: the scan unwrapped by angle, every ring a band, the bands stacked so that what stands
on one ray of the wheel stands in one column of the picture. This is the view of the wheel for agents: the glyphs
as the scribe drew them, in their places, with the reading as small tags underneath; light enough to load often.

Layout   Clockwise from twelve o'clock runs left to right. Bands from the top: outside (dairal), ring 1, ring 2
         (the row of seventeen, four times), ring 3, ring 4; the outer edge of every ring is the top of its band.
         Grey, scaled down to SCALE of the scan radially and ANGLE_STEP degrees per column.
Marks    Red line: the start of every quarter (quarter 1 at 308.55 degrees is the line of the start of the discs on
         the parchment, not a beak; RemoteFox 23 Nov 2026: "cara na zacatku disku je pravdepodobne pozdejsi,
         skutecny v". The beaks are the bare v beside it, on the scan: ring 1 at 309.2, ring 4 at 307.1, ring 3 at
         294.0, box.wheel.thread.beak_tip). Blue ticks: the measured start of every item of the row
         (the quarters are not equal: 97.7 / 89.0 / 84.7 / 88.7 degrees), numbered 1 to 17 inside its quarter
         (place 1 is o, 2 l, 3 d, 4 r, 5 v, 6 x, 7 k, 8 m, 9 f/p, 10 169v, 11 t, 12 s?, 13 170, 14 171, 15 y,
         16 e, 17 172), the same numbering as box.sources.wheel.row() (places of the row from 1).
Tags     Under every band the reading of each item (box.sources.wheel.rings, his reading) at the item's start angle;
         marks and numbered signs in the alphabet of the transliteration.
Files    images/teorie/f57v_strips_q1.jpg .. q4.jpg (one quarter each, 3 degrees of overlap on both sides) and
         images/teorie/f57v_strips_all.jpg (the whole turn at a coarser step).

Run from the repo root: PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/figures/f57v_strips.py
"""

from __future__ import annotations

import math
import numpy as np
from pathlib import Path
from PIL import Image
from PIL import ImageDraw

from box.sources import paths
from box.sources import wheel
from f57v_reading import named

SCALE = 0.6
ANGLE_STEP = 0.08
ALL_STEP = 0.25
PAD = 20
GAP = 4
TAG_HEIGHT = 14
HEADER = 30
OVERLAP = 3.0
ZERO = wheel.geometry().quarters[0]
OUTSIDE_BAND = (1180, 1250)
BANDS = (("outside", OUTSIDE_BAND), *((str(r), wheel.INK_BANDS[r]) for r in (1, 2, 3, 4)))
OUT_DIR = Path("images/teorie")
PLACE_SIGNS = "o l d r v x k m f 169v t s? 170 171 y e 172".split()


def main() -> None:
    scan = np.asarray(Image.open(paths.F57V_SCAN).convert("L"))
    tags = item_tags()
    quarters = wheel.geometry().quarters
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for q, start in enumerate(quarters, 1):
        stop = quarters[q] if q < 4 else quarters[0]
        if stop < start:
            stop += 360
        image = panel(scan, tags, start - OVERLAP, stop + OVERLAP, ANGLE_STEP)
        image.save(OUT_DIR / f"f57v_strips_q{q}.jpg", quality=72, optimize=True)
        print(f"quarter {q}: {start:.2f} to {stop:.2f} degrees, {image.size[0]} x {image.size[1]} px")
    image = panel(scan, tags, ZERO, ZERO + 360, ALL_STEP)
    image.save(OUT_DIR / "f57v_strips_all.jpg", quality=65, optimize=True)
    print(f"whole turn: {image.size[0]} x {image.size[1]} px")


def panel(scan: np.ndarray, tags: dict[str, list[tuple[float, str]]], start: float, stop: float, step: float) -> Image.Image:
    strips = [(name, unwrap(scan, inner, outer, start, stop, step)) for name, (inner, outer) in BANDS]
    width = strips[0][1].shape[1]
    height = HEADER + sum(s.shape[0] + TAG_HEIGHT + GAP for _, s in strips)
    out = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(out)
    y = HEADER
    for name, strip in strips:
        out.paste(Image.fromarray(strip), (0, y))
        draw.text((3, y + 2), name, fill=0)
        for angle, text in tags[name]:
            x = column(angle, start, stop, step)
            if x is not None:
                draw.text((x, y + strip.shape[0] + 1), text, fill=0)
        y += strip.shape[0] + TAG_HEIGHT + GAP
    out = out.convert("RGB")
    draw_places(out, start, stop, step)
    return out


def unwrap(scan: np.ndarray, inner: int, outer: int, start: float, stop: float, step: float) -> np.ndarray:
    angles = np.deg2rad(np.arange(start, stop, step))
    radii = np.arange(outer + PAD, inner - PAD, -1 / SCALE)
    cx, cy = wheel.SCAN_CENTRE
    xs = np.clip(np.rint(cx + np.outer(radii, np.sin(angles))).astype(int), 0, scan.shape[1] - 1)
    ys = np.clip(np.rint(cy - np.outer(radii, np.cos(angles))).astype(int), 0, scan.shape[0] - 1)
    return scan[ys, xs]


def column(angle: float, start: float, stop: float, step: float) -> int | None:
    """The column of an angle inside [start, stop), the angle taken modulo 360."""
    for turn in (0, 360, -360):
        a = angle + turn
        if start <= a < stop:
            return int((a - start) / step)
    return None


def draw_places(out: Image.Image, start: float, stop: float, step: float) -> None:
    """A tick at the measured start of every item of the row, numbered 1 to 17 inside its quarter."""
    draw = ImageDraw.Draw(out)
    for index, item in enumerate(wheel.row()):
        x = column(item.start, start, stop, step)
        if x is None:
            continue
        place = index % 17 + 1
        if place == 1:
            draw.line([(x, 0), (x, out.size[1])], fill="red", width=2)
        else:
            draw.line([(x, 0), (x, out.size[1])], fill=(120, 160, 255), width=1)
        draw.text((x + 2, 1), f"{item.start % 360:.0f}°", fill="black")
        draw.text((x + 2, 15), f"{place} {PLACE_SIGNS[place - 1]}", fill="red" if place == 1 else "blue")


def item_tags() -> dict[str, list[tuple[float, str]]]:
    rings = wheel.rings()
    tags = {str(r): [(item.start, named(item.text) + ("?" if item.doubted else "")) for item in rings[r]] for r in (1, 2, 3, 4)}
    tags["outside"] = [(glyph.start, glyph.text) for glyph in wheel.glyphs(wheel.OUTSIDE_RING)]
    return tags


if __name__ == "__main__":
    main()
