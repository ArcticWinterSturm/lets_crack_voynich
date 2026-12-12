"""
Picture for play S5: ring 1 of each quarter unrolled, and under it the same band folded over the axis of
the quarter (mirrored), so that what stands at the same distance before and after the axis stands one
over the other. The axis of each quarter is where the listing s5 puts the middle of its mirror.
"""
import sys
from pathlib import Path
import numpy
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "zobacky"))
import zob

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
AXES = {1: 353.2, 2: 91.95, 3: 178.65, 4: 258.1}
HALF = 44.0
PER_DEGREE = 26.0
INNER, OUTER = 1040, 1330


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT, size)


made = zob.build()
rows = []
for quarter, axis in AXES.items():
    strip = zob.band(INNER, OUTER, axis - HALF, 2 * HALF, PER_DEGREE, 0.62)
    folded = Image.fromarray(numpy.fliplr(numpy.asarray(strip)))
    width, height = strip.size
    panel = Image.new("RGB", (width, 2 * height + 96), "white")
    panel.paste(strip, (0, 44))
    panel.paste(folded, (0, height + 70))
    draw = ImageDraw.Draw(panel)
    draw.text((6, 4), f"quarter {quarter}, ring 1, axis at {axis:.1f}°: as it stands at the top, folded over the axis below", fill="black", font=font(20))
    middle = width / 2
    draw.line([(middle, 30), (middle, panel.height)], fill=(220, 0, 0), width=3)
    for item in made.standing("prstenec1"):
        offset = (item.middle - axis + 180) % 360 - 180
        if abs(offset) > HALF:
            continue
        mark = len(item.text) <= 2
        colour = (176, 0, 0) if mark else (10, 47, 156)
        draw.text((middle + offset * PER_DEGREE, 30), item.shown, fill=colour, font=font(17), anchor="ma", stroke_width=2, stroke_fill="white")
        draw.text((middle - offset * PER_DEGREE, height + 56), item.shown, fill=colour, font=font(17), anchor="ma", stroke_width=2, stroke_fill="white")
    for degrees in range(-40, 41, 10):
        x = middle + degrees * PER_DEGREE
        draw.line([(x, panel.height - 22), (x, panel.height - 14)], fill="black", width=2)
        draw.text((x, panel.height - 13), f"{abs(degrees)}°", fill=(80, 80, 80), font=font(12), anchor="ma")
    rows.append(panel)
    panel.save(HERE / f"fig_fold_ring1_q{quarter}.jpg", quality=90)
    print(quarter, panel.size)
page = Image.new("RGB", (max(row.width for row in rows), sum(row.height for row in rows) + 12 * len(rows)), "white")
at = 0
for row in rows:
    page.paste(row, (0, at))
    at += row.height + 12
page.save(HERE / "fig_fold_ring1.jpg", quality=88)
print(page.size)
