"""
Play 2, nothing measured: does the seam fall out of "a fixed piece further" on the wheel of f57v?

Three ways of taking Alberti's disc on this wheel, each with the piece K from 0 to 16 places of the row
(a quarter turn changes nothing, so every reading has up to four items, one a quarter):

  A2  Alberti's second method. The last glyph of the word is found on ring 4 and turned under the index;
      the next word starts with what then stands under its first letter on the row. On the wheel as drawn
      that is the item of ring 4 standing K places clockwise of the last glyph (K = place of the letter
      minus place of the index).
  A1  Alberti's first method. The last glyph is a sign of the row (a "capital"); the beak v of ring 4 is
      turned under it; the next word starts with what stands under its first letter. On the wheel as drawn
      that is the item of ring 4 in the column K minus the column of the last glyph.
  ST  No turning. The last glyph is found on the row; the next word starts with what stands on ring 4
      under the place K further (K = 0: straight under it).

For every K: after which end what stands there, and how the text takes the pair (hand 1 / language B).
Counted for every K: pairs the text likes (+ or ++ in either text) and pairs it avoids (- or --); the other
sixteen values of K are the measure of how cheap a fit is.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sevlib

ON_RING = {"y": ("y",), "n": ("aiin",), "l": ("l",), "r": ("r", "ar"), "s": ("s",), "o": ("o",), "d": ("d",), "m": ("m",)}
ON_ROW = {"o": 0, "l": 1, "d": 2, "r": 3, "m": 7, "y": 14}
BEAK = 0.8


def liked(tables, last: str, first: str) -> int:
    marks = [sevlib.mark(table, last, first) for table in tables]
    if any(mark.startswith("+") for mark in marks) and not any(mark.startswith("-") for mark in marks):
        return 1
    if any(mark.startswith("-") for mark in marks) and not any(mark.startswith("+") for mark in marks):
        return -1
    return 0


def read(inner, column: float) -> list[sevlib.Laid]:
    found = []
    for quarter in range(4):
        found += [item for item in sevlib.under(inner, quarter * 17 + column) if item not in found]
    return found


def line(tables, last: str, found: list[sevlib.Laid]) -> tuple[str, int, int]:
    cells, good, bad = [], 0, 0
    seen = set()
    for item in found:
        if not item.written:
            continue
        marks = "/".join(sevlib.mark(table, last, item.first) for table in tables)
        cells.append(f"{item.shown}({marks})")
        if item.first in seen:
            continue
        seen.add(item.first)
        good += liked(tables, last, item.first) > 0
        bad += liked(tables, last, item.first) < 0
    return " ".join(cells) or ".", good, bad


def main() -> None:
    made = sevlib.wheel()
    inner = sevlib.laid(made, sevlib.INNER)
    tables = (sevlib.seam("ruka 1"), sevlib.seam("podoba B"))
    summary = []

    for family in ("A2", "A1", "ST"):
        print(f"# {family}")
        for piece in range(17):
            good_all, bad_all, lines = 0, 0, []
            ends = ON_RING if family == "A2" else ON_ROW
            for last in ends:
                if family == "A2":
                    found = []
                    for item in inner:
                        if item.text in ON_RING[last]:
                            for one in sevlib.under(inner, item.middle + piece):
                                if one is not item and one not in found:
                                    found.append(one)
                            if piece == 0:
                                continue
                    if piece == 0:
                        found = []
                        for item in inner:
                            if item.text in ON_RING[last]:
                                for quarter in (1, 2, 3):
                                    found += [one for one in sevlib.under(inner, item.middle + 17 * quarter) if one not in found]
                elif family == "A1":
                    found = read(inner, (piece - ON_ROW[last]) % 17 + BEAK - 0.8)
                else:
                    found = read(inner, (ON_ROW[last] + piece) % 17)
                said, good, bad = line(tables, last, found)
                good_all += good
                bad_all += bad
                lines.append(f"    -{last}: {said}")
            summary.append((family, piece, good_all, bad_all))
            print(f"  K = {piece}: liked {good_all}, avoided {bad_all}")
            print("\n".join(lines))
        print()

    print("# summary: family, K, liked, avoided")
    for family in ("A2", "A1", "ST"):
        print(f"  {family}: " + "  ".join(f"{piece}:{good}/{bad}" for name, piece, good, bad in summary if name == family))


if __name__ == "__main__":
    main()
