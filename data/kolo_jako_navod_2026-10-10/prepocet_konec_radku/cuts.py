"""
Pieces cut out of the scans for the second count of the report 'konec_radku'.

The wheel of f57v is straightened by my own unwrap: the angle runs to the right (clockwise from the top),
the outer ring is up. A thin black line marks an angle when given. Lines of f66r and f49v are cut by the
line boxes of the project.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import json
import math
import numpy
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
CENTRE = (1728, 1459)
BANDS = {1: (1069, 1180), 2: (871, 971), 3: (677, 783), 4: (514, 601)}


def main() -> None:
    wheel = numpy.asarray(Image.open("scans/f57v.jpg").convert("RGB"))
    for name, start, end, seam in (("seam_219", 203, 236, 219.12), ("seam_045", 28, 68, 44.67), ("seam_134", 118, 150, 134.1), ("seam_304", 286, 326, 304.27)):
        strip = unwrap(wheel, start, end, 480, 1215, 9, marks=(seam,))
        strip.save(HERE / f"{name}.jpg", quality=90)

    unwrap(wheel, 356, 24, 1040, 1200, 26, marks=()).save(HERE / "ring1_l_m.jpg", quality=92)
    unwrap(wheel, 309, 352, 490, 625, 16, marks=()).save(HERE / "ring4_l_r_m.jpg", quality=92)
    unwrap(wheel, 305, 352, 490, 990, 12, marks=()).save(HERE / "row_over_ring4_start.jpg", quality=92)
    pieces = [unwrap(wheel, a, b, 850, 990, 22, marks=()) for a, b in ((338, 353), (73, 88), (163, 178), (243, 258))]
    side_by_side(pieces).save(HERE / "row_m_four_copies.jpg", quality=92)
    unwrap(wheel, 40, 66, 640, 1200, 14, marks=(44.67, 52.45, 63.8)).save(HERE / "rkedam_over_dkedar.jpg", quality=92)
    unwrap(wheel, 204, 226, 640, 1200, 16, marks=(219.12, 220.1)).save(HERE / "daram_over_kedar.jpg", quality=92)
    unwrap(wheel, 60, 76, 330, 640, 18, marks=(71.8,)).save(HERE / "otodaram_under_r.jpg", quality=92)

    for page, loci, scale in (("f49v", ("f49v.8", "f49v.24", "f49v.32", "f49v.38", "f49v.46"), 3), ("f66r", ("f66r.50", "f66r.54", "f66r.63", "f66r.65", "f66r.69", "f66r.70", "f66r.74"), 2)):
        boxes = json.loads(Path(f"line_boxes/{page}.json").read_text())["pages"][0]["lines"]
        scan = Image.open(f"scans/{page}.jpg").convert("RGB")
        for line in boxes:
            if line["locus"] not in loci:
                continue
            xs = [x for polygon in line["polygons"] for x, _ in polygon]
            ys = [y for polygon in line["polygons"] for _, y in polygon]
            whole = scan.crop((max(0, min(xs) - 260), min(ys) - 25, min(scan.width, max(xs) + 60), max(ys) + 25))
            whole.save(HERE / f"{line['locus'].replace('.', '_')}_whole.jpg", quality=90)
            width = 420 if page == "f49v" else 620
            end = scan.crop((max(xs) - width, min(ys) - 30, min(scan.width, max(xs) + 50), max(ys) + 30))
            end.resize((end.width * scale, end.height * scale), Image.LANCZOS).save(HERE / f"{line['locus'].replace('.', '_')}_end.jpg", quality=92)

    leaf = Image.open("scans/f66r.jpg").convert("RGB")
    boxes = {line["locus"]: line for line in json.loads(Path("line_boxes/f66r.json").read_text())["pages"][0]["lines"]}
    top = min(y for polygon in boxes["f66r.63"]["polygons"] for _, y in polygon) - 60
    bottom = max(y for polygon in boxes["f66r.81"]["polygons"] for _, y in polygon) + 40
    margin = leaf.crop((0, top, 900, bottom))
    margin.save(HERE / "f66r_margin_63_81.jpg", quality=90)
    left = min(x for polygon in boxes["f66r.63"]["polygons"] for x, _ in polygon)
    print("f66r line boxes, top and bottom of each line at its left end, and its left edge:")
    for locus, line in boxes.items():
        points = [point for polygon in line["polygons"] for point in polygon]
        low = min(x for x, _ in points)
        heights = [y for x, y in points if x == low]
        print(locus, "left", low, "y", min(heights), max(heights), "right", max(x for x, _ in points))
    print("left edge of line 63:", left)

    column = Image.open("scans/f49v.jpg").convert("RGB")
    column.crop((250, 230, 1000, 1000)).save(HERE / "f49v_upper_half.jpg", quality=90)
    column.crop((250, 950, 1100, 1500)).save(HERE / "f49v_lower_half.jpg", quality=90)


def unwrap(scan: numpy.ndarray, start: float, end: float, inner: int, outer: int, per_degree: int, marks: tuple[float, ...]) -> Image.Image:
    span = (end - start) % 360
    width, height = int(span * per_degree), outer - inner
    angles = numpy.radians(start + numpy.arange(width) / per_degree)
    radii = outer - numpy.arange(height)
    xs = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    ys = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    xs = numpy.clip(numpy.rint(xs).astype(int), 0, scan.shape[1] - 1)
    ys = numpy.clip(numpy.rint(ys).astype(int), 0, scan.shape[0] - 1)
    picture = Image.fromarray(scan[ys, xs])
    draw = ImageDraw.Draw(picture)
    for mark in marks:
        x = int(((mark - start) % 360) * per_degree)
        draw.line((x, 0, x, height), fill=(0, 0, 0), width=1)
    for degree in range(math.ceil(start), math.ceil(start) + int(span) + 1):
        x = int(((degree - start) % 360) * per_degree)
        draw.line((x, 0, x, 10 if degree % 5 else 22), fill=(200, 0, 0), width=1)
        if degree % 5 == 0:
            draw.text((x + 2, 10), str(degree % 360), fill=(200, 0, 0))
    return picture


def side_by_side(pieces: list[Image.Image]) -> Image.Image:
    out = Image.new("RGB", (sum(piece.width for piece in pieces) + 10 * len(pieces), max(piece.height for piece in pieces)), (255, 255, 255))
    x = 0
    for piece in pieces:
        out.paste(piece, (x, 0))
        x += piece.width + 10
    return out


if __name__ == "__main__":
    main()
