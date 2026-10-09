"""
Opponent, K4: the gallows of pchchy (ring 1, third quarter) enlarged beside the gallows of opaiin, of ofol and
of the row in the third quarter, all from the scan at the same scale.
"""

from __future__ import annotations

import numpy
import opp
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CUTS = (
    ("pchchy 148-153", 1060, 1235, 147.8, 5.4),
    ("opaiin 166-171", 1060, 1235, 165.8, 5.4),
    ("ofol 61.5-67", 1060, 1235, 61.4, 5.4),
    ("row p Q3", 850, 1005, 172.0, 6.6),
)


def main() -> None:
    font = ImageFont.truetype(FONT, 20)
    tiles = []
    for title, inner, outer, start, span in CUTS:
        band = opp.strip(start, span, inner, outer, per_degree=110)
        picture = Image.fromarray(numpy.clip(band, 0, 255).astype("uint8"))
        picture = picture.resize((picture.width, int(picture.height * 110 / (3.14159 / 180 * (inner + outer) / 2) / 1.0 * 0.0 + picture.height * 5.6)), Image.LANCZOS)
        tile = Image.new("RGB", (picture.width, picture.height + 28), "white")
        tile.paste(picture, (0, 28))
        ImageDraw.Draw(tile).text((4, 2), title, fill=(0, 0, 0), font=font)
        tiles.append(tile)
    out = Image.new("RGB", (sum(tile.width + 8 for tile in tiles), max(tile.height for tile in tiles)), "white")
    x = 0
    for tile in tiles:
        out.paste(tile, (x, 0))
        x += tile.width + 8
    out = out.resize((out.width * 2 // 3, out.height * 2 // 3), Image.LANCZOS)
    out.save(opp.HERE / "o08b_pchchy.jpg", quality=90)
    print(out.size)


if __name__ == "__main__":
    main()
