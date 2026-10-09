"""
Opponent, K4: every item of the rings with f or p cut from the scan, to see the loops of the gallows.
"""

from __future__ import annotations

import numpy
import opp
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
WIDE = {"prstenec1": (1050, 1235), "prstenec2": (850, 1010), "prstenec3": (660, 830), "prstenec4": (500, 640)}
CUTS = (
    ("ring 1 soefchees (Q1)", "prstenec1", 357.0, 12.5),
    ("ring 1 defo, f o (Q1)", "prstenec1", 29.5, 13.0),
    ("ring 1 ofol (Q2)", "prstenec1", 61.0, 7.5),
    ("ring 3 ofchey (Q1)", "prstenec3", 328.5, 14.5),
    ("ring 3 yf (Q2)", "prstenec3", 66.0, 10.0),
    ("ring 4 f (Q1)", "prstenec4", 12.5, 9.5),
    ("row f Q1", "prstenec2", 347.0, 6.5),
    ("row f Q2", "prstenec2", 81.5, 7.0),
    ("ring 1 pchchy (Q3)", "prstenec1", 147.5, 10.0),
    ("ring 1 opaiin (Q3)", "prstenec1", 165.5, 10.0),
    ("row p Q3", "prstenec2", 172.0, 6.5),
    ("row p Q4", "prstenec2", 251.0, 7.5),
)
PER_DEGREE = 50


def main() -> None:
    font = ImageFont.truetype(FONT, 18)
    tiles = []
    for title, name, start, span in CUTS:
        inner, outer = WIDE[name]
        band = opp.strip(start, span, inner, outer, per_degree=PER_DEGREE * (1130 / ((inner + outer) / 2)) ** 0)
        picture = Image.fromarray(numpy.clip(band, 0, 255).astype("uint8"))
        scale = 1.6 if name in ("prstenec3", "prstenec4", "prstenec2") else 1.6
        picture = picture.resize((int(picture.width * 1.0), int(picture.height * scale)), Image.LANCZOS)
        tile = Image.new("RGB", (picture.width, picture.height + 26), "white")
        tile.paste(picture, (0, 26))
        ImageDraw.Draw(tile).text((4, 2), title, fill=(0, 0, 0), font=font)
        tiles.append(tile)
    rows = [tiles[0:3], tiles[3:6], tiles[6:9], tiles[9:12]]
    width = max(sum(tile.width + 8 for tile in row) for row in rows)
    height = sum(max(tile.height for tile in row) + 8 for row in rows)
    out = Image.new("RGB", (width, height), "white")
    y = 0
    for row in rows:
        x = 0
        for tile in row:
            out.paste(tile, (x, y))
            x += tile.width + 8
        y += max(tile.height for tile in row) + 8
    out.save(opp.HERE / "o08_f_and_p.jpg", quality=88)
    print(out.size)


if __name__ == "__main__":
    main()
