"""
Play, nothing measured: the gallows of a word read as a place of the row of f57v and the e after it as steps.

k is the seventh place of the row, t the eleventh, p or f the ninth (the axis of the quarter). Every e right
after the gallows is one step towards the axis (k forward, t back), so kee and tee are both the ninth place,
where p and f stand; p and f take no e. What follows the e (the tail of the word) is looked for under that
place in the four quarters on rings 1, 3 and 4: the tail has to begin with a whole item that stands there,
or with two or more single signs that stand there one after another. "strong" is two glyphs or more,
"weak" one glyph; the word itself standing there is not counted.

An item stands at a place when its ink and the ink of the sign of the row overlap, or their middles are
within 3 degrees.

The same is printed with t stepping forward instead of back, and, to see how cheap a fit is, with the place
moved by 1 to 8 places either way (the same count for a wrong rule, not a test).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import kolo
import f57v_virtual_wheel as virtual
from lines import GLYPHS

BASE = {"k": 7, "t": 11, "p": 9, "f": 9}
TOWARDS = {"k": 1, "t": -1, "p": 1, "f": 1}
RINGS = (kolo.OUTER, kolo.THIRD, kolo.INNER)
WHEEL_WORDS = {
    kolo.OUTER: "okees soefchees okey defo rkedam ofol yty otey dkals oty pchchy opaiin karody okeey qokar okal okal shkeal".split(),
    kolo.THIRD: "otey ofchey okeeod lkeeol dkedar eeety tchor kedar otal".split(),
    kolo.INNER: "teodar otodal sheky oteeody".split(),
}
LEAF_WORDS = "ykeol qotesy ykaly qokal".split()
LEAF_LINE = "pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals".split()


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def address(word: str, forward_t: bool = False) -> tuple[str, int, int, tuple[str, ...]] | None:
    """
    The gallows of the word, the number of e after it, the place of the row they name and the tail.
    """
    found = glyphs(word)
    for index, glyph in enumerate(found):
        if glyph not in BASE:
            continue

        steps = 0
        while index + 1 + steps < len(found) and found[index + 1 + steps] == "e":
            steps += 1
        way = 1 if forward_t and glyph == "t" else TOWARDS[glyph]
        return glyph, steps, BASE[glyph] + way * steps, found[index + 1 + steps :]
    return None


def touching(wheel, cell: kolo.Cell, ring: str) -> list:
    row = [item for item in wheel.standing(kolo.ROW) if abs(item.middle - cell.middle) < 0.01][0]
    out = []
    for item in wheel.standing(ring):
        overlap = (item.start - row.start) % 360 <= (row.end - row.start) % 360 or (row.start - item.start) % 360 <= (item.end - item.start) % 360
        if overlap or virtual.apart(item.middle, row.middle) <= kolo.REACH:
            out.append(item)
    return out


def fits(wheel, word: str, place: int, tail: tuple[str, ...]) -> list[tuple[int, str]]:
    """
    Every fit of the tail under a place: the number of glyphs matched and where (quarter, ring, items).
    """
    out = []
    for cell in kolo.cells(wheel):
        if cell.place != (place - 1) % kolo.PLACES + 1:
            continue

        for ring in RINGS:
            here = touching(wheel, cell, ring)
            for first, item in enumerate(here):
                if item.text == word:
                    continue

                read = glyphs(item.text.rstrip("?"))
                names = [item.shown]
                if tail[: len(read)] != read:
                    continue

                for later in here[first + 1 :]:
                    more = glyphs(later.text.rstrip("?"))
                    if len(read) == len(names) and len(more) == 1 and tail[len(read) : len(read) + 1] == more:
                        read, names = read + more, names + [later.shown]
                    else:
                        break
                out.append((len(read), f"Q{cell.quarter} ring {ring[-1]}: {' '.join(names)}"))
    return sorted(out, reverse=True)


def told(wheel, words: list[str], forward_t: bool, shift: int = 0, show: bool = True) -> tuple[int, int, int]:
    strong = weak = total = 0
    for word in words:
        found = address(word, forward_t)
        if not found:
            continue

        gallows, steps, place, tail = found
        total += 1
        got = fits(wheel, word, place + shift, tail) if tail else []
        best = got[0][0] if got else 0
        strong += best >= 2
        weak += best == 1
        if show:
            said = "; ".join(f"{size}: {where}" for size, where in got[:3]) or "nothing"
            mark = "STRONG" if best >= 2 else ("weak" if best == 1 else "-")
            print(f"  {word:<10} {gallows}{'e' * steps:<3} -> place {(place - 1) % 17 + 1:>2}  tail {''.join(tail) or '(none)':<7} {mark:<6} {said}")
    return strong, weak, total


def main() -> None:
    wheel = kolo.build()
    print("places 7 to 11 of the row, what stands there in each quarter (ink overlapping or middles within 3 degrees):")
    for cell in kolo.cells(wheel):
        if 7 <= cell.place <= 11:
            print(f"  Q{cell.quarter} place {cell.place:>2} {cell.text:<5}" + "".join(f" | {ring[-1]}: {' '.join(item.shown for item in touching(wheel, cell, ring)):<16}" for ring in RINGS))
    print()

    for said, forward in (("t steps back to the axis (tee = ninth place)", False), ("t steps forward (te = twelfth place)", True)):
        print(f"## words of the wheel with a gallows; {said}")
        counts = []
        for ring, words in WHEEL_WORDS.items():
            print(f" {ring}")
            counts.append(told(wheel, words, forward))
        strong, weak, total = (sum(column) for column in zip(*counts))
        print(f"  -> strong {strong} of {total}, weak {weak} of {total}, nothing {total - strong - weak} of {total}\n")

    print("## the same count with the place moved (t stepping back); the rule itself is shift 0")
    every = [word for words in WHEEL_WORDS.values() for word in words]
    for shift in range(-8, 9):
        strong, weak, total = told(wheel, every, False, shift, show=False)
        print(f"  shift {shift:+d}: strong {strong} of {total}, weak {weak} of {total}")
    print()

    print("## words of the column of f66r with a gallows (t stepping back, then forward)")
    told(wheel, LEAF_WORDS, False)
    told(wheel, LEAF_WORDS, True)
    print()
    print("## first line of f66r (t stepping back)")
    told(wheel, LEAF_LINE, False)


if __name__ == "__main__":
    main()
