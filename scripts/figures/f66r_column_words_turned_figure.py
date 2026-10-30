"""
The fifteen words of the left column of f66r, each cut from the scan and shown four ways. (RemoteFox, 12 Oct 2026:
the words as a row from the top down, then mirrored, then turned upside down, then that mirrored too.)

Picture   One row for a word, in the order of the leaf. Four columns: the word as it stands, mirrored left to
          right, flipped top to bottom, and both (the word turned by half a turn). Every word is turned by
          itself and stays in its row, so the four shapes of one word stand side by side.
Cut       From the scan of the leaf, between the shadow of the fold and the column of signs (LEFT to RIGHT,
          one width for all the words; the pale ones cannot be found by their ink); the heights are those
          of data/f66r_sloupce.tsv. Scaled up SCALE times.
Reading   Under the first tile the word as the project reads it (f66r_figure.read_rows).

Nothing is measured.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f66r_column_words_turned_figure.py > f66r_column_words_turned_figure_run.txt
"""

from __future__ import annotations

from PIL import Image
from PIL import ImageOps
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from figures import f66r_figure as leaf

PICTURE = Path("../images/teorie/f66r_slova_otocena.jpg")
LEFT = 92
RIGHT = 296
ABOVE = 26
BELOW = 26
SCALE = 2
GAP = 26
LABEL = 34
HEAD = 70
PAPER = (250, 247, 240)
INK = (30, 30, 30)
WORD_INK = (20, 60, 160)
HEADS = ("jak stojí", "zrcadlově", "vzhůru nohama", "vzhůru nohama zrcadlově")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def main() -> None:
    scan = Image.open(leaf.SCAN).convert("RGB")
    words = leaf.read_rows()["slovo"]
    tiles = [cut(scan, row) for row in words]
    width = max(tile.width for tile in tiles)
    height = max(tile.height for tile in tiles)
    sheet = Image.new("RGB", (GAP + len(HEADS) * (width + GAP), HEAD + len(tiles) * (height + LABEL + GAP)), PAPER)
    draw = ImageDraw.Draw(sheet)
    head = ImageFont.truetype(FONT, 22)
    small = ImageFont.truetype(FONT, 22)
    for column, said in enumerate(HEADS):
        draw.text((GAP + column * (width + GAP), 22), said, fill=INK, font=head)
    for place, (row, tile) in enumerate(zip(words, tiles)):
        top = HEAD + place * (height + LABEL + GAP)
        for column, turned in enumerate(four_ways(tile)):
            sheet.paste(turned, (GAP + column * (width + GAP), top))
        draw.text((GAP, top + height + 4), f"{place + 1}  {row.text}", fill=WORD_INK, font=small)
        print(f"{place + 1:>2} {row.text:<8} cut {LEFT}..{RIGHT} x {row.top - ABOVE}..{row.bottom + BELOW}")
    PICTURE.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(PICTURE, quality=90)
    print(f"\n{PICTURE.name}: {sheet.width} x {sheet.height}")


def cut(scan: Image.Image, row: leaf.Row) -> Image.Image:
    tile = scan.crop((LEFT, row.top - ABOVE, RIGHT, row.bottom + BELOW))
    return tile.resize((tile.width * SCALE, tile.height * SCALE), Image.LANCZOS)


def four_ways(tile: Image.Image) -> tuple[Image.Image, ...]:
    return tile, ImageOps.mirror(tile), ImageOps.flip(tile), ImageOps.mirror(ImageOps.flip(tile))


if __name__ == "__main__":
    main()
