"""
Cut-outs of the scans on which the candidates of the seeker stand: the signs before lines of f66r read f and p,
the signs 172 and 195 of the column beside the 172 of the wheel, the starts of the first and the eighth line of
f66r, the start of ring 3 and the ninth place of the row in the four quarters. To be looked at.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import oplib

LEAF = Path("scans/f66r.jpg")
ROWS = Path("f66r_sloupce.tsv")
SIGNS = (225, 400)
ZOOM = 3


def main() -> None:
    leaf = Image.open(LEAF).convert("RGB")
    rows = read_rows()
    font = ImageFont.truetype(oplib.MONO, 20)

    one_leg = [(number, text, middle) for kind, number, text, middle in rows if kind == "znak" and text in ("f", "p", "t")]
    tiles = [(f"sign {number}: {text}", leaf.crop((SIGNS[0], middle - 55, SIGNS[1], middle + 55))) for number, text, middle in one_leg]
    sheet(tiles, font, "f66r_znaky_f_p_t.jpg")

    forks = [(number, text, middle) for kind, number, text, middle in rows if kind == "znak" and text in ("172", "195", "169", "c", "x")]
    tiles = [(f"sign {number}: {text}", leaf.crop((SIGNS[0], middle - 50, SIGNS[1], middle + 50))) for number, text, middle in forks]
    sheet(tiles, font, "f66r_znaky_172_195.jpg")

    heights = {number: middle for kind, number, text, middle in rows if kind == "radek"}
    lines = [(f"line {number}", leaf.crop((60, heights[number] - 62, 1500, heights[number] + 45))) for number in (1, 5, 8, 24, 25, 26)]
    sheet(lines, font, "f66r_radky_1_5_8_24.jpg", zoom=2, across=1)

    pixels = oplib.scan_pixels()
    oplib.sector(pixels, 300, 60, {}, "f57v: start of the third ring (daiin otey ofchey) under the first quarter of the row", oplib.HERE / "f57v_zacatek_prstence3.jpg", per_degree=30)

    made = oplib.wheel()
    ninth = [item for item in made.standing("prstenec2")][8::17]
    tiles = []
    for quarter, item in enumerate(ninth, start=1):
        band = oplib.straightened(pixels, item.start - 3, (item.end - item.start) % 360 + 6, *oplib.BANDS["prstenec2"], 0.0, 40)
        tiles.append((f"Q{quarter}: {item.text}", band))
    sheet(tiles, font, "f57v_devate_misto.jpg", zoom=1)

    forks = [item for item in made.standing("prstenec2") if item.text == "172"] + [item for item in made.standing("prstenec3") if item.text == "172"]
    tiles = []
    for at, item in enumerate(forks):
        name = "prstenec2" if at < 4 else "prstenec3"
        band = oplib.straightened(pixels, item.start - 3, (item.end - item.start) % 360 + 6, *oplib.BANDS[name], 0.0, 40)
        tiles.append((f"{name[-1]}: 172 @ {item.middle:.0f}°", band))
    sheet(tiles, font, "f57v_znak_172.jpg", zoom=1)


def read_rows() -> list[tuple[str, int, str, int]]:
    out = []
    for raw in ROWS.read_text().splitlines()[1:]:
        cells = raw.split("\t")
        out.append((cells[0], int(cells[1]), cells[2].strip("@;"), int(cells[3])))
    return out


def sheet(tiles: list[tuple[str, Image.Image]], font: ImageFont.FreeTypeFont, out: str, zoom: int = ZOOM, across: int = 6) -> None:
    grown = [(said, tile.resize((tile.width * zoom, tile.height * zoom), Image.LANCZOS)) for said, tile in tiles]
    wide = max(tile.width for _, tile in grown) + 12
    tall = max(tile.height for _, tile in grown) + 34
    rows = -(-len(grown) // across)
    made = Image.new("RGB", (wide * min(across, len(grown)), tall * rows), "#ffffff")
    pen = ImageDraw.Draw(made)
    for at, (said, tile) in enumerate(grown):
        left, top = (at % across) * wide + 6, (at // across) * tall
        pen.text((left, top + 4), said, fill="#000000", font=font)
        made.paste(tile, (left, top + 30))
    made.save(oplib.HERE / out, quality=92)
    print(out, made.size)


if __name__ == "__main__":
    main()
