"""
The other way round: could the real material of the sample set be an output of variants 1 to 4 at all?

For every word of the 32 lines of f66r, of its column of fifteen words (T1), of the words after marks on rings 1
and 3 (T2) and of the first three words of the first line (T3) it is asked whether the language of a variant
can write it:
  1  the word is an item of ring 1, 3 or 4
  2  the word can be spelled from the items of ring 4 the book writes
  3  the word is a frame: a sign of ring 4, a fill (one: kee, keee, ke or nothing; both: nothing, k, t or p and
     up to three e), and o with a sign of ring 4 (or an ending y, o, aiin, ar, dar without the o)
  4  the word is the body of a word of ring 1 or 3 with an end of ring 4 (a single sign, or the ending of one of
     its words), or with the ending the word has on the wheel
A sign added before the first word of a line (p t k f y d s) is taken off when that helps.

Then two things seen on the way: the three words sal- of the column against the neighbours f s y of ring 4, and
which of a, e, o the words of rings 1 and 3 carry in each quarter.

Nothing is measured against chance.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import re
import latlib
import v4_telo_konec as fourth
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

COLUMN = ["rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral"]
AFTER_MARKS = ["okeeod", "lkeeol", "aros", "chedaiin", "eeety", "deeodal", "tchor", "kedar", "daiin", "saly", "okees", "soefchees", "sos", "rkedam", "ofol", "daiir", "opaiin", "okeey", "shkeal", "sher"]
FIRST_LINE = ["pdaiin", "oteedy", "opchedy"]
EXTRA = ("p", "t", "k", "f", "y", "d", "s")
WHOLE = ("y", "o", "aiin", "ar", "dar")


def main() -> None:
    wheel = latlib.new_wheel()
    items = {name: [item.text for item in wheel.standing(name)] for name in (latlib.OUTER, latlib.THIRD, latlib.INNER)}
    everything = set(items[latlib.OUTER]) | set(items[latlib.THIRD]) | set(items[latlib.INNER])
    stock = sorted({text for text in items[latlib.INNER] if latlib.writable(text)}, key=len, reverse=True)
    bodies = {fourth.cut(text)[0]: text for name in (latlib.THIRD, latlib.OUTER) for text in items[name] if fourth.is_word(text)}
    own = {}
    for name in (latlib.THIRD, latlib.OUTER):
        for text in items[name]:
            if fourth.is_word(text):
                own.setdefault(fourth.cut(text)[0], set()).add(fourth.cut(text)[1])
    ends = {fourth.end_of(text) for text in stock if fourth.end_of(text)}
    signs = "|".join(re.escape(text) for text in stock)
    last = "|".join(re.escape(text) for text in WHOLE) + "|o(?:" + signs + ")"
    frame_one = re.compile(rf"(?:{signs})(?:keee|kee|ke|)(?:{last})?")
    frame_both = re.compile(rf"(?:{signs})[ktp]?e{{0,3}}(?:{last})?")

    print("## what each variant can write")
    print(f"  1: {len(everything)} items of rings 1, 3 and 4")
    print(f"  2: the items of ring 4 the book writes: {' '.join(stock)}")
    print(f"  4: {len(bodies)} bodies: {' '.join(sorted(body or '-' for body in bodies))}")
    print(f"     ends from ring 4: {' '.join(sorted(ends))}")
    print()

    def can(word: str) -> list[bool]:
        return [
            word in everything,
            spelled(word, stock),
            bool(frame_one.fullmatch(word)),
            bool(frame_both.fullmatch(word)),
            any(word.startswith(body) and (word[len(body) :] in ends or word[len(body) :] in own[body]) for body in bodies),
        ]

    def told(title: str, words: list[str], first: set[int] = frozenset()) -> None:
        counts = [0] * 5
        named = [[] for _ in range(5)]
        for place, word in enumerate(words):
            found = can(word)
            if place in first and word[:1] in EXTRA and len(word) > 2:
                found = [one or other for one, other in zip(found, can(word[1:]))]
            for index, fits in enumerate(found):
                counts[index] += fits
                if fits:
                    named[index].append(word)
        print(f"## {title}: {len(words)} words")
        for index, name in enumerate(("1 item of the wheel", "2 spelled from ring 4", "3 frame, fill one", "3 frame, fill both", "4 body and end")):
            shown = " ".join(dict.fromkeys(named[index]))
            print(f"  {name:<22} {counts[index]:>3} of {len(words)}   {shown[:150]}")
        print()

    told("T1, the column of fifteen words of f66r", COLUMN)
    told("T2, the twenty words after marks on rings 3 and 1", AFTER_MARKS)
    told("T3, the first three words of the first line of f66r", FIRST_LINE, {0})

    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    words, first = [], set()
    for line in lines:
        first.add(len(words))
        words += [word.replace(",", "") for word in line.words if "?" not in word]
    told(f"the {len(lines)} lines of f66r", words, first)

    print("## seen on the way 1: sals, saly, salf")
    inner = wheel.standing(latlib.INNER)
    row = wheel.standing(latlib.ROW)
    for place, item in enumerate(inner):
        if item.text == "f":
            run = inner[place : place + 3]
            above = [min(row, key=lambda sign: latlib.virtual.apart(sign.middle, one.middle)).shown for one in run]
            print(f"  ring 4 from its f: {' '.join(one.text for one in run)} ({', '.join(f'{one.start:.0f} to {one.end:.0f}' for one in run)} degrees), under the signs {' '.join(above)} of the row")
    print(f"  the first word of ring 1 is {items[latlib.OUTER][1]}: body {fourth.cut(items[latlib.OUTER][1])[0]}, ending {fourth.cut(items[latlib.OUTER][1])[1]}")
    print("  the column has sals (signs s, sh), saly (signs sh, then y) and salf (signs f, f): the body of the first word of ring 1 with s, y and f")
    print()

    print("## seen on the way 2: which of a, e, o the words of rings 1 and 3 carry, by quarter")
    bounds = [row[index * 17].start - 2.0 for index in range(4)]
    for name in (latlib.OUTER, latlib.THIRD):
        for quarter in range(4):
            low, high = bounds[quarter], bounds[(quarter + 1) % 4]
            here = [item.text for item in wheel.standing(name) if fourth.is_word(item.text) and (item.middle - low) % 360 < (high - low) % 360]
            print(f"  {name} quarter {quarter + 1}: {len(here)} words; with a {sum('a' in word for word in here)}, with e {sum('e' in word for word in here)}, with o {sum('o' in word for word in here)}   {' '.join(here)}")


def spelled(word: str, stock: list[str]) -> bool:
    """
    Whether a word is a run of items of the stock (longest first, with backtracking).
    """
    if not word:
        return True
    return any(word.startswith(item) and spelled(word[len(item) :], stock) for item in stock)


if __name__ == "__main__":
    main()
