"""
Opponent of direction "citelnost": one sheet for T3 put together from my own cuts of the scans (made by
op_t3_cuts.py and the two cuts of the tall signs): the three words of ring 3 of f57v above the three words of
line 1 of f66r, and the tall sign of the third word of each enlarged.

Run from anywhere: uv run --project <repository> python <this folder>/op_t3_picture.py <this folder>
"""

from __future__ import annotations

import sys
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

PAIRS = (("daiin", "pdaiin", "daiin", "p·daiin"), ("otey", "oteedy", "ot·e·y", "ot·ee·d·y"), ("ofchey", "opchedy", "o·f·ch·e·y", "o·p·ch·e·d·y"))
HEIGHT = 300
GAP = 16
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
WHEEL_INK = "#0a2f9c"
LEAF_INK = "#b00000"
INK = "#202020"


def main() -> None:
    folder = Path(sys.argv[1])
    text, bold = ImageFont.truetype(SANS, 22), ImageFont.truetype(BOLD, 24)
    columns = []
    for wheel_word, leaf_word, wheel_said, leaf_said in PAIRS:
        cut = Image.open(folder / f"t3_kolo_{wheel_word}.jpg")
        wheel = fitted(cut.crop((0, 190, cut.width, 640)))
        leaf = fitted(Image.open(folder / f"t3_list_{leaf_word}.jpg"))
        columns.append((wheel, leaf, wheel_said, leaf_said))

    tall_wheel = fitted(Image.open(folder / "t3_kolo_ofchey_vysoky_znak.jpg").crop((150, 380, 900, 1000)))
    tall_leaf = fitted(Image.open(folder / "t3_list_opchedy_vysoky_znak.jpg").crop((0, 80, 900, 700)))
    columns.append((tall_wheel, tall_leaf, "gallows: no loop on the left, f", "gallows: loop on the left, p"))

    width = sum(max(wheel.width, leaf.width) for wheel, leaf, _, _ in columns) + GAP * (len(columns) + 1)
    sheet = Image.new("RGB", (width, 44 + 2 * (HEIGHT + 36) + 80), "white")
    draw = ImageDraw.Draw(sheet)
    draw.text((GAP, 8), "Wheel f57v, start of the third ring (top) and folio f66r, first line (bottom); cuts straight from the scans", font=bold, fill=INK)
    left = GAP
    for wheel, leaf, wheel_said, leaf_said in columns:
        sheet.paste(wheel, (left, 44))
        draw.text((left, 44 + HEIGHT + 4), wheel_said, font=text, fill=WHEEL_INK)
        sheet.paste(leaf, (left, 44 + HEIGHT + 36))
        draw.text((left, 44 + 2 * HEIGHT + 40), leaf_said, font=text, fill=LEAF_INK)
        left += max(wheel.width, leaf.width) + GAP

    low = 44 + 2 * (HEIGHT + 36) + 8
    draw.text((GAP, low), "Extra on the folio: p before the first word, the second e in the second word, d before the final y in the second and third.", font=text, fill=INK)
    draw.text((GAP, low + 30), "The wheel never writes -edy (0 of 65 words, -ey has 5); the folio has -edy in 42 words of 294 and -ey in 21.", font=text, fill=INK)
    sheet.save(folder / "obr_t3_oponent.jpg", quality=92)
    print(f"wrote {folder / 'obr_t3_oponent.jpg'}, {sheet.size}")


def fitted(picture: Image.Image) -> Image.Image:
    return picture.resize((int(picture.width * HEIGHT / picture.height), HEIGHT), Image.LANCZOS)


if __name__ == "__main__":
    main()
