"""
Opponent, K2 and K3: the start of the four rings (290 to 322 degrees) unrolled on one angle axis, every ring
at the same scale of angle, with the items of the table marked under each band.
"""

from __future__ import annotations

import numpy
import opp
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
START, SPAN, PER_DEGREE = 288.0, 36.0, 44
BANDS = (("prstenec1", 1040, 1330), ("prstenec2", 850, 990), ("prstenec3", 656, 806), ("prstenec4", 494, 624))


def main() -> None:
    wheel = opp.wheel()
    font = ImageFont.truetype(FONT, 20)
    small = ImageFont.truetype(FONT, 13)
    sheets = []
    for name, inner, outer in BANDS:
        band = opp.strip(START, SPAN, inner, outer, per_degree=PER_DEGREE)
        picture = Image.fromarray(numpy.clip(band, 0, 255).astype("uint8"))
        sheet = Image.new("RGB", (picture.width, picture.height + 34), "white")
        sheet.paste(picture, (0, 34))
        pen = ImageDraw.Draw(sheet)
        for degree in range(int(START), int(START + SPAN) + 1):
            x = (degree - START) * PER_DEGREE
            pen.line([(x, 26), (x, 34)], fill=(0, 0, 0), width=1)
            if degree % 2 == 0:
                pen.text((x + 2, 22), str(degree % 360), fill=(110, 110, 110), font=small)
        for item in wheel.standing(name):
            if (item.middle - START) % 360 > SPAN:
                continue
            x0 = ((item.start - START) % 360) * PER_DEGREE
            x1 = ((item.end - START) % 360) * PER_DEGREE
            pen.line([(x0, 20), (x1, 20)], fill=(200, 0, 0), width=3)
            pen.text((x0, 0), item.shown, fill=(0, 40, 170), font=font)
        sheets.append(sheet)
    out = Image.new("RGB", (max(sheet.width for sheet in sheets), sum(sheet.height for sheet in sheets) + 8 * len(sheets)), "white")
    at = 0
    for sheet in sheets:
        out.paste(sheet, (0, at))
        at += sheet.height + 8
    out.save(opp.HERE / "o04_start.jpg", quality=88)
    print(out.size)


if __name__ == "__main__":
    main()
