"""
Play 2, nothing measured: where on the wheel of f57v do the words of each line of f66r lie, and is the sign
before the line the sign of the row over the place the line starts from?

A word of the leaf counts as an item of the wheel only strictly: both are merged (a q before o dropped,
k/t one sign, p/f one sign, ch/sh one sign, runs of e and of i one glyph, edy read as ey) and then must be
equal or one glyph apart (one glyph changed, added or left out); items of rings 1, 3 and 4 of three glyphs
and more. For the first word of a line a gallows or y, d, s in front may also be taken off (the sign added
at the start of a line).

Lines     Every line with its sign and, for every word that has an item, the item, its ring, its angle and
          the signs of the row over it (quarter and place).
Address   For every line the first word that has an item: is one of its items under the sign of the line
          (the place of the sign or the place next to it)? Beside it how many of the 17 signs of the row
          would do as well for that line: the price of the hit.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import listlib
import f57v_virtual_wheel as virtual

TEXT_RINGS = (listlib.OUTER, listlib.THIRD, listlib.INNER)
LONG = 3
EXTRA = ("p", "t", "k", "f", "y", "d", "s")
ROW_SIGN = {"169": "169v"}


def merged(word: str) -> tuple[str, ...]:
    word = word.replace(",", "")
    word = re.sub(r"^q(?=o)", "", word)
    word = re.sub(r"edy$", "ey", word)
    out = []
    for glyph in listlib.glyphs(word):
        glyph = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}.get(glyph, glyph)
        if glyph.startswith("i"):
            glyph = "i"
        if glyph == "e" and out and out[-1] == "e":
            continue
        out.append(glyph)
    return tuple(out)


def apart(one: tuple[str, ...], other: tuple[str, ...]) -> int:
    if one == other:
        return 0
    if abs(len(one) - len(other)) > 1:
        return 2
    if len(one) == len(other):
        return 1 if sum(a != b for a, b in zip(one, other)) == 1 else 2
    short, long = sorted((one, other), key=len)
    return 1 if any(long[:cut] + long[cut + 1:] == short for cut in range(len(long))) else 2


def over(wheel: virtual.Wheel, item) -> list[listlib.Cell]:
    row = listlib.cells(wheel)
    above = [cell for cell in row if item.covers(cell.middle)]
    if not above:
        near = min(row, key=lambda cell: virtual.apart(cell.middle, item.middle))
        above = [near]
    return above


def items_of(wheel: virtual.Wheel) -> list[tuple[str, object, tuple[str, ...]]]:
    out = []
    for ring in TEXT_RINGS:
        for item in wheel.standing(ring):
            shape = merged(item.text)
            if len(shape) >= LONG and not item.text.isdigit():
                out.append((ring[-1], item, shape))
    return out


def found(word: str, stock: list, first: bool) -> list[tuple[int, str, object]]:
    shapes = [merged(word)]
    if first and listlib.glyphs(word)[0] in EXTRA and len(listlib.glyphs(word)) > LONG:
        shapes.append(merged("".join(listlib.glyphs(word)[1:])))
    out = []
    for ring, item, shape in stock:
        gap = min(apart(mine, shape) for mine in shapes)
        if gap <= 1:
            out.append((gap, ring, item))
    return out


def near_places(sign: str) -> set[str]:
    return {ROW_SIGN.get(sign, sign)} | ({"f", "p"} if sign in "fp" else set()) | ({"r", "r?"} if sign == "r" else set())


def main() -> None:
    wheel = listlib.build()
    stock = items_of(wheel)
    row = listlib.cells(wheel)
    names = [cell.text for cell in row[:17]]
    hits, price, judged = 0, 0.0, 0
    told = []
    for line in listlib.leaf():
        print(f"\nline {line.number:>2}  sign {line.sign:<4} column {line.column:<7} {' '.join(line.words)}")
        first_found = None
        for place, word in enumerate(line.words):
            for piece in word.split(","):
                got = found(piece, stock, place == 0)
                if not got:
                    continue
                said = []
                for gap, ring, item in sorted(got, key=lambda one: one[0]):
                    above = over(wheel, item)
                    said.append(f"{'=' if gap == 0 else '~'}{item.text}({ring},{item.middle:.0f},Q{above[0].quarter}:{'+'.join(cell.text for cell in above)})")
                print(f"    {piece:<12} {'  '.join(said)}")
                if first_found is None:
                    first_found = (piece, got)
        if first_found is None:
            told.append(f"  line {line.number:>2} sign {line.sign:<4} no word with an item")
            continue
        piece, got = first_found
        covered = set()
        for gap, ring, item in got:
            cells = over(wheel, item)
            for cell in cells:
                index = row.index(cell)
                for step in (-1, 0, 1):
                    covered.add(row[(index + step) % len(row)].text)
        covered = {"f" if name == "p" else name for name in covered}
        wanted = {"f" if name == "p" else name for name in near_places(line.sign)}
        in_row = bool(wanted & {("f" if name == "p" else name) for name in names})
        if not in_row:
            told.append(f"  line {line.number:>2} sign {line.sign:<4} first {piece:<11} the sign is not in the row; items under {' '.join(sorted(covered))}")
            continue
        judged += 1
        hit = bool(wanted & covered)
        hits += hit
        price += len(covered) / 17
        told.append(f"  line {line.number:>2} sign {line.sign:<4} first {piece:<11} {'UNDER ITS SIGN' if hit else 'no':<15} signs that would do: {len(covered):>2} of 17 ({' '.join(sorted(covered))})")
    print("\n== is the first word with an item under the sign of its line (place of the sign or the next one)? ==")
    print("\n".join(told))
    print(f"\nlines judged {judged}; under their sign {hits}; if the sign did not matter about {price:.1f}")


if __name__ == "__main__":
    main()
