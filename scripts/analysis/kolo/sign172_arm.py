"""
Where does the long arm of each 172 of the row point (RemoteFox 4 Nov 2026: "172 není vidlička. moje teorie je že to
je šipka")? Ink of the sign in a polar window of the scan (box.sources.paths.F57V_SCAN, centre and ink bands of
box.sources.wheel) around its arc on ring 2; vertex = the innermost ink point, tip = the mean of the ink points
farthest from the vertex on the clockwise side (share KEEPS of the largest distance); the line vertex -> tip extended
outward to the middle of ring 1's ink band: its angle, how far clockwise of the sign that is, and the ring 1 items
there. Spread over THRESHOLDS x KEEPS. Measured by eye's helper, no null: ring 1 covers 71.5 % of the circle, so
some item is always hit; the item hit is no finding, only the tilt is.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/sign172_arm.py
"""

from __future__ import annotations

import math

import numpy as np
from PIL import Image

from box.sources import paths
from box.sources import wheel

SIGN = "@172;"
THRESHOLDS = (110, 125, 140)
KEEPS = (0.5, 0.7, 0.85)
BEFORE = 1.5
AFTER = 3.0


def main() -> None:
    gray = np.asarray(Image.open(paths.F57V_SCAN).convert("L"), dtype=float)
    ring1 = wheel.rings()[1]
    target = sum(wheel.INK_BANDS[1]) / 2
    print(f"ring 1 covers {coverage(ring1):.3f} of the circle")
    for item in wheel.rings()[2]:
        if item.text != SIGN:
            continue

        end = item.end + 360 if item.end < item.start else item.end
        middle = ((item.start + end) / 2) % 360
        hits = [pointed(gray, item.start - BEFORE, end + AFTER, t, k, target) for t in THRESHOLDS for k in KEEPS]
        angles = np.array([h for h in hits if h is not None])
        if not len(angles):
            print(f"172 at {middle:.1f}: no ink found")
            continue

        tilts = (angles - middle + 180) % 360 - 180
        at = float(np.median(angles)) % 360
        print(
            f"172 at {middle:.1f} deg: arm reaches ring 1 at {at:.1f} deg (median of {len(angles)}), "
            f"spread {angles.min() % 360:.1f}..{angles.max() % 360:.1f}; tilt clockwise {np.median(tilts):.1f} deg "
            f"(spread {tilts.min():.1f}..{tilts.max():.1f}); ring 1 there: {items_at(ring1, at)}"
        )


def pointed(gray: np.ndarray, a0: float, a1: float, threshold: float, keep: float, target: float) -> float | None:
    """The angle where the line vertex -> tip of the sign's ink reaches radius `target`, or None without ink."""
    cx, cy = wheel.SCAN_CENTRE
    band = wheel.INK_BANDS[2]
    points = []
    for a in np.arange(a0, a1, 0.05):
        for r in np.arange(band[0] - 10, band[1] + 15, 0.7):
            x = cx + r * math.sin(math.radians(a))
            y = cy - r * math.cos(math.radians(a))
            if gray[int(round(y)), int(round(x))] < threshold:
                points.append((x, y, r, a))
    if len(points) < 30:
        return None

    pts = np.array(points)
    vertex = pts[np.argmin(pts[:, 2])]
    later = pts[pts[:, 3] >= vertex[3]]
    distance = np.hypot(later[:, 0] - vertex[0], later[:, 1] - vertex[1])
    tip = later[distance >= keep * distance.max()].mean(axis=0)
    dx, dy = tip[0] - vertex[0], tip[1] - vertex[1]
    length = math.hypot(dx, dy)
    for step in np.arange(0, 2000, 0.5):
        x, y = vertex[0] + dx / length * step, vertex[1] + dy / length * step
        if math.hypot(x - cx, y - cy) >= target:
            return math.degrees(math.atan2(x - cx, -(y - cy))) % 360
    return None


def coverage(ring: list) -> float:
    return sum((item.end - item.start) % 360 for item in ring) / 360


def items_at(ring: list, angle: float) -> list[str]:
    out = []
    for item in ring:
        end = item.end + 360 if item.end < item.start else item.end
        if item.start - 1.0 <= angle <= end + 1.0 or item.start - 1.0 <= angle + 360 <= end + 1.0:
            out.append(item.text)
    return out


if __name__ == "__main__":
    main()
