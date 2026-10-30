"""
The words in Latin letters by the drawing in the lower left corner of f66r, cut from the scan. (RemoteFox,
12 Oct 2026: a line in Voynich signs, an arrow down from it, and under the arrow words in Latin letters that are
hard to read, beside the drawing of the two parts of the wheel.)

Picture   Above, the corner of the leaf: the line of Voynich signs, the arrow, the three words, the two circles,
          the vessel and the lying figure, enlarged CORNER_SCALE times. Below, the three words one by one,
          enlarged WORD_SCALE times with the contrast raised, each under its number.
Cut       From the scan of the leaf; the boxes were set by eye. A letter is about twenty points high on the
          scan, so the enlarged words show shapes, not strokes.

Nothing is measured and nothing is read by the script.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_corner_words_figure.py > f66r_corner_words_figure_run.txt
"""

from __future__ import annotations

from PIL import Image
from PIL import ImageOps
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from PIL import ImageEnhance
from figures import f66r_figure as leaf

PICTURE = Path("../images/teorie/f66r_roh_napis.jpg")
CORNER = (20, 3130, 820, 3480)
CORNER_SCALE = 2
WORDS = ((55, 3285, 150, 3350), (120, 3320, 270, 3365), (95, 3360, 200, 3435))
WORD_SCALE = 6
CONTRAST = 1.4
GAP = 24
LABEL = 40
PAPER = (250, 247, 240)
INK = (30, 30, 30)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def main() -> None:
    scan = Image.open(leaf.SCAN).convert("RGB")
    corner = enlarged(scan.crop(CORNER), CORNER_SCALE)
    words = [raised(enlarged(scan.crop(box), WORD_SCALE)) for box in WORDS]
    below = max(word.height for word in words) + LABEL
    width = max(corner.width, sum(word.width for word in words) + GAP * (len(words) - 1)) + 2 * GAP
    sheet = Image.new("RGB", (width, corner.height + below + 3 * GAP), PAPER)
    sheet.paste(corner, (GAP, GAP))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(FONT, 26)
    left = GAP
    for place, word in enumerate(words):
        top = corner.height + 2 * GAP
        draw.text((left, top), f"{place + 1}. slovo", fill=INK, font=font)
        sheet.paste(word, (left, top + LABEL))
        print(f"word {place + 1}: cut {WORDS[place]}, {word.width} x {word.height}")
        left += word.width + GAP
    PICTURE.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(PICTURE, quality=90)
    print(f"corner: cut {CORNER}\n{PICTURE.name}: {sheet.width} x {sheet.height}")


def enlarged(tile: Image.Image, scale: int) -> Image.Image:
    return tile.resize((tile.width * scale, tile.height * scale), Image.LANCZOS)


def raised(tile: Image.Image) -> Image.Image:
    return ImageEnhance.Contrast(ImageOps.autocontrast(tile, cutoff=1)).enhance(CONTRAST)


if __name__ == "__main__":
    main()
