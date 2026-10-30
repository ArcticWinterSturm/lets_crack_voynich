"""
A picture of Alberti's cipher disk (the formula of De componendis cifris) at one setting, for the chapter
"Kolo je dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md (RemoteFox, 9. 10. 2026: "describe
there also how Alberti works and what he writes and what can be relevant").

Drawn     Two rings of 24 cells. The outer, fixed one holds the twenty capitals in their order and the
          numbers 1 to 4 (STABLE); the inner, movable one the small letters out of order (MOVABLE, as the
          example of en.wikipedia.org/wiki/Alberti_cipher has them; the manuscripts of the treatise each
          give another order). The inner ring is turned so that its index (INDEX) stands under the capital
          SET_UNDER. Capitals red, numbers and small letters black, as the treatise asks. Filled: the cell
          of the index with the capital over it, and the four cells of the numbers with the letters under
          them.
Printed   The two alphabets as they face each other at that setting, the four letters under the numbers,
          and the example of the page enciphered: the capital of the setting first, then for every sign of
          MESSAGE the small letter under it.

Nothing is measured.

Run from data/ (the picture is written to images/teorie/alberti_formula.png):
PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/alberti_formula_figure.py > alberti_formula_figure_run.txt
"""

from __future__ import annotations

import math
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont

PICTURE = Path("../images/teorie/alberti_formula.png")
STABLE = "ABCDEFGILMNOPQRSTVXZ1234"
MOVABLE = "gklnprtuz&xysomqihfdbace"
INDEX = "g"
SET_UNDER = "A"
MESSAGE = "LAGVER2RA"
SIDE = 1100
HEAD = 60
FOOT = 120
FINER = 2
RIM = 500
SEAM = 392
HOLE = 284
NEEDLE = 9
PAPER = "#fbf7ee"
LINE = "#5d5344"
RED = "#b71c1c"
BLACK = "#1a1a1a"
INDEX_FILL = "#ffd54f"
NUMBER_FILL = "#cfe0f5"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
OUTSIDE = ("stabilis", "pevný kotouč: velká písmena po pořádku a čísla 1 až 4")
INSIDE = ("mobilis", "pohyblivý kotouč:", "malá písmena přeházená")


def main() -> None:
    under = facing()
    numbers = [sign for sign in STABLE if sign.isdigit()]
    print(f"the setting: {INDEX} under {SET_UNDER}")
    print("  fixed    " + " ".join(STABLE))
    print("  movable  " + " ".join(under[sign] for sign in STABLE))
    print("under the numbers: " + ", ".join(f"{sign} {under[sign]}" for sign in numbers))
    print(f"{MESSAGE} enciphered: {SET_UNDER}{''.join(under[sign] for sign in MESSAGE)}")

    sheet = drawn(under, numbers)
    PICTURE.parent.mkdir(exist_ok=True)
    sheet.save(PICTURE)
    print(f"\n{PICTURE}: {sheet.width} x {sheet.height}")


def facing() -> dict[str, str]:
    """
    The small letter under every sign of the fixed ring when the index stands under SET_UNDER.
    """
    turn = MOVABLE.index(INDEX) - STABLE.index(SET_UNDER)
    return {sign: MOVABLE[(place + turn) % len(MOVABLE)] for place, sign in enumerate(STABLE)}


def drawn(under: dict[str, str], numbers: list[str]) -> Image.Image:
    sheet = Image.new("RGB", (SIDE * FINER, (HEAD + SIDE + FOOT) * FINER), PAPER)
    pen = ImageDraw.Draw(sheet)
    fills = {STABLE.index(sign): NUMBER_FILL for sign in numbers} | {STABLE.index(SET_UNDER): INDEX_FILL}
    ring(pen, RIM, fills)
    ring(pen, SEAM, fills)
    pen.ellipse(box(HOLE), fill=PAPER)

    cell = 360 / len(STABLE)
    for place in range(len(STABLE)):
        pen.line((point(HOLE, (place - 0.5) * cell), point(RIM, (place - 0.5) * cell)), fill=LINE, width=2 * FINER)
    for radius, width in ((RIM, 3), (SEAM, 5), (HOLE, 3)):
        pen.ellipse(box(radius), outline=LINE, width=width * FINER)
    pen.ellipse(box(NEEDLE), fill=BLACK)

    capital, number, small = lettering(BOLD, 58), lettering(BOLD, 36), lettering(BOLD, 52)
    for place, sign in enumerate(STABLE):
        above, ink = (number, BLACK) if sign.isdigit() else (capital, RED)
        pen.text(point((RIM + SEAM) / 2, place * cell), sign, font=above, fill=ink, anchor="mm")
        pen.text(point((SEAM + HOLE) / 2, place * cell), under[sign], font=small, fill=BLACK, anchor="mm")

    captions(pen, under, numbers)
    return sheet.resize((SIDE, HEAD + SIDE + FOOT), Image.LANCZOS)


def ring(pen: ImageDraw.ImageDraw, radius: float, fills: dict[int, str]) -> None:
    """
    The disc of that radius in the colour of the paper, with the cells of the given places filled.
    """
    cell = 360 / len(STABLE)
    pen.ellipse(box(radius), fill=PAPER)
    for place, colour in fills.items():
        start = (place - 0.5) * cell - 90
        pen.pieslice(box(radius), start, start + cell, fill=colour)


def captions(pen: ImageDraw.ImageDraw, under: dict[str, str], numbers: list[str]) -> None:
    name, said = lettering(BOLD, 34), lettering(REGULAR, 26)
    for line, text in enumerate(OUTSIDE):
        pen.text((26 * FINER, (14 + 40 * line) * FINER), text, font=said if line else name, fill=BLACK)
    for line, text in enumerate(INSIDE):
        pen.text((SIDE / 2 * FINER, (HEAD + SIDE / 2 - 150 + 40 * line) * FINER), text, font=said if line else name, fill=BLACK, anchor="mm")

    legend = (
        (INDEX_FILL, f"index {INDEX} pod {SET_UNDER}: napíše se {SET_UNDER}, pak za každé písmeno zprávy to malé pod ním"),
        (NUMBER_FILL, f"písmena pod čísly {' '.join(numbers)}: {' '.join(under[sign] for sign in numbers)}"),
    )
    for line, (colour, text) in enumerate(legend):
        down = (HEAD + SIDE + 18 + 46 * line) * FINER
        pen.rectangle((26 * FINER, down, 58 * FINER, down + 32 * FINER), fill=colour, outline=LINE, width=FINER)
        pen.text((72 * FINER, down + 16 * FINER), text, font=said, fill=BLACK, anchor="lm")


def lettering(face: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(face, size * FINER)


def box(radius: float) -> tuple[float, float, float, float]:
    across, down = centre()
    return (across - radius * FINER, down - radius * FINER, across + radius * FINER, down + radius * FINER)


def point(radius: float, angle: float) -> tuple[float, float]:
    """
    The point at that distance from the centre and that angle, 0 at the top, clockwise.
    """
    across, down = centre()
    return (across + radius * FINER * math.sin(math.radians(angle)), down - radius * FINER * math.cos(math.radians(angle)))


def centre() -> tuple[float, float]:
    return (SIDE / 2 * FINER, (HEAD + SIDE / 2) * FINER)


if __name__ == "__main__":
    main()
