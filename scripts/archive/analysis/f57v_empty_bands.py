"""
The empty bands between the written rings of the wheel of f57v (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 18; RemoteFox, 10. 10. 2026: is one wheel of the aid missing,
and why are there gaps between the rings with signs).

Circles   Each of the eight circles of the wheel fitted on its own: along every half degree the darkest point
          within REACH of the expected radius (taken when it is darker than the points around it by DARKER),
          a circle through those points by least squares, the points farther than LOOSE from it dropped and
          the fit repeated. Printed: centre, radius and in how many directions the line was found.
Bands     The seven bands between the circles: width, and the share of points darker than DARK of the middle
          brightness of the band, EDGE points beside each circle left out.
Strip     The column of signs of f66r taken as a strip of parchment that would lie in a band: its length and
          the step between its signs, beside the circumference of every band, a 68th of it and the step of
          the row of seventeen. The two scans are at one scale when the leaves are equally tall; printed.
Second    Whether the wheel carries a second row to stand against the row of seventeen: the places of the
          row whose sign stands among the single signs of ring 4 (a count, with f and p as one place), and
          how many items ring 4 has against the 68 of the row.

Nothing is tested against chance: these are lengths read off two scans. The scans carry no ruler; the leaf is
about 160 mm wide, which makes a millimetre about 15 points of the scan.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_empty_bands.py > f57v_empty_bands_run.txt
"""

from __future__ import annotations

import math
import numpy as np
import f66r_figure as leaf
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
from PIL import Image
from scipy import ndimage
from pathlib import Path
from dataclasses import dataclass

EXPECTED = (514, 600, 677, 782, 870, 972, 1068, 1183)
SAID = ("ring 4, writing", "empty", "ring 3, writing", "empty", "ring 2, the row", "empty", "ring 1, writing")
WRITTEN = (True, False, True, False, True, False, True)
LEAF_SCAN = Path("scans/f66r.jpg")
REACH = 14
LOOSE = 2.5
DARKER = 0.05
DARK = 0.82
EDGE = 8
ROUNDS = 12
CELLS = 68
LIT = 0.45
INNER = "prstenec4"
PLACES = 17
SAME_PLACE = {"p": "f", "169v": "169"}


def main() -> None:
    scan = grey(turntable.SCAN)
    found = circles(scan)
    print("== the eight circles, each fitted on its own ==")
    for circle in found:
        print(f"  centre {circle.x:7.1f} {circle.y:7.1f}   radius {circle.radius:7.1f}   the line found in {circle.held} of 720 directions")
    print(f"  the centres lie within {max(math.hypot(one.x - other.x, one.y - other.y) for one in found for other in found):.1f} points of each other\n")

    print("== the seven bands, from the centre outwards ==")
    between = bands(found)
    for band in between:
        print(f"  {band.said:<17} {band.inner:7.1f} to {band.outer:7.1f}   width {band.width:6.1f}   dark points {dark_share(scan, band):6.2%}")
    empty = [band.width for band in between if not band.written]
    written = [band.width for band in between if band.written]
    print(f"  empty bands {min(empty):.0f} to {max(empty):.0f} points wide, written ones {min(written):.0f} to {max(written):.0f}; an empty band is {sum(empty) / len(empty) / (sum(written) / len(written)):.2f} of a written one on average\n")

    print("== the column of signs of f66r as a strip that would lie in a band ==")
    for name, path in (("f57v", turntable.SCAN), ("f66r", LEAF_SCAN)):
        print(f"  the leaf {name} is {leaf_height(grey(path))} points tall on its scan")
    middles = [row.middle for row in leaf.read_rows()["znak"]]
    steps = np.diff(middles)
    closed = middles[-1] - middles[0] + float(np.median(steps))
    print(f"  {len(middles)} signs, {middles[-1] - middles[0]:.0f} points from the first to the last; step between signs {np.median(steps):.0f} in the middle, {steps.min():.0f} to {steps.max():.0f}")
    print(f"  closed into a ring it is {closed:.0f} points long, a circle of radius {closed / (2 * math.pi):.0f}")
    for band in between:
        around = 2 * math.pi * band.middle
        print(f"  {band.said:<17} middle radius {band.middle:6.0f}   circumference {around:6.0f}   a {CELLS}th of it {around / CELLS:5.1f}")

    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(virtual.ROW)
    apart = [virtual.apart(one.middle, other.middle) for one, other in zip(row, row[1:] + row[:1])]
    print(f"  the row: {len(row)} signs, {np.median(apart):.2f} degrees apart in the middle, {min(apart):.2f} to {max(apart):.2f}\n")

    print("== is there a second row on the wheel to stand against the row ==")
    inner = wheel.standing(INNER)
    alone = [item.shown for item in inner if figures.single(item.text) or item.text[0].isdigit()]
    places = [SAME_PLACE.get(sign.shown, sign.shown) for sign in row[:PLACES]]
    held = [place for place in places if place in {SAME_PLACE.get(sign, sign) for sign in alone}]
    print(f"  ring 4 has {len(inner)} items against the {len(row)} of the row; {len(alone)} of them are single signs: {' '.join(alone)}")
    print(f"  places of the row whose sign is among them: {len(held)} of {PLACES}; missing: {' '.join(place for place in places if place not in held)}")


