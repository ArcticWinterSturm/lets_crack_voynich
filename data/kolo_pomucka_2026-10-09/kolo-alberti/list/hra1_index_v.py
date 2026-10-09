"""
Play 1, nothing measured: Alberti's first method taken word for word on the leaf f66r.

The index is the mark v at the start of ring 4 (the book does not write it; as drawn it stands under o, the
first sign of the row). The sign before a line is the sign of the row the index is turned under. The row
repeats four times, so the index can go under four places; all four are tried and the turn is said.

For every line: the turn, then the row unrolled once with what ring 4 now carries under each of its 17
places in the four quarters, then where the first glyph of the line, the glyphs of the word of the left
column and the first glyphs of the words of the line stand (the sign of the row above them).

Second half: Alberti's second method, the index is o of the row (place 1) and the sign of the line, found
on ring 4, is turned under it.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
import f57v_virtual_wheel as virtual

ROW, INNER = listlib.ROW, listlib.INNER
ROW_NAME = {"169": "169v", "p": "p", "f": "f"}


def row_places(wheel: virtual.Wheel, sign: str) -> list[listlib.Cell]:
    wanted = {ROW_NAME.get(sign, sign)}
    if sign in "fp":
        wanted = {"f", "p"}
    if sign == "r":
        wanted = {"r", "r?"}
    return [cell for cell in listlib.cells(wheel) if cell.text in wanted]


def table(wheel: virtual.Wheel) -> dict[int, list[str]]:
    out = {}
    for cell in listlib.cells(wheel):
        below = [item.shown for item in listlib.under(wheel, cell.middle, INNER)]
        out.setdefault(cell.place, []).append("+".join(below) or ".")
    return out


def above(wheel: virtual.Wheel, glyph: str) -> list[str]:
    row = listlib.cells(wheel)
    out = []
    for item in wheel.standing(INNER):
        if item.text != glyph:
            continue
        near = min(row, key=lambda cell: virtual.apart(cell.middle, item.middle))
        out.append(f"{near.text}/Q{near.quarter}" if virtual.apart(near.middle, item.middle) <= listlib.REACH else "_")
    return out


def said(wheel: virtual.Wheel, line: listlib.LeafLine) -> list[str]:
    out = []
    first = listlib.glyphs(line.words[0])[0]
    out.append(f"      first glyph of the line {first}: under {' '.join(above(wheel, first)) or 'not on ring 4'}")
    if line.column:
        parts = [f"{glyph}:{','.join(above(wheel, glyph)) or '-'}" for glyph in listlib.glyphs(line.column)]
        out.append(f"      column word {line.column}: {'  '.join(parts)}")
    starts = [listlib.glyphs(word)[0] for word in line.words]
    ends = [listlib.glyphs(word)[-1] for word in line.words]
    out.append("      starts of words: " + " ".join(f"{glyph}>{'|'.join(above(wheel, glyph)) or '-'}" for glyph in starts))
    out.append("      ends of words:   " + " ".join(f"{glyph}>{'|'.join(above(wheel, glyph)) or '-'}" for glyph in ends))
    return out


def main() -> None:
    home = listlib.build()
    names = [cell.text for cell in listlib.cells(home)[:17]]
    print("row places:", " ".join(f"{place}:{name}" for place, name in enumerate(names, 1)))
    print("\nring 4 under the row as drawn (four quarters):")
    for place, below in table(home).items():
        print(f"  {place:>2} {names[place - 1]:<5} {' | '.join(f'{text:<10}' for text in below)}")

    print("\n==== FIRST METHOD: index v of ring 4 under the sign of the line ====")
    for line in listlib.leaf():
        print(f"\nline {line.number:>2}  sign {line.sign:<4} column {line.column:<7} {' '.join(line.words)}")
        places = row_places(home, line.sign)
        if not places:
            print("    the sign is not in the row")
            continue
        for cell in places[:1]:
            wheel = listlib.build()
            index = next(item for item in wheel.standing(INNER) if item.text == "v")
            turn = (cell.middle - index.middle + 180) % 360 - 180
            wheel.turn(INNER, turn)
            print(f"    v under {cell.text} of Q{cell.quarter}: ring 4 turned {turn:+.1f}")
            below = table(wheel)
            print("      " + " ".join(f"{names[place - 1]}=[{'/'.join(texts)}]" for place, texts in below.items()))
            print("\n".join(said(wheel, line)))

    print("\n==== SECOND METHOD: index o of the row, the sign of the line on ring 4 turned under it ====")
    for line in listlib.leaf():
        print(f"\nline {line.number:>2}  sign {line.sign:<4} column {line.column:<7} {' '.join(line.words)}")
        signs = [item for item in home.standing(INNER) if item.text == line.sign or (line.sign == "r" and item.text == "r")]
        if not signs:
            print("    the sign is not on ring 4")
            continue
        for number, sign in enumerate(signs, 1):
            wheel = listlib.build()
            target = min((cell for cell in listlib.cells(wheel) if cell.text == "o"), key=lambda cell: abs((cell.middle - sign.middle + 180) % 360 - 180))
            turn = (target.middle - sign.middle + 180) % 360 - 180
            wheel.turn(INNER, turn)
            print(f"    {line.sign}#{number} (at {sign.middle:.0f}) under o of Q{target.quarter}: ring 4 turned {turn:+.1f}")
            print("\n".join(said(wheel, line)))


if __name__ == "__main__":
    main()
