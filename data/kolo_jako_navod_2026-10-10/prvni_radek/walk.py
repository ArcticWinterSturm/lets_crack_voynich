"""
Does the order of the tall signs along a first line of a paragraph follow the order of the row of the wheel?

The row has, in every quarter, k (place 7), f or p (place 9), t (place 11); f in quarters 1 and 2, p in 3 and 4.
A finger that walks the row clockwise meets k, p, t, k, p, t ...; counter-clockwise t, p, k ...
Counted: neighbouring pairs of DIFFERENT plain tall signs (p and f as one sign P) in the order they stand in a
first line; clockwise = k>P, P>t, t>k; counter = P>k, t>P, k>t. With the words of the line in another order the
two come out equal on average, so the count needs no table: k of n. Also f>p against p>f, and the same for the
lines that do not open a paragraph (where p and f are rare), and for the benched tall signs.

Raw EVA. Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import random
import corpus
from lines import GLYPHS
from collections import Counter

CLOCKWISE = {("k", "P"), ("P", "t"), ("t", "k")}
PLAIN = {"k": "k", "t": "t", "p": "P", "f": "P"}
BENCHED = {"ckh": "k", "cth": "t", "cph": "P", "cfh": "P"}


def main() -> None:
    paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    rng = random.Random(9)
    for label, lines in (("first lines of paragraphs", [p[0] for p in paragraphs]), ("other lines", [line for p in paragraphs for line in p[1:]])):
        print(f"== {label}: {len(lines)} lines")
        for name, table, skip in (("plain tall signs", PLAIN, 0), ("plain tall signs, first word left out", PLAIN, 1), ("plain and benched tall signs, first word left out", {**PLAIN, **BENCHED}, 1)):
            clockwise, counter, matrix = pairs(lines, table, skip)
            dealt = []
            for _ in range(200):
                shuffled = [rng.sample(line[skip:], len(line) - skip) for line in lines]
                c, a, _ = pairs(shuffled, table, 0)
                dealt.append(c - a)
            n = clockwise + counter
            print(f"   {name}: clockwise {clockwise} of {n} pairs of different signs ({clockwise / max(1, n):.3f}); counter {counter}; words of the line in another order give a difference as large in {sum(abs(d) >= abs(clockwise - counter) for d in dealt)} of 200")
            print("      " + "  ".join(f"{a}>{b} {matrix[(a, b)]}" for a in "kPt" for b in "kPt"))
        f_then_p(lines)
        by_hand(lines)
        print()


def signs_of(line, table: dict[str, str], skip: int) -> list[str]:
    return [table[g] for token in line[skip:] for g in GLYPHS.findall(token.written if hasattr(token, "written") else token) if g in table]


def pairs(lines, table, skip):
    matrix = Counter()
    for line in lines:
        signs = signs_of(line, table, skip)
        matrix.update(zip(signs, signs[1:]))
    clockwise = sum(n for pair, n in matrix.items() if pair in CLOCKWISE)
    counter = sum(n for (a, b), n in matrix.items() if a != b and (a, b) not in CLOCKWISE)
    return clockwise, counter, matrix


def f_then_p(lines) -> None:
    order = Counter()
    for line in lines:
        signs = [g for token in line[1:] for g in GLYPHS.findall(token.written) if g in ("p", "f")]
        order.update(zip(signs, signs[1:]))
    print(f"   p and f behind the first word, neighbours: f>p {order[('f', 'p')]}, p>f {order[('p', 'f')]}, p>p {order[('p', 'p')]}, f>f {order[('f', 'f')]}")


def by_hand(lines) -> None:
    for hand in "123":
        clockwise, counter, _ = pairs([line for line in lines if line[0].hand == hand], PLAIN, 1)
        print(f"   hand {hand}, first word left out: clockwise {clockwise} of {clockwise + counter} ({clockwise / max(1, clockwise + counter):.3f})")


if __name__ == "__main__":
    main()
