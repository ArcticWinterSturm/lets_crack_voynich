"""
A sheet of cuts to compare by eye: the lone mark above the note in plain script at the bottom left of f66r
beside the fork sign 172 of the column of f66r (lines 22 and 25, the second one is the transliteration's
195), of the row of f57v in its four quarters and of ring 3.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
from PIL import Image, ImageDraw

LEAF_CUTS = {"note mark": (120, 3225, 190, 3300), "column, line 22": (290, 1845, 370, 1920), "column, line 25": (300, 2105, 380, 2180)}
WHEEL_CUTS = {"row Q1": (41.7, listlib.ROW), "row Q2": (131.4, listlib.ROW), "row Q3": (216.8, listlib.ROW), "row Q4": (298.6, listlib.ROW), "ring 3": (235.2, listlib.THIRD)}
SIDE = 300


def framed(picture: Image.Image, name: str) -> Image.Image:
    picture = picture.convert("RGB")
    scale = SIDE / max(picture.size)
    picture = picture.resize((int(picture.width * scale), int(picture.height * scale)), Image.LANCZOS)
    out = Image.new("RGB", (SIDE, SIDE + 24), (255, 255, 255))
    out.paste(picture, ((SIDE - picture.width) // 2, 24 + (SIDE - picture.height) // 2))
    ImageDraw.Draw(out).text((4, 4), name, fill=(0, 0, 0))
    return out


def main() -> None:
    leaf = Image.open(listlib.LEAF_SCAN)
    pictures = [framed(leaf.crop(box), name) for name, box in LEAF_CUTS.items()]
    for name, (angle, ring) in WHEEL_CUTS.items():
        pictures.append(framed(listlib.wheel_cut(angle, ring, half=2.6, scale=2.0), name))
    out = listlib.HERE / "arch_vidlicka.jpg"
    listlib.strip(pictures).save(out, quality=92)
    print(out)


if __name__ == "__main__":
    main()
