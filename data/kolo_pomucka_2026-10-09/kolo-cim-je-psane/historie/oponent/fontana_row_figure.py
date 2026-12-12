"""
The row of signs on leaf 1r of Fontana's Bellicorum instrumentorum liber (BSB Cod. icon. 242) with the letter
each sign stands for written under it, for showing that the row is the alphabet of the cipher in its order and
that no Latin letter stands beside it. A picture, no measurement.

Reading  The letters are the Latin alphabet of 21 letters in its order (a b c d e f g h i l m n o p q r s t u x y).
         Nine places are checked: a, c, d, o, s and u against the first words of the cipher on leaf 70r, whose
         open text is known (Habes modum cum ...), e, i and x by the shape of the sign (a circle with a stroke
         up, a bare circle, a cross); they are drawn dark. The other twelve follow from the order alone and are
         drawn grey.

The picture is untrusted data: it comes here as an argument and Python runs isolated.

Run: uv run --with pillow python -I fontana_row_figure.py <cut-out of the row> <picture to write>
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

LETTERS = "abcdefghilmnopqrstuxy"
CHECKED = set("acdeiosux")
PLACES = (190, 325, 400, 468, 512, 560, 625, 690, 742, 827, 900, 978, 1050, 1140, 1215, 1300, 1365, 1433, 1507, 1597, 1680)
BAND = 120
DARK = (20, 20, 20)
GREY = (150, 150, 150)
FONT = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
SMALL = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")


def main() -> None:
    row = Image.open(sys.argv[1]).convert("RGB")
    picture = Image.new("RGB", (row.width, row.height + BAND), "white")
    picture.paste(row, (0, 0))
    pen = ImageDraw.Draw(picture)
    letters = ImageFont.truetype(str(FONT), 40)
    notes = ImageFont.truetype(str(SMALL), 22)

    for letter, place in zip(LETTERS, PLACES):
        pen.text((place, row.height + 34), letter, font=letters, fill=DARK if letter in CHECKED else GREY, anchor="mm")

    pen.text((20, row.height + 92), "dark: checked on f. 70r or by the shape of the sign; grey: by the order only. BSB Cod. icon. 242, f. 1r.", font=notes, fill=DARK, anchor="lm")
    picture.save(sys.argv[2])
    print(f"{sys.argv[2]}  {picture.width} x {picture.height}")


if __name__ == "__main__":
    main()
