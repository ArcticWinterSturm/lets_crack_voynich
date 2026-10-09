"""
Procedure (a): are the words of a line of f66r the words of ITS quarter of the wheel of f57v?

For every line whose sign names a quarter (the hypothesis of trial 7) and every quarter: how many words of
the line have a counterpart among the words of the quarter on rings 1, 3 and 4 (items of three glyphs and
more). A counterpart is taken eight ways:

same      the same glyphs
merged    the same after merging k/t, p/f, ch/sh, runs of e and of i, edy as ey, a leading gallows of the
          text dropped (f66r_along_rings.likeness is 1)
close     likeness at least CLOSE
like      likeness at least LIKE (the measure of trial 10)
start     the first EDGE glyphs are the same
end       the last EDGE glyphs are the same
core      the same core (word_parts.split), cores of CORE glyphs and more
inside    one holds the other whole (the shorter of WORD glyphs and more), or they share INSIDE glyphs in a row

A line fits when its own quarter gives more than nothing and no other quarter gives more. Beside it the same
with the quarter one, two and three further round the wheel (a sign that named the quarter opposite would
show there), and all of it against the quarters dealt again among the lines (common.dealt_again).

Nothing is merged except where said. Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_a.py
"""

from __future__ import annotations

import common
import word_parts
import f66r_along_rings as along
from typing import Callable

CLOSE = 0.75
LIKE = 0.6
EDGE = 3
CORE = 2
INSIDE = 4
FURTHER = {0: "own quarter", 1: "the next quarter", 2: "the quarter opposite", 3: "the quarter before"}

Alike = Callable[[common.Glyphs, common.Glyphs], bool]


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    lines = common.determined(common.lines_of_leaf())
    words = {quarter: [item.glyphs for item in common.words_of_quarter(found, quarter)] for quarter in range(1, common.QUARTERS + 1)}
    for quarter, here in words.items():
        print(f"quarter {quarter}: {' '.join(''.join(word) for word in here)}")
    print()

    for said, alike in WAYS.items():
        table = {(line.number, quarter): sum(any(alike(word, item) for item in words[quarter]) for word in line.written) for line in lines for quarter in words}
        print(f"== {said} ==")
        for line in lines:
            own = line.quarters[0]
            counts = [table[line.number, quarter] for quarter in words]
            pairs = [f"{''.join(word)}~{''.join(item)}" for word in line.written for item in words[own] if alike(word, item)]
            mark = "fits" if common.best_of_four(table)(line, own) else ""
            print(f"  line {line.number:>2} {line.sign:<3} q{own}  " + " ".join(f"{count:>2}" for count in counts) + f"  {mark:<5} {' '.join(dict.fromkeys(pairs))}")
        for by, name in FURTHER.items():
            print(f"  {name}: {common.said(lines, further(common.best_of_four(table), by))}")
        print()


def further(fits: common.Fits, by: int) -> common.Fits:
    return lambda line, quarter: fits(line, (quarter - 1 + by) % common.QUARTERS + 1)


def same(word: common.Glyphs, item: common.Glyphs) -> bool:
    return word == item


def merged(word: common.Glyphs, item: common.Glyphs) -> bool:
    return along.likeness("".join(word), "".join(item)) == 1


def close(word: common.Glyphs, item: common.Glyphs) -> bool:
    return along.likeness("".join(word), "".join(item)) >= CLOSE


def like(word: common.Glyphs, item: common.Glyphs) -> bool:
    return along.likeness("".join(word), "".join(item)) >= LIKE


def start(word: common.Glyphs, item: common.Glyphs) -> bool:
    return len(word) >= EDGE and word[:EDGE] == item[:EDGE]


def end(word: common.Glyphs, item: common.Glyphs) -> bool:
    return len(word) >= EDGE and word[-EDGE:] == item[-EDGE:]


def core(word: common.Glyphs, item: common.Glyphs) -> bool:
    middle = word_parts.split(word)[1]
    return len(middle) >= CORE and middle == word_parts.split(item)[1]


def inside(word: common.Glyphs, item: common.Glyphs) -> bool:
    shorter, longer = sorted((word, item), key=len)
    if len(shorter) >= common.WORD and holds(longer, shorter):
        return True

    return any(holds(longer, shorter[at : at + INSIDE]) for at in range(len(shorter) - INSIDE + 1))


def holds(longer: common.Glyphs, piece: common.Glyphs) -> bool:
    return any(longer[at : at + len(piece)] == piece for at in range(len(longer) - len(piece) + 1))


WAYS: dict[str, Alike] = {"same": same, "merged": merged, "close": close, "like": like, "start": start, "end": end, "core": core, "inside": inside}


if __name__ == "__main__":
    main()
