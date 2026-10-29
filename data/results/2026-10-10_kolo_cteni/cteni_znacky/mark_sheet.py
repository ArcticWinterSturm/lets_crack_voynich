"""
Contact sheets of the mark groups of rings 1 and 3 and of the single signs of ring 4, cut from the scan of f57v.

Every group is unrolled with a margin of a few degrees on both sides and labelled with the project reading and
its angle, so that the shapes can be read without the transcription.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import numpy
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from strip import unroll
from pathlib import Path

HERE = Path(__file__).parent
PACK = HERE.parent / "pack.json"
SCAN = Path("scans/f57v.jpg")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BANDS = {"ring1": (1060, 1195), "ring3": (668, 792), "ring4": (500, 612), "row": (860, 980)}
MARGIN = 3.0
PER_DEGREE = 34.0
COLUMNS = 4


def main() -> None:
    pack = json.loads(PACK.read_text())
    scan = numpy.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    for name in ("ring1", "ring3"):
        sheet(scan, name, groups_of(pack[name]), f"marks_{name}")

    singles = [[item] for item in pack["ring4"] if item["kind"] == "mark" or item["text"] in ("aiin", "ar")]
    sheet(scan, "ring4", singles, "signs_ring4")


def groups_of(items: list[dict]) -> list[list[dict]]:
    groups: list[list[dict]] = []
    previous_was_mark = False
    for item in items:
        if item["kind"] != "mark":
            previous_was_mark = False
            continue

        if previous_was_mark:
            groups[-1].append(item)
        else:
            groups.append([item])

        previous_was_mark = True

    return groups


def sheet(scan: numpy.ndarray, band: str, groups: list[list[dict]], name: str) -> None:
    font = ImageFont.truetype(FONT, 22)
    inner, outer = BANDS[band]
    tiles = []
    for group in groups:
        start = group[0]["start"] - MARGIN
        end = group[-1]["end"] + MARGIN
        if end < start:
            end += 360

        cut = unroll(scan, inner, outer, start, end, PER_DEGREE)
        tile = Image.new("RGB", (cut.width, cut.height + 30), "white")
        tile.paste(cut, (0, 30))
        label = " ".join(item["text"] for item in group) + f"  {group[0]['start']:.0f}-{group[-1]['end']:.0f}"
        ImageDraw.Draw(tile).text((4, 3), label, fill=(170, 0, 0), font=font)
        tiles.append(tile)

    rows = [tiles[at : at + COLUMNS] for at in range(0, len(tiles), COLUMNS)]
    width = max(sum(tile.width + 12 for tile in row) for row in rows)
    height = sum(max(tile.height for tile in row) + 12 for row in rows)
    picture = Image.new("RGB", (width, height), "white")
    top = 0
    for row in rows:
        left = 0
        for tile in row:
            picture.paste(tile, (left, top))
            left += tile.width + 12

        top += max(tile.height for tile in row) + 12

    picture.save(HERE / f"{name}.png")
    print(HERE / f"{name}.png", picture.size)


if __name__ == "__main__":
    main()
