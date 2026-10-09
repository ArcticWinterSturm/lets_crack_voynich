"""
Opponent of direction "citelnost": the position "ring 4 four places clockwise" drawn from the scan, so that the
eye can say what stands under what.

For a sector of the wheel the row (ring 2) is straightened on top and ring 4 under it three times: as drawn,
turned four places of the row (21.18 degrees) and turned so that its beak stands exactly under the first beak
of the row (22.65 degrees). A thin line comes down from the middle of every sign of the row; under each band
stand the readings of the items of ring 4 where they stand in that band.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/op_turned_picture.py <this folder>
"""

from __future__ import annotations

import sys
import op_scan
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

ROW = "prstenec2"
INNER = "prstenec4"
PLACE = 360 / 68
PER_DEGREE = 34
SECTORS = {"zacatek_l_o_v": (296.0, 340.0), "y_pod_l": (40.0, 62.0), "o_pod_y_a_y_pod_o": (108.0, 142.0), "y_pod_p": (160.0, 184.0)}
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ROW_INK = "#b00000"
INNER_INK = "#0a2f9c"
GUIDE = "#00a651"
LABEL = 30


def main() -> None:
    folder = Path(sys.argv[1])
    scan = op_scan.read_scan()
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    beak = wheel.copy().align(wheel.place("4:v"), wheel.place("2:v"))
    turns = (("jak je nakresleno", 0.0), (f"o čtyři místa (+{4 * PLACE:.1f}°)", 4 * PLACE), (f"zobáček přesně pod zobáčkem (+{beak:.1f}°)", beak))
    for name, (start, end) in SECTORS.items():
        sheet = drawn_sector(scan, wheel, start, end, turns)
        sheet.save(folder / f"otoceni_{name}.jpg", quality=92)
        print(f"{name}: {sheet.size}")


def drawn_sector(scan, wheel: virtual.Wheel, start: float, end: float, turns: tuple[tuple[str, float], ...]) -> Image.Image:
    text, bold = ImageFont.truetype(SANS, 20), ImageFont.truetype(BOLD, 22)
    row_inner, row_outer = op_scan.CUTS[ROW]
    ring_inner, ring_outer = op_scan.CUTS[INNER]
    width = int((end - start) * PER_DEGREE)
    row_band = op_scan.straightened(scan, row_inner, row_outer, start, end, PER_DEGREE)
    bands = [(title, by, op_scan.straightened(scan, ring_inner, ring_outer, start - by, end - by, PER_DEGREE, 1.6)) for title, by in turns]
    height = LABEL * 2 + row_band.height + sum(LABEL + band.height + LABEL for _, _, band in bands) + 10
    sheet = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(sheet)

    draw.text((8, 2), "řada (2. prstenec)", font=bold, fill=ROW_INK)
    sheet.paste(row_band, (0, LABEL))
    row = [item for item in wheel.standing(ROW) if (item.middle - start) % 360 <= end - start]
    for item in row:
        x = ((item.middle - start) % 360) * PER_DEGREE
        draw.text((x - 6 * len(item.shown), LABEL + row_band.height + 2), item.shown, font=bold, fill=ROW_INK)

    top = LABEL * 2 + row_band.height
    for title, by, band in bands:
        draw.text((8, top + 2), f"4. prstenec, {title}", font=bold, fill=INNER_INK)
        sheet.paste(band, (0, top + LABEL))
        for item in wheel.standing(INNER):
            middle = (item.middle + by) % 360
            if (middle - start) % 360 > end - start:
                continue

            x = ((middle - start) % 360) * PER_DEGREE
            draw.text((x - 6 * len(item.shown), top + LABEL + band.height + 2), item.shown, font=text, fill=INNER_INK)
        top += LABEL + band.height + LABEL

    for item in row:
        x = ((item.middle - start) % 360) * PER_DEGREE
        draw.line((x, LABEL + row_band.height - 30, x, height - 4), fill=GUIDE, width=2)
    return sheet


if __name__ == "__main__":
    main()
