"""
The first unit of a line in the units alphabet (canon_alphabet.unit_readings, the canonical reading) as the
indicator of RemoteFox's line cipher (20 Oct 2026: the scribe writes a letter at the start of the line and sets the
beak between two rings to it): how often it is a sign of the row of ring 2 (a place the beak can point to), how its
distribution differs from the first unit of a word inside the line, and whether it says anything about the rest of
the line. The same row check for the last unit of a word (the prevword rule: the turn of a word is the place of the
last unit of the word before).

Question   is the line's first unit a row sign, and does the rest of the line depend on it?
Measure    shares; mutual information (bits) between the line's first unit and (a) every unit of words 2.., (b) the
           first unit of words 2..; z against the null.
Null       the first units dealt again among the lines of the same page, 200 times (keeps the page); a second
           null deals only among the lines of a page whose first unit is a gallows (t k p f, the paragraph's first
           line mostly) or is not, keeping that class.
Control    none (a diagnostic, not a test; the known EVA facts: E3, E13, E14, I46, I57, I59).
Merged     nothing beyond the canon reading: sh is its canonical bench s e e, a bench gallows X e e.

Run from data/:
PYTHONPATH=../scripts python ../scripts/line_initial_units.py > line_initial_units_run.txt
"""

from __future__ import annotations

import sys
import math
import random
from pathlib import Path
from collections import Counter
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_hruba as hruba  # noqa: E402

NULLS = 200
GALLOWS = {"t", "k", "p", "f"}


def main() -> None:
    row = hruba.row_places(kolo.load_rings())
    for hand in ("1", "23"):
        lines = [(page, [units_of(w) for w in words]) for page, words in lamac.lines_with_pages(hand)]
        report(hand, lines, row)


def units_of(word: str) -> tuple[str, ...]:
    """The canonical reading of a word in units."""
    return hruba.word_readings(word, hruba.Reading())[0]


def report(hand: str, lines: list[tuple[str, list[tuple[str, ...]]]], row: dict[str, int]) -> None:
    initial = Counter(words[0][0] for _, words in lines)
    inner = Counter(w[0] for _, words in lines for w in words[1:])
    final = Counter(w[-1] for _, words in lines for w in words)
    n_lines, n_inner, n_final = sum(initial.values()), sum(inner.values()), sum(final.values())
    print(f"\n== hand {hand}: {n_lines} lines, {n_inner} inner words")
    print("first unit of the line: share, share as first unit of an inner word, ratio, row place")
    for unit, n in initial.most_common(14):
        place = row.get(unit)
        print(f"   {shown(unit):<6} {n / n_lines:6.1%} {inner[unit] / n_inner:6.1%} {n / n_lines / max(1e-9, inner[unit] / n_inner):6.1f}x   {'-' if place is None else place}")
    print(f"line's first unit on the row: {sum(n for u, n in initial.items() if u in row) / n_lines:.1%}; first unit of an inner word on the row: {sum(n for u, n in inner.items() if u in row) / n_inner:.1%}")
    print(f"last unit of a word on the row: {sum(n for u, n in final.items() if u in row) / n_final:.1%}; commonest last units: " + ", ".join(f"{shown(u)} {n / n_final:.0%}{'' if u in row else ' (off)'}" for u, n in final.most_common(10)))

    pages = defaultdict(list)
    for li, (page, _) in enumerate(lines):
        pages[page].append(li)
    firsts = [words[0][0] for _, words in lines]
    rests = [[u for w in words[1:] for u in w] for _, words in lines]
    starts = [[w[0] for w in words[1:]] for _, words in lines]
    classes = defaultdict(list)
    for li, (page, words) in enumerate(lines):
        classes[(page, words[0][0] in GALLOWS)].append(li)
    rng = random.Random(7)
    for name, rest in (("every unit of words 2..", rests), ("first unit of words 2..", starts)):
        real = mutual_information(firsts, rest)
        for held, groups in (("page", pages), ("page and gallows", classes)):
            nulls = [mutual_information(dealt(firsts, groups, rng), rest) for _ in range(NULLS)]
            mean = sum(nulls) / NULLS
            sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / (NULLS - 1))
            above = sum(x >= real for x in nulls)
            print(f"line's first unit vs {name}: {real:.4f} bits, null holding {held} {mean:.4f} +- {sd:.4f}, z {(real - mean) / sd:+.1f}, null as high {above}/{NULLS}")


def mutual_information(firsts: list[str], rests: list[list[str]]) -> float:
    """MI between the first unit of a line and a unit of its rest, every unit of the rest one pair."""
    joint = Counter((f, u) for f, rest in zip(firsts, rests) for u in rest)
    n = sum(joint.values())
    left, right = Counter(), Counter()
    for (f, u), c in joint.items():
        left[f] += c
        right[u] += c
    return sum(c / n * math.log2(c * n / (left[f] * right[u])) for (f, u), c in joint.items())


def dealt(firsts: list[str], groups: dict, rng: random.Random) -> list[str]:
    """The first units dealt again among the lines of every group."""
    out = list(firsts)
    for lis in groups.values():
        values = [firsts[li] for li in lis]
        rng.shuffle(values)
        for li, v in zip(lis, values):
            out[li] = v
    return out


def shown(unit: str) -> str:
    return "".join(f"@{ord(c) - 0xE000};" if ord(c) >= 0xE000 else c for c in unit)


if __name__ == "__main__":
    main()
