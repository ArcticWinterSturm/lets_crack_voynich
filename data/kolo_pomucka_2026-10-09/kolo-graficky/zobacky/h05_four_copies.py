"""
Play 5: the four quarters as four copies of one annotated row. A table by place of the row (what ring 1
has over it and rings 3 and 4 under it in every quarter), and a picture: the four quarters cut from the
scan and stretched to one width, so that the same place of the row stands in one column; boxes on what
repeats over and under the signs the book does not write.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import zob
import f57v_virtual_wheel as virtual
from PIL import Image
from PIL import ImageDraw

WIDTH = 1800
EDGE = 3.0
BOXES = {
    (zob.OUTER, "vs"): "x", (zob.OUTER, "ar"): "x", (zob.OUTER, "sar"): "x", (zob.OUTER, "a"): "x", (zob.OUTER, "r#Q3a"): "x",
    (zob.OUTER, "okey"): "171", (zob.OUTER, "otey"): "171", (zob.OUTER, "okeey"): "171", (zob.OUTER, "o#Q4"): "171", (zob.OUTER, "k"): "171",
    (zob.THIRD, "lkeeol"): "c172", (zob.THIRD, "k"): "c172", (zob.THIRD, "eeety"): "c172", (zob.THIRD, "kedar"): "c172",
    (zob.THIRD, "o#Q1a"): "169", (zob.THIRD, "d"): "169", (zob.THIRD, "s"): "169", (zob.THIRD, "y"): "169", (zob.THIRD, "vo"): "169",
}
COLOURS = {"x": (0, 140, 0), "171": (220, 0, 0), "c172": (0, 90, 220), "169": (200, 120, 0)}


def cell(wheel: virtual.Wheel, name: str, sign: virtual.Standing) -> str:
    here = [item.shown for item in wheel.standing(name) if item.covers(sign.middle) or virtual.apart(item.middle, sign.middle) <= 2.7]
    return " ".join(here) or "·"


def table(wheel: virtual.Wheel) -> None:
    row = wheel.standing(zob.ROW)
    for name in (zob.OUTER, zob.THIRD, zob.INNER):
        print(f"== ring {name[-1]} by place of the row (columns: quarters 1 to 4)")
        for place in range(17):
            signs = [row[quarter * 17 + place] for quarter in range(4)]
            print(f"   {place + 1:>2} {signs[0].shown:<5} | " + " | ".join(f"{cell(wheel, name, sign):<16}" for sign in signs))
        print()


def chosen(name: str, item: virtual.Standing, quarter: int) -> str | None:
    if (name, item.text) in BOXES and item.text not in ("o", "r"):
        if name == zob.THIRD and item.text == "k" and quarter != 1:
            return None
        if name == zob.THIRD and item.text in ("d", "y", "s") and quarter not in (0, 1):
            return None
        if name == zob.OUTER and item.text == "ar" and quarter != 0:
            return None
        return BOXES[(name, item.text)]
    if name == zob.OUTER and item.text == "o" and quarter == 3 and 280 < item.middle < 284:
        return "171"
    if name == zob.OUTER and item.text == "r" and quarter == 2 and 161 < item.middle < 165:
        return "x"
    if name == zob.THIRD and item.text == "o" and quarter == 0 and 355 < item.middle < 358:
        return "169"
    return None


def picture(wheel: virtual.Wheel) -> None:
    row = wheel.standing(zob.ROW)
    strips = []
    for quarter in range(4):
        first, last = row[quarter * 17], row[quarter * 17 + 16]
        start = first.start - EDGE
        span = (last.end - first.start) % 360 + 2 * EDGE
        sheet = zob.Sheet(wheel, start, span, per_degree=18.0, zoom=1.0, rings=(zob.OUTER, zob.ROW, zob.THIRD, zob.INNER))
        for name in (zob.OUTER, zob.THIRD):
            for item in wheel.standing(name):
                if (item.middle - start) % 360 > span:
                    continue
                kind = chosen(name, item, quarter)
                if kind:
                    sheet.box(name, item.start, item.end, colour=COLOURS[kind], width=4)
        for sign in row[quarter * 17 : quarter * 17 + 17]:
            if sign.text in ("x", "171", "c", "172", "169v"):
                kind = {"x": "x", "171": "171", "c": "c172", "172": "c172", "169v": "169"}[sign.text]
                sheet.box(zob.ROW, sign.start, sign.end, colour=COLOURS[kind], width=4)
        image = sheet.image.resize((WIDTH, sheet.image.height), Image.LANCZOS)
        ImageDraw.Draw(image).text((8, sheet.image.height - 26), f"Q{quarter + 1}", fill="black", font=zob.font(22), stroke_width=3, stroke_fill="white")
        strips.append(image)
    head = Image.new("RGB", (WIDTH, 60), "white")
    draw = ImageDraw.Draw(head)
    draw.text((6, 4), "f57v: the four quarters stretched to one width (ring 1, row, ring 3, ring 4 in every strip); the same place of the row stands in one column.", fill="black", font=zob.font(17))
    draw.text((6, 30), "green: over x stands s ar / sar / a r   red: over 171 stands okey / otey / (r) okeey / o k   blue: under c 172 stands lkeeol / k eeety / kedar   orange: under 169 a pair of marks", fill="black", font=zob.font(15))
    zob.stacked([head] + strips, zob.HERE / "h05_four_copies.jpg", gap=6)


def main() -> None:
    wheel = zob.build()
    table(wheel)
    picture(wheel)


if __name__ == "__main__":
    main()
