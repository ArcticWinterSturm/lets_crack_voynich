"""
Opponent, K1: the finder's example, the sign 171 of the row in the four quarters with ring 1 over it and ring 3
under it, cut from the scan on one angle axis (nine degrees either side of the middle of the sign).
"""

from __future__ import annotations

import numpy
import opp
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BANDS = (("prstenec1", 1050, 1215), ("prstenec2", 852, 990), ("prstenec3", 660, 804))
SIDE = 9.5
PER_DEGREE = 26


def main() -> None:
    wheel = opp.wheel()
    font = ImageFont.truetype(FONT, 15)
    signs = [sign for sign in wheel.standing(opp.ROW) if sign.text == "171"]
    tiles = []
    for quarter, sign in enumerate(signs):
        start = sign.middle - SIDE
        parts = []
        for name, inner, outer in BANDS:
            band = opp.strip(start, 2 * SIDE, inner, outer, per_degree=PER_DEGREE)
            picture = Image.fromarray(numpy.clip(band, 0, 255).astype("uint8"))
            sheet = Image.new("RGB", (picture.width, picture.height + 20), "white")
            sheet.paste(picture, (0, 20))
            pen = ImageDraw.Draw(sheet)
            for item in wheel.standing(name):
                if opp.apart(item.middle, sign.middle) <= SIDE + 3:
                    x = opp.signed(item.start, start) * PER_DEGREE
                    pen.text((max(x, 0), 2), item.shown, fill=(123, 31, 162) if item.text.isdigit() or item.text == "169v" else (0, 40, 150), font=font)
            parts.append(sheet)
        tile = Image.new("RGB", (parts[0].width, sum(part.height for part in parts) + 24), "white")
        y = 24
        ImageDraw.Draw(tile).text((4, 2), f"quarter {quarter + 1}: 171 at {sign.middle:.0f} deg", fill=(0, 0, 0), font=font)
        for part in parts:
            tile.paste(part, (0, y))
            y += part.height
        pen = ImageDraw.Draw(tile)
        for edge in (sign.start, sign.end):
            x = opp.signed(edge, start) * PER_DEGREE
            pen.line([(x, 24), (x, tile.height)], fill=(215, 0, 0), width=1)
        tiles.append(tile)
    out = Image.new("RGB", (tiles[0].width * 2 + 10, tiles[0].height * 2 + 10), "white")
    for index, tile in enumerate(tiles):
        out.paste(tile, ((index % 2) * (tile.width + 10), (index // 2) * (tile.height + 10)))
    out.save(opp.HERE / "o13_example_171.jpg", quality=88)
    print(out.size)


if __name__ == "__main__":
    main()
