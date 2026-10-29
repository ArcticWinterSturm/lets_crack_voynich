"""
The mark groups of rings 1 and 3 cut from the scan of f57v and straightened, one tile a group, so that every
group can be read sign by sign (the proposal's own way to kill it: two more groups without o, r or s).

A tile runs from 1.2 degrees before the first mark of the group to 1.2 degrees after the last, magnified
four times, with the project reading and the angles above it. Lone marks get a sheet of their own.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import sys
import math
import numpy as np
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))

from marks import PACK

HERE = Path(__file__).resolve().parent
CENTRE = (1728, 1459)
RADII = {"ring1": (1040, 1180), "ring3": (640, 780)}
MARGIN = 1.2
ZOOM = 4


def main() -> None:
    scan = Image.open("scans/f57v.jpg").convert("RGB")
    for ring in ("ring1", "ring3"):
        groups, lone = [], []
        for run in mark_runs(PACK[ring]):
            signs = sum(len(item["text"]) if item["text"] not in ("sh", "172") else 1 for item in run)
            (groups if signs >= 2 else lone).append(run)

        save_sheet(f"{ring}_groups", [tile(scan, ring, run) for run in groups])
        save_sheet(f"{ring}_lone", [tile(scan, ring, run) for run in lone])


def mark_runs(ring: list[dict]) -> list[list[dict]]:
    runs: list[list[dict]] = []
    open_run = False
    for item in ring:
        if item["kind"] != "mark":
            open_run = False
            continue

        if open_run:
            runs[-1].append(item)
        else:
            runs.append([item])
            open_run = True

    return runs


def tile(scan: Image.Image, ring: str, run: list[dict]) -> Image.Image:
    inner, outer = RADII[ring]
    start = run[0]["start"] - MARGIN
    end = run[-1]["end"] + MARGIN
    strip = unwrap(scan, start, end, inner, outer)
    strip = strip.resize((strip.width * ZOOM, strip.height * ZOOM), Image.LANCZOS)
    label = f"{ring} [{' '.join(item['text'] for item in run)}] {run[0]['start']:.0f}-{run[-1]['end']:.0f}"
    canvas = Image.new("RGB", (max(strip.width, 8 * len(label)), strip.height + 24), "white")
    canvas.paste(strip, (0, 24))
    ImageDraw.Draw(canvas).text((3, 5), label, fill="black")
    return canvas


def unwrap(scan: Image.Image, start: float, end: float, inner: float, outer: float) -> Image.Image:
    """
    A piece of a ring straightened: columns are angles clockwise from the top, rows go from the outer edge in.
    """
    pixels = np.asarray(scan)
    per_degree = (inner + outer) / 2 * math.pi / 180
    width = int(((end - start) % 360) * per_degree)
    angles = np.radians(start + np.arange(width) / per_degree)
    radii = outer - np.arange(int(outer - inner))
    x = np.clip(np.rint(CENTRE[0] + np.outer(radii, np.sin(angles))).astype(int), 0, pixels.shape[1] - 1)
    y = np.clip(np.rint(CENTRE[1] - np.outer(radii, np.cos(angles))).astype(int), 0, pixels.shape[0] - 1)
    return Image.fromarray(pixels[y, x])


def save_sheet(name: str, tiles: list[Image.Image], per_row: int = 5) -> None:
    rows = [tiles[i : i + per_row] for i in range(0, len(tiles), per_row)]
    width = max(sum(t.width + 8 for t in row) for row in rows)
    height = sum(max(t.height for t in row) + 8 for row in rows)
    sheet = Image.new("RGB", (width, height), "white")
    y = 0
    for row in rows:
        x = 0
        for t in row:
            sheet.paste(t, (x, y))
            x += t.width + 8

        y += max(t.height for t in row) + 8

    sheet.save(HERE / f"{name}.jpg", quality=93)
    print(name, sheet.size, len(tiles), "tiles")


if __name__ == "__main__":
    main()
