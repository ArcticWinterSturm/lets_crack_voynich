"""
Second count, key vysoky_znak: the eight inscriptions of the centre of the wheel cut from the scan. The four
written as arcs are straightened (angle to the right, outer edge up); the four written as rays are turned so
that the ray runs to the right, away from the centre. Run from data/.
"""

from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import strips

ARCS = (("otodaram", 330, 480, 40, 76), ("oparairdly", 370, 505, 120, 160), ("olkeedal", 340, 500, 192, 230), ("otardaly", 170, 340, 250, 310))
RAYS = (("aralarar", 57.2, 100, 330), ("okeely", 134.6, 90, 330), ("ocfhor okear", 225.5, 60, 400), ("arkaldy", 327.2, 150, 420))
HALF = 75


def main() -> None:
    scan = Image.open(strips.SCAN).convert("RGB")
    font = ImageFont.truetype(strips.FONT, 18)
    tiles = []
    for name, inner, outer, start, end in ARCS:
        tile = strips.unrolled(inner, outer, start, end, 3.0, scan, ruler=True)
        tiles.append((f"arc {name}", tile))
    for name, heading, near, far in RAYS:
        turned = scan.rotate(heading - 90, center=strips.CENTRE, resample=Image.BICUBIC)
        box = (strips.CENTRE[0] + near, strips.CENTRE[1] - HALF, strips.CENTRE[0] + far, strips.CENTRE[1] + HALF)
        tile = turned.crop(box)
        tile = tile.resize((tile.width * 3, tile.height * 3), Image.BICUBIC)
        tiles.append((f"ray {name}, heading {heading}", tile))
        tiles.append((f"ray {name}, the same turned over", tile.rotate(180)))
    width = max(tile.width for _, tile in tiles)
    height = sum(tile.height + 28 for _, tile in tiles)
    sheet = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(sheet)
    y = 0
    for name, tile in tiles:
        draw.text((4, y + 3), name, fill="black", font=font)
        sheet.paste(tile, (0, y + 28))
        y += tile.height + 28
    half = len(tiles) // 2
    sheet.save(Path(__file__).with_name("centre_cuts.jpg"), quality=90)
    print(sheet.size)
    y = 0
    for number, part in enumerate((tiles[:4], tiles[4:8], tiles[8:])):
        height = sum(tile.height + 28 for _, tile in part)
        piece = Image.new("RGB", (max(tile.width for _, tile in part), height), "white")
        draw = ImageDraw.Draw(piece)
        at = 0
        for name, tile in part:
            draw.text((4, at + 3), name, fill="black", font=font)
            piece.paste(tile, (0, at + 28))
            at += tile.height + 28
        piece.save(Path(__file__).with_name(f"centre_cuts_{number + 1}.jpg"), quality=90)
        print(piece.size)


if __name__ == "__main__":
    main()
