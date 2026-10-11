"""
Cuts of the scans for the second count: pieces of the wheel of f57v straightened (the angle runs to the right,
the outer side is up, so a sign stands upright), and lines of the leaves cut by their line boxes.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> OUT_FOLDER
"""

from __future__ import annotations

import sys
import json
import math
import numpy
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

CENTRE = (1728, 1459)
WHEEL = Path("scans/f57v.jpg")
BOXES = Path("line_boxes")
ZOOM = 3.0
STRIPS = {
    "kedar_a_sousede": [("3. prstenec 196 az 233: sh kedar dal", 196, 233, 645, 830), ("3. prstenec 180 az 198: tchor", 178, 199, 645, 830), ("3. prstenec 314 az 328: otey", 314, 328, 645, 830), ("3. prstenec 47 az 66: dkedar", 46, 66, 645, 830), ("3. prstenec 6 az 22: okeeod", 6, 22, 645, 830), ("3. prstenec 30 az 48: lkeeol", 30, 48, 645, 830), ("3. prstenec 129 az 143: eeety", 129, 143, 645, 830), ("4. prstenec 173 az 226: teodar otodal", 173, 226, 505, 645)],
    "stred_obloukem": [("olkeedal 192 az 230", 190, 232, 330, 470), ("otodaram 40 az 75", 38, 77, 380, 520), ("oparairdly 122 az 158", 120, 160, 400, 530), ("otardaly 250 az 310", 248, 312, 160, 330)],
    "stred_paprskem": [("okeely kolem 135", 118, 152, 90, 260), ("ocfhor okear kolem 225", 208, 242, 60, 360), ("arkaldy kolem 327", 310, 344, 90, 330)],
    "prvni_prstenec_s_y": [("1. prstenec 88 az 134: yty s y daiir otey dshdy", 88, 134, 1020, 1200), ("rada pod nim", 88, 134, 830, 1020), ("3. prstenec pod nim", 88, 134, 645, 830)],
    "prvni_prstenec_zacatek": [("1. prstenec 296 az 352: saiin v saly soeos vs ar okees", 296, 352, 1020, 1200), ("3. prstenec 290 az 356: v daiin otey ofchey shes", 290, 356, 645, 830)],
    "sev_219": [("1. prstenec 200 az 250: okeey daram qokar okal okal", 200, 250, 1020, 1200), ("rada", 200, 250, 830, 1020), ("3. prstenec", 200, 250, 645, 830)],
}
LINES = {
    "f66r_radky_tikaji": ("f66r", ["f66r.51", "f66r.54", "f66r.67", "f66r.68", "f66r.70"]),
    "f66r_radky_50_53": ("f66r", ["f66r.50", "f66r.51", "f66r.52", "f66r.53"]),
    "f86v5_radek_7": ("c_86v_part_part_of_85_86_foldout", ["f86v5.6", "f86v5.7", "f86v5.8"]),
    "f43r_radek_7": ("f43r", ["f43r.6", "f43r.7", "f43r.8"]),
    "f41r_radky": ("f41r", ["f41r.1", "f41r.2", "f41r.4", "f41r.6", "f41r.7", "f41r.8", "f41r.10"]),
}


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    wheel = numpy.asarray(Image.open(WHEEL).convert("RGB"))
    for name, strips in STRIPS.items():
        cuts = [labelled(straightened(wheel, start, end, inner, outer), label) for label, start, end, inner, outer in strips]
        stacked(cuts).save(out / f"{name}.jpg", quality=92)
        for number, cut in enumerate(cuts, 1):
            cut.save(out / f"{name}_{number}.jpg", quality=92)
        print(f"written {out / name}.jpg and {len(cuts)} strips")
    for name, (scan, loci) in LINES.items():
        cuts = [labelled(cut, locus) for locus, cut in line_cuts(scan, loci)]
        stacked(cuts).save(out / f"{name}.jpg", quality=92)
        for (locus, _), cut in zip(line_cuts(scan, loci), cuts):
            cut.save(out / f"radek_{locus.replace('.', '_')}.jpg", quality=92)
        print(f"written {out / name}.jpg and {len(cuts)} lines")


def straightened(scan: numpy.ndarray, start: float, end: float, inner: float, outer: float) -> Image.Image:
    """
    The band between two radii from one angle to another, unrolled: the angle runs to the right at the scale of
    the middle radius, the outer radius is the top row.
    """
    span = (end - start) % 360
    middle = (inner + outer) / 2
    width = int(math.radians(span) * middle * ZOOM)
    height = int((outer - inner) * ZOOM)
    columns = numpy.radians(start + span * (numpy.arange(width) + 0.5) / width)
    rows = outer - (numpy.arange(height) + 0.5) / ZOOM
    x = CENTRE[0] + rows[:, None] * numpy.sin(columns)[None, :]
    y = CENTRE[1] - rows[:, None] * numpy.cos(columns)[None, :]
    return Image.fromarray(sampled(scan, x, y))


def sampled(scan: numpy.ndarray, x: numpy.ndarray, y: numpy.ndarray) -> numpy.ndarray:
    x = numpy.clip(x, 0, scan.shape[1] - 1.001)
    y = numpy.clip(y, 0, scan.shape[0] - 1.001)
    left, top = numpy.floor(x).astype(int), numpy.floor(y).astype(int)
    right_share, low_share = (x - left)[..., None], (y - top)[..., None]
    upper = scan[top, left] * (1 - right_share) + scan[top, left + 1] * right_share
    lower = scan[top + 1, left] * (1 - right_share) + scan[top + 1, left + 1] * right_share
    return (upper * (1 - low_share) + lower * low_share).astype(numpy.uint8)


def line_cuts(scan: str, loci: list[str]) -> list[tuple[str, Image.Image]]:
    boxes = json.loads((BOXES / f"{scan}.json").read_text())
    picture = Image.open(Path("scans") / boxes["scan"]).convert("RGB")
    found = {line["locus"]: line["polygons"] for page in boxes["pages"] for line in page.get("lines", [])}
    out = []
    for locus in loci:
        points = [point for polygon in found[locus] for point in polygon]
        left, right = min(x for x, _ in points) - 140, max(x for x, _ in points) + 30
        top, bottom = min(y for _, y in points) - 14, max(y for _, y in points) + 14
        cut = picture.crop((max(0, left), max(0, top), right, bottom))
        out.append((locus, cut.resize((int(cut.width * 1.6), int(cut.height * 1.6)), Image.LANCZOS)))
    return out


def labelled(picture: Image.Image, label: str) -> Image.Image:
    framed = Image.new("RGB", (picture.width, picture.height + 22), "white")
    framed.paste(picture, (0, 22))
    ImageDraw.Draw(framed).text((4, 4), label, fill="black")
    return framed


def stacked(pictures: list[Image.Image]) -> Image.Image:
    sheet = Image.new("RGB", (max(picture.width for picture in pictures), sum(picture.height + 6 for picture in pictures)), "white")
    top = 0
    for picture in pictures:
        sheet.paste(picture, (0, top))
        top += picture.height + 6
    return sheet


if __name__ == "__main__":
    main()
