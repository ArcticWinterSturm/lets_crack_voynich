"""
The sign beside dary on f66r (the transliteration has 169) once more, with the place it stands in: the left
margin of the leaf round dary (the word, the f beside it, the sign under the f, the x under that), and the
sign enlarged next to the four 169 and the four 170 of the row of f57v and the 170 of ring 4, all at one
height.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import o6_crops as crops
from PIL import Image
from PIL import ImageDraw
from pathlib import Path

HERE = Path(__file__).parent
MARGIN = (40, 700, 760, 960)
SIGN = (262, 838, 352, 892)
HIGH = 300


def main() -> None:
    leaf = Image.open(crops.LEAF).convert("RGB")
    wheel = Image.open(crops.WHEEL).convert("RGB")

    margin = leaf.crop(MARGIN)
    margin = margin.resize((margin.width * 2, margin.height * 2), Image.LANCZOS)
    ImageDraw.Draw(margin).rectangle([(SIGN[0] - MARGIN[0]) * 2, (SIGN[1] - MARGIN[1]) * 2, (SIGN[2] - MARGIN[0]) * 2, (SIGN[3] - MARGIN[1]) * 2], outline=(200, 0, 0), width=2)
    margin.save(HERE / "dary_margin.png")

    cuts = [("f66r, beside dary", leaf.crop(SIGN))]
    cuts += [(f"row 169 Q{quarter + 1}", crops.wheel_cut(wheel, "2", *span, pad=0.6)) for quarter, span in enumerate(crops.ROW_169)]
    cuts += [(f"row 170 Q{quarter + 1}", crops.wheel_cut(wheel, "2", *span, pad=1.6)) for quarter, span in enumerate(crops.ROW_170)]
    cuts += [("ring 4, 170 (Q1)", crops.wheel_cut(wheel, "4", 359.6, 4.4, pad=1.0))]
    tiles = [(name, cut.resize((int(cut.width * HIGH / cut.height), HIGH), Image.LANCZOS)) for name, cut in cuts]
    page = Image.new("RGB", (sum(tile.width + 10 for _, tile in tiles), HIGH + 30), "white")
    draw = ImageDraw.Draw(page)
    left = 0
    for name, tile in tiles:
        draw.text((left + 4, 6), name, fill=(0, 0, 0))
        page.paste(tile, (left, 28))
        left += tile.width + 10
    page.save(HERE / "dary_sign_row.png")
    print("written: dary_margin.png", margin.size, "dary_sign_row.png", page.size)


if __name__ == "__main__":
    main()
