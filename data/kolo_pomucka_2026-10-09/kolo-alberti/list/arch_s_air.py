"""
A sheet of cuts to compare by eye: the signs of the column of f66r that the row of f57v does not have
(s at lines 3 and 19, air at line 11, r at line 27 for comparison) beside the twelfth place of the row in
the four quarters (the "turned 2"), the fourth place (r), the lone s of rings 1, 3 and 4 and the pair a r
of ring 1.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
from PIL import Image, ImageDraw

LEAF_CUTS = {"column s, line 3": (285, 470, 375, 565), "column s, line 19": (270, 1640, 370, 1705), "column r, line 27": (285, 2195, 375, 2275),
             "column air, line 11": (270, 985, 400, 1050)}
WHEEL_CUTS = {"row 12, Q1": (10.2, listlib.ROW, 2.4), "row 12, Q2": (100.1, listlib.ROW, 2.4), "row 12, Q3": (190.7, listlib.ROW, 2.4), "row 12, Q4": (273.4, listlib.ROW, 2.4),
              "row 4, Q2": (61.1, listlib.ROW, 2.4), "ring 1 s (97)": (97.5, listlib.OUTER, 2.2), "ring 3 s (92)": (92.5, listlib.THIRD, 2.6),
              "ring 4 s (24)": (24.2, listlib.INNER, 3.4), "ring 4 s (137)": (137.4, listlib.INNER, 3.4), "ring 1 a r (161)": (161.4, listlib.OUTER, 4.0)}
SIDE = 190


def framed(picture: Image.Image, name: str) -> Image.Image:
    picture = picture.convert("RGB")
    scale = SIDE / max(picture.size)
    picture = picture.resize((int(picture.width * scale), int(picture.height * scale)), Image.LANCZOS)
    out = Image.new("RGB", (SIDE, SIDE + 22), (255, 255, 255))
    out.paste(picture, ((SIDE - picture.width) // 2, 22 + (SIDE - picture.height) // 2))
    ImageDraw.Draw(out).text((3, 4), name, fill=(0, 0, 0))
    return out


def main() -> None:
    leaf = Image.open(listlib.LEAF_SCAN)
    top = [framed(leaf.crop(box), name) for name, box in LEAF_CUTS.items()]
    low = [framed(listlib.wheel_cut(angle, ring, half=half, scale=2.0), name) for name, (angle, ring, half) in WHEEL_CUTS.items()]
    rows = [listlib.strip(top, gap=6), listlib.strip(low[:5], gap=6), listlib.strip(low[5:], gap=6)]
    out = Image.new("RGB", (max(row.width for row in rows), sum(row.height for row in rows)), (255, 255, 255))
    at = 0
    for row in rows:
        out.paste(row, (0, at))
        at += row.height
    out.save(listlib.HERE / "arch_s_air.jpg", quality=92)
    print("written arch_s_air.jpg")


if __name__ == "__main__":
    main()
