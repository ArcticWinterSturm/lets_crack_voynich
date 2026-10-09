"""
Point 4 of the opponent: the signs of the column of f66r cut from the scan.

Margin    The left margin of the leaf (the column of words, the column of signs and the starts of the lines)
          in three pieces, enlarged, to see which sign stands at which word and line.
Signs     Every sign of the column as a tile, with its number, its reading and the word of its block.
Beside    The signs of the leaf that the rule of trial 7 uses (y, o, s, sh, l, and r for comparison) beside
          the signs of the wheel that stand under 171, at the same enlargement.

Run from data/ (written to the folder of the opponent):
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/leaf_cuts.py
"""

from __future__ import annotations

import cuts
import kolo
import f66r_figure as leaf_figure
import f57v_turntable as turntable
import f66r_wheel_match as match
from PIL import Image
from pathlib import Path

FOLDER = Path(__file__).parent / "vyrezy"
MARGIN_BOX = (40, 480)
PIECES = ((300, 1100), (1050, 1850), (1800, 2660))
MARGIN_ZOOM = 2
SIGN_BOX = (225, 400)
SIGN_PAD = 14
ZOOM = 5
COMPARED = ("y", "o", "s", "sh", "l", "r")
NUMBER = "171"


def main() -> None:
    FOLDER.mkdir(exist_ok=True)
    scan = Image.open(leaf_figure.SCAN).convert("RGB")
    rows = leaf_figure.read_rows()

    for number, (top, bottom) in enumerate(PIECES, 1):
        piece = scan.crop((MARGIN_BOX[0], top, MARGIN_BOX[1], bottom))
        piece.resize((piece.width * MARGIN_ZOOM, piece.height * MARGIN_ZOOM), Image.LANCZOS).save(FOLDER / f"list_okraj_{number}.png")
        print(f"list_okraj_{number}.png  heights {top} to {bottom}")

    word_of = words_of_signs(rows)
    tiles = []
    for place, row in enumerate(rows["znak"]):
        tiles.append((f"{place + 1} {match.shown(row.text)} ({word_of[place]})", sign_tile(scan, row)))
    cuts.sheet_of(tiles, across=7).save(FOLDER / "list_znaky.png")
    print(f"list_znaky.png  {len(tiles)} tiles")

    wheel_scan = Image.open(turntable.SCAN).convert("RGB")
    wheel = kolo.drawn_wheel()
    under = [(quarter, item) for quarter, window in kolo.places_of(wheel, NUMBER) for item in kolo.single_signs(wheel) if kolo.either_middle(item, window)]
    for text in COMPARED:
        tiles = [(f"list {place + 1} {text} ({word_of[place]})", sign_tile(scan, row)) for place, row in enumerate(rows["znak"]) if match.shown(row.text) == text]
        tiles += [(f"kolo {item.ring[-1]}:{text} q{quarter}", cuts.upright(wheel_scan, item)) for quarter, item in under if item.text == text]
        cuts.sheet_of(tiles, across=7).save(FOLDER / f"list_a_kolo_{text}.png")
        print(f"list_a_kolo_{text}.png  {'  '.join(said for said, _ in tiles)}")


def words_of_signs(rows: dict[str, list[leaf_figure.Row]]) -> list[str]:
    words = []
    for word, group in zip(rows["slovo"], match.groups_of_signs(rows)):
        words += [word.text] * len(group)

    return words


def sign_tile(scan: Image.Image, row: leaf_figure.Row) -> Image.Image:
    cut = scan.crop((SIGN_BOX[0], row.top - SIGN_PAD, SIGN_BOX[1], row.bottom + SIGN_PAD))
    return cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS)


if __name__ == "__main__":
    main()
