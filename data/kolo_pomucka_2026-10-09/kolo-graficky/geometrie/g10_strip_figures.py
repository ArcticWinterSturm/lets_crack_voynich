"""
Pictures on straightened strips of the wheel of f57v, for three plays of the direction "geometry":
the three words at the start of ring 3 against the three words that stand across the centre in ring 1
(with the first line of f66r), the p of the row over the t of the words of ring 4 in both quarters that
have p, and the row of one quarter with the pairs of places mirrored over the ninth place.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import geo
import zob
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

LINE_ONE = geo.HERE.parent.parent / "f66r_radek1.jpg"
GREEN, RED, BLUE, GREY, VIOLET = (0, 150, 60), (210, 0, 0), (20, 90, 200), (120, 120, 120), (140, 0, 160)
STARTS = {"d", "y", "k", "t", "f", "p"}
NEVER = {"o", "l", "r", "m"}


def titled(image: Image.Image, lines: list[str], size: int = 22) -> Image.Image:
    head = Image.new("RGB", (image.width, (size + 8) * len(lines) + 10), "white")
    pen = ImageDraw.Draw(head)
    for number, line in enumerate(lines):
        pen.text((8, 6 + (size + 8) * number), line, fill="black", font=zob.font(size))
    whole = Image.new("RGB", (image.width, image.height + head.height), "white")
    whole.paste(head, (0, 0))
    whole.paste(image, (0, head.height))
    return whole


def stack(images: list[Image.Image], gap: int = 16) -> Image.Image:
    width = max(image.width for image in images)
    page = Image.new("RGB", (width, sum(image.height for image in images) + gap * (len(images) - 1)), "white")
    at = 0
    for image in images:
        page.paste(image, (0, at))
        at += image.height + gap
    return page


def across() -> None:
    made = geo.wheel()
    near = zob.Sheet(made, 300, 46, per_degree=34, zoom=1.0, rings=("prstenec2", "prstenec3"))
    for text in ("daiin", "otey", "ofchey"):
        item = next(item for item in made.standing("prstenec3") if item.text == text)
        near.box("prstenec3", item.start, item.end, GREEN, 4)
    far = zob.Sheet(made, 120, 46, per_degree=34, zoom=1.0, rings=("prstenec1", "prstenec2"))
    for text in ("dkals", "oty", "pchchy"):
        item = next(item for item in made.standing("prstenec1") if item.text == text)
        far.box("prstenec1", item.start, item.end, RED, 4)
    leaf = Image.open(LINE_ONE).convert("RGB")
    leaf = leaf.crop((0, 60, int(leaf.width * 0.46), leaf.height - 20))
    scale = near.image.width / leaf.width
    leaf = leaf.resize((near.image.width, int(leaf.height * scale)), Image.LANCZOS)
    parts = [
        titled(near.image, ["Start of the third ring (first quarter, the row has f on the axis): daiin otey ofchey"]),
        titled(far.image, ["Exactly half a wheel further, first ring (third quarter, the row has p on the axis): dkals oty pchchy"]),
        titled(leaf, ["First line of folio f66r: pdaiin oteedy opchedy …"]),
    ]
    path = geo.HERE / "obr_naproti_trojice.jpg"
    stack(parts).save(path, quality=88)
    print(path)


def axis() -> None:
    made = geo.wheel()
    parts = []
    for quarter, note in ((3, "Third quarter: the p of the row stands over the t of the word teodar"), (4, "Fourth quarter: the p of the row stands over the t of the word oteeody"), (1, "First quarter: under the f of the row there is a gap in the fourth ring"), (2, "Second quarter: under the f of the row 171 ends and ar begins")):
        middle = geo.cell(made, quarter, 9)
        sheet = zob.Sheet(made, middle.start - 17, 40, per_degree=36, zoom=1.0, rings=("prstenec2", "prstenec4"))
        sheet.box("prstenec2", middle.start, middle.end, RED if quarter > 2 else GREEN, 4)
        sheet.ray(middle.middle, RED if quarter > 2 else GREEN, 2)
        for name in ("k", "t"):
            place = geo.cell(made, quarter, 7 if name == "k" else 11)
            sheet.box("prstenec2", place.start, place.end, BLUE, 3)
        parts.append(titled(sheet.image, [note]))
    path = geo.HERE / "obr_osa_p_nad_t.jpg"
    stack(parts).save(path, quality=88)
    print(path)


def mirror() -> None:
    made = geo.wheel()
    first = geo.cell(made, 2, 1)
    last = geo.cell(made, 2, 17)
    sheet = zob.Sheet(made, first.start - 3, (last.end - first.start) % 360 + 6, per_degree=30, zoom=1.6, rings=("prstenec2",), top=150)
    pen = sheet.draw
    top, bottom = sheet.tops["prstenec2"]
    for place in range(1, 18):
        cell = geo.cell(made, 2, place)
        sign = cell.sign.replace("169v", "169").strip("?")
        ink = GREY if place == 12 else GREEN if sign in STARTS else RED if sign in NEVER else GREY
        sheet.box("prstenec2", cell.start, cell.end, ink, 4)
    for place, height in zip(range(1, 9), (16, 30, 44, 58, 72, 86, 100, 114)):
        one, other = geo.cell(made, 2, place), geo.cell(made, 2, 18 - place)
        both = {one.sign.strip("?"), other.sign.replace("169v", "169").strip("?")}
        ink = GREEN if both <= STARTS else GREY
        x1, x2 = sheet.x(one.middle), sheet.x(other.middle)
        pen.line([(x1, top + 20), (x1, height), (x2, height), (x2, top + 20)], fill=ink, width=4 if ink == GREEN else 2)
    nine = geo.cell(made, 2, 9)
    sheet.ray(nine.middle, VIOLET, 3)
    image = titled(sheet.image, [
        "Row of seventeen, second quarter. Violet: the axis (ninth place). Arcs join places equally far from the axis.",
        "Green: signs that the book writes extra before the first word of a line (d, y, k, t, f/p). Red: signs of the row that it does not write before a line (o, l, r, m).",
        "Grey: signs that the book does not write with, and the disputed twelfth place. Green arc: both ends are written signs (d and y, k and t).",
    ], 20)
    path = geo.HERE / "obr_zrcadlo_rada.jpg"
    image.save(path, quality=88)
    print(path)


def main() -> None:
    across()
    axis()
    mirror()


if __name__ == "__main__":
    main()