def grey(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("L"), dtype=float) / 255


def circles(scan: np.ndarray) -> list[Circle]:
    smooth = ndimage.gaussian_filter(scan, 1.0)
    return [fitted(smooth, expected) for expected in EXPECTED]


def fitted(scan: np.ndarray, expected: float) -> Circle:
    cx, cy = turntable.CENTRE
    points = []
    for angle in np.arange(0, 360, 0.5):
        radii = np.arange(expected - REACH, expected + REACH + 0.5, 0.5)
        xs = cx + radii * math.sin(math.radians(angle))
        ys = cy - radii * math.cos(math.radians(angle))
        if xs.min() < 1 or ys.min() < 1 or xs.max() >= scan.shape[1] - 1 or ys.max() >= scan.shape[0] - 1:
            continue

        values = ndimage.map_coordinates(scan, [ys, xs], order=1)
        darkest = int(values.argmin())
        if np.median(values) - values[darkest] >= DARKER:
            points.append((xs[darkest], ys[darkest]))

    kept = np.array(points)
    for _ in range(ROUNDS):
        x, y, radius = through(kept)
        away = np.abs(np.hypot(kept[:, 0] - x, kept[:, 1] - y) - radius)
        if (away < LOOSE).all():
            break
        kept = kept[away < LOOSE]

    return Circle(x, y, radius, len(kept))


def through(points: np.ndarray) -> tuple[float, float, float]:
    x, y = points[:, 0], points[:, 1]
    (a, b, c), *_ = np.linalg.lstsq(np.column_stack([2 * x, 2 * y, np.ones(len(x))]), x**2 + y**2, rcond=None)
    return float(a), float(b), float(math.sqrt(c + a**2 + b**2))


def bands(found: list[Circle]) -> list[Band]:
    return [Band(said, inner.radius, outer.radius, written) for said, written, inner, outer in zip(SAID, WRITTEN, found, found[1:])]


def dark_share(scan: np.ndarray, band: Band) -> float:
    cx, cy = turntable.CENTRE
    radius, angle = np.meshgrid(np.arange(band.inner + EDGE, band.outer - EDGE, 1.0), np.radians(np.arange(0, 360, 0.1)), indexing="ij")
    xs, ys = cx + radius * np.sin(angle), cy - radius * np.cos(angle)
    inside = (xs >= 0) & (xs < scan.shape[1] - 1) & (ys >= 0) & (ys < scan.shape[0] - 1)
    values = scan[ys[inside].astype(int), xs[inside].astype(int)]
    return float((values < DARK * np.median(values)).mean())


def leaf_height(scan: np.ndarray) -> int:
    """
    How many rows of the scan the leaf takes: the rows whose middle third is lit (the scans have a black
    ground around the leaf).
    """
    third = scan.shape[1] // 3
    return int((scan[:, third : 2 * third].mean(axis=1) > LIT).sum())


@dataclass(frozen=True)
class Circle:
    x: float
    y: float
    radius: float
    held: int


@dataclass(frozen=True)
class Band:
    said: str
    inner: float
    outer: float
    written: bool

    @property
    def width(self) -> float:
        return self.outer - self.inner

    @property
    def middle(self) -> float:
        return (self.inner + self.outer) / 2


if __name__ == "__main__":
    main()
