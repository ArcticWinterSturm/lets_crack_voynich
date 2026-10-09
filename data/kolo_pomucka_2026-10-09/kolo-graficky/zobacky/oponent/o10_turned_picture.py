"""
Opponent: the row of f57v and ring 3 under it, unrolled from the scan quarter by quarter, with ring 3 as drawn
and turned by a given angle. Violet frames: signs of the row the book does not write. Red frame and line: a
mark of ring 3 whose middle stands within a degree of the middle of such a sign. Blue frame: a mark that does
not. yf is drawn as two marks, y and f.

Run from data/ with the angle as the only argument (default 63).
"""

from __future__ import annotations

import sys
import numpy
import o02_k1_nulls as nulls
import opp
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PER_DEGREE = 17
ROW_BAND = (848, 992)
THIRD_BAND = (652, 808)
GAP = 26
VIOLET, RED, BLUE = (123, 31, 162), (215, 0, 0), (0, 110, 200)


def quarter_sheet(quarter: int, by: float, row: list[nulls.Item], third: list[nulls.Item], special: set[int]) -> Image.Image:
    font = ImageFont.truetype(FONT, 15)
    first, last = row[quarter * 17], row[quarter * 17 + 16]
    start = first[1] - 5
    span = (last[2] - first[1]) % 360 + 10
    top = opp.strip(start, span, *ROW_BAND, per_degree=PER_DEGREE)
    bottom = opp.strip(start - by, span, *THIRD_BAND, per_degree=PER_DEGREE)
    width = top.shape[1]
    sheet = Image.new("RGB", (width, top.shape[0] + bottom.shape[0] + 3 * GAP), "white")
    sheet.paste(Image.fromarray(numpy.clip(top, 0, 255).astype("uint8")), (0, GAP))
    sheet.paste(Image.fromarray(numpy.clip(bottom, 0, 255).astype("uint8")), (0, 2 * GAP + top.shape[0]))
    pen = ImageDraw.Draw(sheet)
    x = lambda angle: ((angle - start) % 360) * PER_DEGREE
    row_top, row_bottom = GAP, GAP + top.shape[0]
    third_top, third_bottom = 2 * GAP + top.shape[0], 2 * GAP + top.shape[0] + bottom.shape[0]
    for index in range(quarter * 17, quarter * 17 + 17):
        sign = row[index]
        pen.text((x(nulls.middle(sign)) - 4 * len(sign[0]), 4), sign[0], fill=VIOLET if index % 17 in special else (90, 90, 90), font=font)
        if index % 17 in special:
            half = (sign[2] - sign[1]) % 360 / 2 * PER_DEGREE
            pen.rectangle([x(nulls.middle(sign)) - half - 4, row_top + 22, x(nulls.middle(sign)) + half + 4, row_bottom - 14], outline=VIOLET, width=3)
    turned = nulls.split(nulls.turned(third, by))
    for item in turned:
        if (nulls.middle(item) - start) % 360 > span:
            continue
        mark = item[0] in nulls.MARKS
        pen.text((x(nulls.middle(item)) - (item[2] - item[1]) % 360 / 2 * PER_DEGREE, row_bottom + 5), item[0], fill=(170, 0, 0) if mark else (0, 40, 150), font=font)
        if not mark:
            continue
        place, off = nulls.nearest(row, nulls.middle(item))
        hit = place % 17 in special and abs(off) <= nulls.TIGHT
        half = (item[2] - item[1]) % 360 / 2 * PER_DEGREE
        centre = x(nulls.middle(item))
        pen.rectangle([centre - half - 4, third_top + 26, centre + half + 4, third_bottom - 22], outline=RED if hit else BLUE, width=3)
        if hit:
            at = x(nulls.middle(row[place]))
            pen.line([(at, row_bottom - 14), (at, third_top + 26)], fill=RED, width=3)
    pen.text((6, third_bottom + 4), f"Q{quarter + 1}: row above, ring 3 below, ring 3 turned by {by:+.1f} degrees", fill=(0, 0, 0), font=font)
    return sheet


def main() -> None:
    by = float(sys.argv[1]) if len(sys.argv) > 1 else 63.0
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    special = {index for index in range(17) if row[index][0] in opp.SPECIAL}
    sheets = [quarter_sheet(quarter, by, row, third, special) for quarter in range(4)]
    out = Image.new("RGB", (max(sheet.width for sheet in sheets), sum(sheet.height + 10 for sheet in sheets)), "white")
    y = 0
    for sheet in sheets:
        out.paste(sheet, (0, y))
        y += sheet.height + 10
    name = f"o10_ring3_turned_{by:+.1f}.jpg".replace("+", "plus").replace("-", "minus")
    out.save(opp.HERE / name, quality=88)
    print(name, out.size, nulls.counts(nulls.turned(third, by), row, special))


if __name__ == "__main__":
    main()
