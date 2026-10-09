"""
Cuts out of the scans of f57v and f66r for the places where a candidate of the direction "frame and fill"
stands on the shape of one sign, put on sheets with a label over every cut:

  sheet_169_170   the sign beside dary on f66r (the transliteration has 169) next to the signs 169 and 170 of
                  the row in all four quarters, the 170 and the doubted r of ring 4, and the other numbered
                  signs of the column of f66r
  sheet_f_p       every gallows f or p of the wheel: the ninth place of the row four times, the items of
                  rings 1, 3 and 4, and the two inscriptions of the centre that have one
  sheet_centre    the centre inscriptions oparairdly and ocfhor okear larger, with the quarter boundary

A cut of the wheel is turned so that the outer edge is up and clockwise runs to the right.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import math
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
WHEEL = Path("scans/f57v.jpg")
LEAF = Path("scans/f66r.jpg")
CENTRE = (1728, 1459)
BANDS = {"1": (1020, 1340), "2": (827, 1020), "3": (639, 827), "4": (505, 639)}
ZOOM = 4
LABEL = 26
ROW_169 = [(354.1, 359.3), (88.2, 92.4), (178.3, 183.1), (258.2, 263.1)]
ROW_170 = [(15.8, 17.8), (103.7, 108.8), (194.2, 196.6), (277.0, 280.1)]
ROW_171 = [(20.9, 26.4), (110.8, 117.7), (197.8, 204.2), (281.2, 287.9)]
ROW_R = [(8.85, 11.6), (98.7, 101.55), (189.5, 191.85), (272.2, 274.55)]
ROW_NINTH = [(348.0, 352.15), (82.25, 87.65), (172.7, 177.75), (251.85, 257.95)]
COLUMN = {"f": (761, 812), "169?": (845, 885), "x": (898, 932), "c": (1785, 1820), "172": (1850, 1895), "195": (2105, 2152), "f (2)": (1268, 1341), "f (3)": (1342, 1409), "f (4)": (1703, 1762), "p": (2474, 2545)}
SIGNS_X = (225, 390)


def main() -> None:
    wheel = Image.open(WHEEL).convert("RGB")
    leaf = Image.open(LEAF).convert("RGB")

    numbered = []
    for name in ("f", "169?", "x"):
        numbered.append((f"f66r {name}", leaf_cut(leaf, COLUMN[name])))
    numbered += [(f"row 169v Q{quarter + 1}", wheel_cut(wheel, "2", *span, pad=2.0)) for quarter, span in enumerate(ROW_169)]
    numbered += [(f"row 170 Q{quarter + 1}", wheel_cut(wheel, "2", *span, pad=2.5)) for quarter, span in enumerate(ROW_170)]
    numbered += [("ring4 170 Q1", wheel_cut(wheel, "4", 359.6, 4.4, pad=2.0)), ("ring4 r? Q2", wheel_cut(wheel, "4", 104.0, 108.5, pad=2.5)), ("ring4 c Q1", wheel_cut(wheel, "4", 7.7, 12.35, pad=2.0))]
    numbered += [(f"row r? Q{quarter + 1}", wheel_cut(wheel, "2", *span, pad=2.5)) for quarter, span in enumerate(ROW_R)]
    numbered += [("ring3 vo Q3", wheel_cut(wheel, "3", 173.2, 179.45, pad=2.0))]
    numbered += [(f"row 171 Q{quarter + 1}", wheel_cut(wheel, "2", *span, pad=1.5)) for quarter, span in enumerate(ROW_171)]
    numbered += [(f"f66r {name}", leaf_cut(leaf, COLUMN[name])) for name in ("c", "172", "195")]
    sheet(numbered, 6).save(HERE / "sheet_169_170.png")

    gallows = [(f"row 9th Q{quarter + 1}", wheel_cut(wheel, "2", *span, pad=1.5)) for quarter, span in enumerate(ROW_NINTH)]
    gallows += [
        ("r1 Q1 soefchees", wheel_cut(wheel, "1", 357.75, 8.4)),
        ("r1 Q1 defo", wheel_cut(wheel, "1", 30.2, 35.15)),
        ("r1 Q1 f (o)", wheel_cut(wheel, "1", 37.05, 41.8)),
        ("r1 Q2 ofol", wheel_cut(wheel, "1", 61.8, 67.2)),
        ("r1 Q3 pchchy", wheel_cut(wheel, "1", 148.35, 156.25)),
        ("r1 Q3 opaiin", wheel_cut(wheel, "1", 166.1, 174.7)),
        ("r3 Q1 ofchey", wheel_cut(wheel, "3", 329.3, 341.9)),
        ("r3 Q2 yf", wheel_cut(wheel, "3", 66.7, 75.05)),
        ("r4 Q1 f", wheel_cut(wheel, "4", 13.5, 20.5)),
    ]
    gallows += [(f"f66r column {name}", leaf_cut(leaf, COLUMN[name])) for name in ("f", "f (2)", "f (3)", "f (4)", "p")]
    sheet(gallows, 5).save(HERE / "sheet_f_p.png")

    centre = [
        ("centre arc 118-160 deg, r 380-505 (oparairdly); line = 134.1", arc_cut(wheel, 118.0, 160.0, 380, 505, mark=134.1)),
        ("centre spoke ocfhor okear, heading 225.5 (centre left, rim right)", spoke_cut(wheel, 225.5, 60, 505, 110)),
    ]
    sheet(centre, 1).save(HERE / "sheet_centre.png")
    print("written:", ", ".join(sorted(path.name for path in HERE.glob("sheet_*.png"))))


def wheel_cut(scan: Image.Image, ring: str, start: float, end: float, pad: float = 1.0) -> Image.Image:
    """
    An item of a ring between two angles, with some degrees of room on both sides, standing upright.
    """
    inner, outer = BANDS[ring]
    return arc_cut(scan, start - pad, end + pad, inner, outer)


def arc_cut(scan: Image.Image, start: float, end: float, inner: float, outer: float, mark: float | None = None) -> Image.Image:
    span = (end - start) % 360
    middle = (start + span / 2) % 360
    radius = (inner + outer) / 2
    wide = 2 * outer * math.sin(math.radians(span / 2))
    high = outer - inner
    half = int(math.hypot(wide, high) / 2) + 8
    x, y = at(radius, middle)
    window = scan.crop((int(x) - half, int(y) - half, int(x) + half, int(y) + half)).rotate(middle, resample=Image.BICUBIC)
    box = (half - int(wide / 2), half - int(high / 2), half + int(wide / 2), half + int(high / 2))
    cut = window.crop(box)
    cut = cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS)
    if mark is not None:
        offset = math.radians(((mark - middle + 180) % 360) - 180)
        place = cut.width / 2 + radius * math.sin(offset) * ZOOM
        ImageDraw.Draw(cut).line((place, 0, place, cut.height), fill=(200, 0, 0), width=2)
    return cut


def spoke_cut(scan: Image.Image, heading: float, inner: float, outer: float, wide: float) -> Image.Image:
    """
    A strip along a ray of the wheel, turned so that the centre of the wheel is on the left and the rim on
    the right.
    """
    radius = (inner + outer) / 2
    long = outer - inner
    half = int(math.hypot(long, wide) / 2) + 8
    x, y = at(radius, heading)
    window = scan.crop((int(x) - half, int(y) - half, int(x) + half, int(y) + half)).rotate(heading - 90, resample=Image.BICUBIC)
    cut = window.crop((half - int(long / 2), half - int(wide / 2), half + int(long / 2), half + int(wide / 2)))
    return cut.resize((cut.width * 3, cut.height * 3), Image.LANCZOS)


def leaf_cut(scan: Image.Image, rows: tuple[int, int]) -> Image.Image:
    top, bottom = rows
    cut = scan.crop((SIGNS_X[0], top - 12, SIGNS_X[1], bottom + 12))
    return cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS)


def at(radius: float, angle: float) -> tuple[float, float]:
    turn = math.radians(angle)
    return CENTRE[0] + radius * math.sin(turn), CENTRE[1] - radius * math.cos(turn)


def sheet(cuts: list[tuple[str, Image.Image]], columns: int) -> Image.Image:
    wide = max(cut.width for _, cut in cuts) + 12
    rows = [cuts[first : first + columns] for first in range(0, len(cuts), columns)]
    heights = [max(cut.height for _, cut in row) + LABEL + 10 for row in rows]
    page = Image.new("RGB", (wide * columns, sum(heights)), "white")
    draw = ImageDraw.Draw(page)
    top = 0
    for row, high in zip(rows, heights):
        for column, (name, cut) in enumerate(row):
            draw.text((column * wide + 6, top + 4), name, fill=(0, 0, 0))
            page.paste(cut, (column * wide + 6, top + LABEL))
        top += high
    return page


if __name__ == "__main__":
    main()
