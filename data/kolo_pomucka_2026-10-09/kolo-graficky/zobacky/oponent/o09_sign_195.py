"""
Opponent, K3: the signs of the column of f66r read 172 and 195 cut from the scan, beside the five signs 172
of the wheel (four of the row, one of ring 3).
"""

from __future__ import annotations

import numpy
import opp
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LEAF = Path("scans/f66r.jpg")
LEAF_CUTS = (("f66r sign 172 (line 22)", 1873), ("f66r sign 195 (line 25)", 2129), ("f66r sign c (line 21)", 1803), ("f66r sign 169 (line 9)", 865))
WHEEL_CUTS = (("row 172 Q1", "prstenec2", 39.0, 5.4), ("row 172 Q2", "prstenec2", 128.6, 5.8), ("row 172 Q3", "prstenec2", 214.0, 5.4), ("row 172 Q4", "prstenec2", 295.6, 5.4), ("ring 3 172", "prstenec3", 231.6, 7.0))
BANDS = {"prstenec2": (858, 984), "prstenec3": (664, 796)}


def main() -> None:
    font = ImageFont.truetype(FONT, 18)
    leaf = Image.open(LEAF).convert("RGB")
    tiles = []
    for title, y in LEAF_CUTS:
        cut = leaf.crop((215, y - 48, 430, y + 48))
        cut = cut.resize((cut.width * 3, cut.height * 3), Image.LANCZOS)
        tile = Image.new("RGB", (cut.width, cut.height + 26), "white")
        tile.paste(cut, (0, 26))
        ImageDraw.Draw(tile).text((4, 2), title, fill=(0, 0, 0), font=font)
        tiles.append(tile)
    for title, name, start, span in WHEEL_CUTS:
        inner, outer = BANDS[name]
        radius = (inner + outer) / 2
        band = opp.strip(start, span, inner, outer, per_degree=radius * 3.14159 / 180 * 3)
        cut = Image.fromarray(numpy.clip(band, 0, 255).astype("uint8"))
        cut = cut.resize((cut.width, cut.height * 3), Image.LANCZOS)
        tile = Image.new("RGB", (cut.width, cut.height + 26), "white")
        tile.paste(cut, (0, 26))
        ImageDraw.Draw(tile).text((4, 2), title, fill=(0, 0, 0), font=font)
        tiles.append(tile)
    rows = [tiles[:4], tiles[4:]]
    out = Image.new("RGB", (max(sum(tile.width + 8 for tile in row) for row in rows), sum(max(tile.height for tile in row) + 8 for row in rows)), "white")
    y = 0
    for row in rows:
        x = 0
        for tile in row:
            out.paste(tile, (x, y))
            x += tile.width + 8
        y += max(tile.height for tile in row) + 8
    out = out.resize((out.width * 2 // 3, out.height * 2 // 3), Image.LANCZOS)
    out.save(opp.HERE / "o09_sign_195.jpg", quality=90)
    print(out.size)


if __name__ == "__main__":
    main()
