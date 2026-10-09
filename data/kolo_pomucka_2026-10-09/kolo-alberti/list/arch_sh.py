"""
A sheet of cuts to compare by eye: the odd glyph in the text of line 13 of f66r (the transliteration's
{i'h}, between akar and y), the two signs read sh in the column of f66r (lines 4 and 13), the lone sh of
ring 1 and the lone sign of ring 3 that the transliteration has as {ch'}; and the pairs s y of rings 1 and
3 with the word after them, beside the end of line 13.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
from PIL import Image, ImageDraw

LEAF_CUTS = {"f66r line 13, text": (1385, 1105, 1450, 1170), "f66r column, line 4": (285, 585, 370, 650), "f66r column, line 13": (285, 1095, 375, 1170)}
WHEEL_CUTS = {"ring 1 sh (57)": (56.9, listlib.OUTER, 2.6), "ring 3 {ch'} (201)": (201.2, listlib.THIRD, 3.2)}
RUNS = {"ring 1: yty s y daiir": (100.5, listlib.OUTER, 13.0), "ring 3: aros s y chedaiin": (99.0, listlib.THIRD, 23.0)}
LINE_END = (1100, 1085, 1640, 1185)
SIDE = 260


def framed(picture: Image.Image, name: str, side: int = SIDE) -> Image.Image:
    picture = picture.convert("RGB")
    scale = side / max(picture.size)
    picture = picture.resize((int(picture.width * scale), int(picture.height * scale)), Image.LANCZOS)
    out = Image.new("RGB", (max(side, picture.width), picture.height + 22), (255, 255, 255))
    out.paste(picture, (0, 22))
    ImageDraw.Draw(out).text((4, 4), name, fill=(0, 0, 0))
    return out


def main() -> None:
    leaf = Image.open(listlib.LEAF_SCAN)
    pictures = [framed(leaf.crop(box), name) for name, box in LEAF_CUTS.items()]
    for name, (angle, ring, half) in WHEEL_CUTS.items():
        pictures.append(framed(listlib.wheel_cut(angle, ring, half=half, scale=2.0), name))
    listlib.strip(pictures).save(listlib.HERE / "arch_sh.jpg", quality=92)
    rows = [framed(leaf.crop(LINE_END), "f66r line 13, end: chky axor akar {i'h} y daiin", side=1500)]
    for name, (angle, ring, half) in RUNS.items():
        rows.append(framed(listlib.wheel_cut(angle, ring, half=half, scale=2.0), name, side=1500))
    out = Image.new("RGB", (max(row.width for row in rows), sum(row.height for row in rows)), (255, 255, 255))
    at = 0
    for row in rows:
        out.paste(row, (0, at))
        at += row.height
    out.save(listlib.HERE / "arch_s_y_daiin.jpg", quality=92)
    print("written arch_sh.jpg, arch_s_y_daiin.jpg")


if __name__ == "__main__":
    main()
