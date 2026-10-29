"""
Second count, key vysoky_znak: the fourteen two-legged tall signs of ring 1 side by side, with a ruler of degrees,
to read which carry a loop on the left leg (t) and where the legs stand. Run from data/.
"""

from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import strips

SIGNS = (("okees", 343.0, 350.5), ("okey", 21.0, 27.5), ("rkedam", 43.0, 53.0), ("yty", 89.0, 95.0), ("otey", 113.5, 120.5), ("dkals", 132.8, 142.5), ("oty", 143.3, 148.3), ("karody", 182.0, 192.8), ("okeey", 201.8, 209.8), ("qokar", 221.8, 232.0), ("okal 1", 232.8, 239.6), ("okal 2", 240.0, 247.6), ("shkeal", 258.0, 268.6), ("o k", 281.0, 288.0))


def main() -> None:
    scan = Image.open(strips.SCAN).convert("RGB")
    font = ImageFont.truetype(strips.FONT, 17)
    tiles = []
    for name, start, end in SIGNS:
        tile = strips.unrolled(1100, 1275, start, end, 2.6, scan, ruler=True)
        labelled = Image.new("RGB", (tile.width, tile.height + 22), "white")
        labelled.paste(tile, (0, 22))
        ImageDraw.Draw(labelled).text((3, 1), name, fill="black", font=font)
        tiles.append(labelled)
    rows, row, width = [], [], 0
    for tile in tiles:
        if width + tile.width > 1900 and row:
            rows.append(row)
            row, width = [], 0
        row.append(tile)
        width += tile.width + 6
    rows.append(row)
    height = tiles[0].height + 6
    sheet = Image.new("RGB", (1900, height * len(rows)), "white")
    for number, row in enumerate(rows):
        x = 0
        for tile in row:
            sheet.paste(tile, (x, number * height))
            x += tile.width + 6
    sheet.save(Path(__file__).with_name("two_legs_ring1.jpg"), quality=90)
    print(sheet.size)


if __name__ == "__main__":
    main()
