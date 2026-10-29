"""
Where in a word does every sign of the row of seventeen stand, and does the row sort its signs by that?

For every glyph of the paragraph text: how often it is the first glyph of a word, an inner glyph, the last
glyph, and how much more often it opens the first word of a line than a word inside a line. Printed in the
order of the row with the parity of the place, for hands 1, 2, 3, 5 and for three forms of the text (as
written; cleaned and cut into standing words; cut into buckets). Nothing is merged except f with p, which
the row writes on one place.

Then the count: with the plain signs of the row dealt anew over the places they hold, how often do the
signs that open words all fall on one parity?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/roles.py
"""

from __future__ import annotations

import itertools
from collections import Counter

import corpus
from wheel import ROW

FORMS = (("as written", ()), ("standing words", ("noise", "letters", "standing")), ("buckets", ("noise", "letters", "bucket")))
HANDS = ("1", "2", "3", "4", "5", "123")
PLAIN = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "p": 9, "t": 11, "y": 15}
OTHERS = ("q", "s", "ch", "sh", "e", "a", "i", "n", "x", "g", "ckh", "cth", "cph", "cfh")


def main() -> None:
    for form, layers in FORMS:
        for hands in HANDS:
            kind = "CR" if hands == "4" else "P"
            lines = corpus.lines(layers, kind=kind, hands=hands)
            print(f"\n== {form}, hand {hands}, {'circles and rays' if kind == 'CR' else 'paragraphs'}: {sum(len(line) for line in lines)} words")
            report(lines)
    print("\n== the count: plain signs of the row dealt anew over the places they hold")
    openers = {"o", "d", "k", "p", "t", "y"}
    places = sorted(PLAIN.values())
    fits = sum(1 for chosen in itertools.combinations(places, len(openers)) if len({place % 2 for place in chosen}) == 1 and len({place % 2 for place in places if place not in chosen}) == 1)
    total = sum(1 for _ in itertools.combinations(places, len(openers)))
    print(f"  six openers and three closers on places {places}: the two kinds on two parities in {fits} dealings of {total}")
    places = sorted([*PLAIN.values(), 12])
    fits = sum(1 for chosen in itertools.combinations(places, len(openers)) if len({place % 2 for place in chosen}) == 1 and len({place % 2 for place in places if place not in chosen}) == 1)
    total = sum(1 for _ in itertools.combinations(places, len(openers)))
    print(f"  with place 12 taken as a closer: {fits} of {total}")


def report(lines: list[list[tuple[str, ...]]]) -> None:
    first, inner, last, alone, line_first, inside_first = Counter(), Counter(), Counter(), Counter(), Counter(), Counter()
    for line in lines:
        for number, word in enumerate(line):
            word = tuple("p" if g == "f" else "i" if set(g) == {"i"} else g for g in word)
            if not word or "?" in word:
                continue
            (line_first if number == 0 else inside_first)[word[0]] += 1
            if len(word) == 1:
                alone[word[0]] += 1
                continue
            first[word[0]] += 1
            last[word[-1]] += 1
            inner.update(word[1:-1])
    lines_n, inside_n = sum(line_first.values()), sum(inside_first.values())
    print(f"  {'place':>5s} {'sign':5s} {'n':>6s} {'first%':>7s} {'inner%':>7s} {'last%':>6s} {'alone%':>7s} {'line start x':>12s}")
    rows = [(place + 1, sign) for place, sign in enumerate(ROW)] + [(0, sign) for sign in OTHERS]
    for place, sign in rows:
        glyph = {"f": "p", "169v": "", "r?": "", "170": "", "171": "", "172": "", "c": "", "v": "v"}.get(sign, sign)
        total = first[glyph] + inner[glyph] + last[glyph] + alone[glyph]
        label = f"{place:5d}" if place else "    -"
        parity = "odd " if place % 2 else "even" if place else "    "
        if not glyph or not total:
            print(f"  {label} {sign:5s} {'-':>6s} {'':>7s} {'':>7s} {'':>6s} {'':>7s} {'':>12s} {parity}")
            continue
        ratio = (line_first[glyph] / lines_n) / (inside_first[glyph] / inside_n) if inside_first[glyph] else float("inf")
        print(f"  {label} {sign:5s} {total:6d} {100 * first[glyph] / total:7.1f} {100 * inner[glyph] / total:7.1f} {100 * last[glyph] / total:6.1f} {100 * alone[glyph] / total:7.1f} {ratio:12.2f} {parity}")


if __name__ == "__main__":
    main()
