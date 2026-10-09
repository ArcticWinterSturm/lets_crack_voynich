"""
Play: the column of f49v beside the row of the wheel. The column cut from the scan of f49v enlarged, group
by group (f o r y e c-reversed | p o 2 y e c-reversed twice), and the end and the start of the row of f57v
(171 y c 172 | o l d r) straightened for the four quarters, to compare the shapes by eye.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import geo
import zob
from PIL import Image
from PIL import ImageDraw

F49V = "scans/f49v.jpg"
GROUPS = {"f o r y e ɔ": (200, 510), "k s | p o 2 y e ɔ": (510, 900), "164 | p o 2 y e ɔ": (895, 1200), "d y e k y": (1195, 1420)}
LEFT, RIGHT, ZOOM = 350, 520, 5


def column() -> Image.Image:
    scan = Image.open(F49V).convert("RGB")
    cuts = []
    for name, (top, bottom) in GROUPS.items():
        cut = scan.crop((LEFT, top, RIGHT, bottom))
        cut = cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS).rotate(90, expand=True)
        ImageDraw.Draw(cut).text((6, 4), name + "   (column turned: top of the leaf is on the left)", fill=(0, 0, 160), font=zob.font(18), stroke_width=2, stroke_fill="white")
        cuts.append(cut)
    width = max(cut.width for cut in cuts)
    page = Image.new("RGB", (width, sum(cut.height for cut in cuts) + 8 * len(cuts)), "white")
    at = 0
    for cut in cuts:
        page.paste(cut, (0, at))
        at += cut.height + 8
    return page


def row_ends() -> Image.Image:
    made = geo.wheel()
    strips = []
    for quarter in range(1, 5):
        first = geo.cell(made, quarter, 14)
        span = 44
        strip = zob.band(*zob.BANDS[geo.ROW], first.start - 2, span, 42.0, 2.2)
        pen = ImageDraw.Draw(strip)
        for place in geo.row(made):
            offset = (place.middle - (first.start - 2)) % 360
            if offset <= span:
                pen.text((offset * 42.0, 4), place.sign, fill=(160, 0, 0), font=zob.font(20), anchor="ma", stroke_width=2, stroke_fill="white")
        pen.text((6, strip.height - 26), f"row, end of quarter {quarter} and start of the next", fill=(0, 0, 160), font=zob.font(18), stroke_width=2, stroke_fill="white")
        strips.append(strip)
    width = max(strip.width for strip in strips)
    page = Image.new("RGB", (width, sum(strip.height for strip in strips) + 8 * len(strips)), "white")
    at = 0
    for strip in strips:
        page.paste(strip, (0, at))
        at += strip.height + 8
    return page


def main() -> None:
    column().save(geo.HERE / "g04_f49v_column.jpg", quality=90)
    row_ends().save(geo.HERE / "g04_row_ends.jpg", quality=90)
    print("g04_f49v_column.jpg, g04_row_ends.jpg")


if __name__ == "__main__":
    main()
