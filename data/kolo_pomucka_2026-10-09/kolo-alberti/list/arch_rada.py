"""
Sheets of cuts to compare by eye: the row of f57v unrolled quarter by quarter (each of the 17 places cut
out and set upright, with the item of ring 4 under it), and the column of f49v sign by sign.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import listlib
from PIL import Image, ImageDraw

F49V = "scans/f49v.jpg"
# pixels of scans/f49v.jpg: the left edge of the column and the top of every line, read off the cuts
F49V_SIGNS = [("f", 430, 215), ("o", 430, 318), ("r", 430, 355), ("y", 430, 400), ("e", 430, 445), ("ɔ", 430, 485), ("k", 430, 525),
              ("s", 430, 568), ("p", 430, 605), ("o", 425, 668), ("2", 425, 710), ("y", 425, 760), ("e", 420, 808),
              ("ɔ", 415, 868), ("164", 415, 910), ("p", 395, 962), ("o", 405, 1010), ("2", 400, 1056), ("y", 395, 1100),
              ("e", 400, 1138), ("ɔ", 400, 1170), ("d", 390, 1212), ("y", 385, 1262), ("e", 385, 1300), ("k", 385, 1340), ("y", 380, 1385)]
BOX = 46


def named(picture: Image.Image, name: str, side: int = 150) -> Image.Image:
    picture = picture.convert("RGB")
    scale = side / max(picture.size)
    picture = picture.resize((max(1, int(picture.width * scale)), max(1, int(picture.height * scale))), Image.LANCZOS)
    out = Image.new("RGB", (side, side + 18), (255, 255, 255))
    out.paste(picture, ((side - picture.width) // 2, 18 + (side - picture.height) // 2))
    ImageDraw.Draw(out).text((3, 3), name, fill=(0, 0, 0))
    return out


def row_sheet() -> Image.Image:
    wheel = listlib.build()
    rows = []
    for quarter in range(1, 5):
        cells = [cell for cell in listlib.cells(wheel) if cell.quarter == quarter]
        top = [named(listlib.wheel_cut(cell.middle, listlib.ROW, half=2.4, scale=1.5), f"Q{quarter} {cell.place} {cell.text}") for cell in cells]
        low = [named(listlib.wheel_cut(cell.middle, listlib.INNER, half=3.6, scale=1.5), "+".join(item.shown for item in listlib.under(wheel, cell.middle, listlib.INNER)) or ".") for cell in cells]
        rows.append(listlib.strip(top, gap=4))
        rows.append(listlib.strip(low, gap=4))
    width = max(row.width for row in rows)
    out = Image.new("RGB", (width, sum(row.height for row in rows)), (255, 255, 255))
    at = 0
    for row in rows:
        out.paste(row, (0, at))
        at += row.height
    return out


def column_sheet() -> Image.Image:
    scan = Image.open(F49V)
    pictures = [named(scan.crop((left - 8, top - 8, left + BOX, top + BOX)), f"{number} {name}", side=170) for number, (name, left, top) in enumerate(F49V_SIGNS, 1)]
    half = math.ceil(len(pictures) / 2)
    rows = [listlib.strip(pictures[:half], gap=4), listlib.strip(pictures[half:], gap=4)]
    out = Image.new("RGB", (max(row.width for row in rows), sum(row.height for row in rows)), (255, 255, 255))
    out.paste(rows[0], (0, 0))
    out.paste(rows[1], (0, rows[0].height))
    return out


def main() -> None:
    row_sheet().save(listlib.HERE / "arch_rada.jpg", quality=90)
    column_sheet().save(listlib.HERE / "arch_f49v_sloupec.jpg", quality=90)
    print("written arch_rada.jpg, arch_f49v_sloupec.jpg")


if __name__ == "__main__":
    main()
