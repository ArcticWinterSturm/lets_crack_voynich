"""
Play 3: at what height does each sign of the column of f66r stand, and at what height each line of text?

From the scan: dark ink is counted row by row in the band of the text (the lines) and blob by blob in the
band of the column of signs. A line is a run of rows with ink in the text band; a sign is a blob of ink in
the sign band. Printed: the middle height of every line and of every sign, and for every sign the nearest
line with the distance to it and to the second nearest.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
import numpy as np
from PIL import Image

TEXT_BAND = (470, 1500)
SIGN_BAND = (268, 392)
TOP, BOTTOM = 230, 2600
DARK = 118
SIGNS = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()


def runs(profile: np.ndarray, floor: float, gap: int) -> list[tuple[int, int]]:
    out, start, last = [], None, None
    for row, value in enumerate(profile):
        if value > floor:
            if start is None:
                start = row
            last = row
        elif start is not None and row - last > gap:
            out.append((start, last))
            start = None
    if start is not None:
        out.append((start, last))
    return out


def main() -> None:
    scan = np.asarray(Image.open(listlib.LEAF_SCAN).convert("L"), dtype=np.int16)
    ink = scan < DARK
    text = ink[TOP:BOTTOM, TEXT_BAND[0]:TEXT_BAND[1]].sum(axis=1)
    smooth = np.convolve(text, np.ones(9) / 9, mode="same")
    lines = [(TOP + first, TOP + last) for first, last in runs(smooth, smooth.max() * 0.16, 3) if last - first > 14]
    print(f"{len(lines)} runs of ink in the text band")
    centres = []
    for number, (first, last) in enumerate(lines, 1):
        band = smooth[first - TOP:last - TOP + 1]
        centre = first + int(np.argmax(band))
        centres.append(centre)
        print(f"  text run {number:>2}: rows {first}-{last}, densest row {centre}")

    signs = ink[TOP:BOTTOM, SIGN_BAND[0]:SIGN_BAND[1]].sum(axis=1)
    blobs = [(TOP + first, TOP + last) for first, last in runs(signs, 0.5, 9) if last - first > 8]
    print(f"\n{len(blobs)} blobs of ink in the sign band")
    for number, (first, last) in enumerate(blobs, 1):
        middle = (first + last) / 2
        order = sorted(range(len(centres)), key=lambda index: abs(centres[index] - middle))
        near, second = order[0], order[1]
        print(f"  blob {number:>2}: rows {first}-{last} middle {middle:.0f}  nearest text run {near + 1} ({centres[near] - middle:+.0f}), then {second + 1} ({centres[second] - middle:+.0f})")


if __name__ == "__main__":
    main()
