"""
Ring 4 of f57v against the column of signs of f66r and the column of f49v: is ring 4 a sequence written in the
same alphabet as the columns (a key, an order of settings), and is it the same sequence?

Sequences  ring 4: the 36 items of box.sources.wheel.items(4) in his reading, circular (any start), read clockwise or
           back. f66r: the 34 signs of the column (box.sources.f66r.column). f49v: the 26 signs left of its lines
           (box.sources.manuscript.page("f49v", kind="L")). An item or sign is one token as written (@170;, aiin,
           teodar, sh, air ...).
Measures   inventory and counts; the longest common subsequence (LCS) and the longest common run of tokens, each the
           best over every start and both directions of the circular ring 4 (the columns are read top down); the
           number of positions that agree under the best start and direction (a key read in order).
Null       the same code with the tokens of ring 4 shuffled (its multiset kept), DRAWS draws; the best over starts and
           directions is taken in the null too.
Post hoc   the stretch d 170 e f s y of ring 4 against d s f e 172 x of the f66r column (lines 18 to 23 by order) was
           seen by eye after looking; counted as what it is: the most tokens two windows of six share as a multiset,
           against the same maximum over every pair of windows in shuffled sequences.
Weak form  ring 4 as a key in order: the i-th item of ring 4 (best start, both directions) against the i-th line of
           f66r: does a word of the line hold the item's letters as a run (a single sign: holds that sign)? Null:
           ring 4 shuffled.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/ring4_column.py
"""

from __future__ import annotations

import random
import itertools
import functools
from collections import Counter

import column_common as common
from box.sources import manuscript
from box.sources import wheel as wheel_data

DRAWS = 2000
WINDOW = 6


def main() -> None:
    ring = tuple(item.text for item in wheel_data.items(4))
    f66r = tuple(sign.text for sign in common.column_signs())
    f49v = tuple(line[0].written for line in manuscript.page("f49v", kind="L").lines())
    sequences = {"ring 4": ring, "f66r column": f66r, "f49v column": f49v}
    for name, seq in sequences.items():
        print(f"{name} ({len(seq)}): {' '.join(seq)}")

    print("\n== inventory (counts)")
    tokens = sorted(
        set(ring) | set(f66r) | set(f49v), key=lambda t: (-sum(Counter(s)[t] for s in sequences.values()), t)
    )
    print(f"{'token':<8}" + "".join(f"{name:>13}" for name in sequences))
    for token in tokens:
        print(f"{token:<8}" + "".join(f"{Counter(seq)[token]:>13}" for seq in sequences.values()))
    for a, b in itertools.combinations(sequences, 2):
        shared = sum((Counter(sequences[a]) & Counter(sequences[b])).values())
        print(f"shared tokens as multisets, {a} / {b}: {shared}")

    rng = random.Random(1124)
    print(
        f"\n== ring 4 (circular, any start, both directions) against the columns; null: ring 4 shuffled, {DRAWS} draws"
    )
    for name, column in (("f66r column", f66r), ("f49v column", f49v)):
        compare(name, ring, column, rng)
    print("\n== f66r column against f49v column (f49v as a circle too, both directions)")
    compare("f66r column vs f49v", f49v, f66r, rng)

    print(
        "\n== POST HOC: windows of six sharing tokens as multisets (seen by eye after looking: d 170 e f s y / d s f e 172 x)"
    )
    for name, column in (("f66r column", f66r), ("f49v column", f49v)):
        best, pairs = window_overlap(rotations(ring)[0], column)
        null = [window_overlap(tuple(rng.sample(ring, len(ring))), column)[0] for _ in range(DRAWS)]
        print(
            f"   ring 4 / {name}: most shared {best} of {WINDOW}; pairs of windows at that: {pairs}; shuffled ring 4 reaches >= {best}: {sum(n >= best for n in null) / DRAWS:.3f}"
        )

    print("\n== WEAK FORM: i-th item of ring 4 held by a word of the i-th line of f66r (best start and direction)")
    lines = [[word.written for word in line] for line in common.lines()]
    observed, where = key_in_order(ring, lines)
    null = [key_in_order(tuple(rng.sample(ring, len(ring))), lines)[0] for _ in range(DRAWS // 4)]
    print(
        f"   best: {observed} of {len(lines)} lines ({where}); shuffled ring 4: mean {sum(null) / len(null):.1f}, max {max(null)}, >= observed {sum(n >= observed for n in null) / len(null):.3f}"
    )


def rotations(seq: tuple[str, ...]) -> list[tuple[str, ...]]:
    """Every start of a circle, clockwise, then every start read back."""
    back = tuple(reversed(seq))
    return [seq[k:] + seq[:k] for k in range(len(seq))] + [back[k:] + back[:k] for k in range(len(back))]


def compare(name: str, circle: tuple[str, ...], column: tuple[str, ...], rng: random.Random) -> None:
    observed = best_scores(circle, column)
    null = [best_scores(tuple(rng.sample(circle, len(circle))), column) for _ in range(DRAWS)]
    print(f"-- {name}")
    for k, label in enumerate(("LCS", "longest common run", "positions agreeing")):
        values = [n[k][0] for n in null]
        print(
            f"   {label}: {observed[k][0]} ({observed[k][1]}); shuffled: mean {sum(values) / len(values):.2f}, max {max(values)}, >= observed {sum(v >= observed[k][0] for v in values) / len(values):.3f}"
        )


def best_scores(circle: tuple[str, ...], column: tuple[str, ...]) -> tuple[tuple[int, str], ...]:
    found = [(lcs(r, column), run(r, column), agree(r, column), k) for k, r in enumerate(rotations(circle))]
    out = []
    for measure in range(3):
        value, k = max((f[measure], f[3]) for f in found)
        out.append((value, f"start {k % len(circle)} {'clockwise' if k < len(circle) else 'back'}"))
    return tuple(out)


def lcs(a: tuple[str, ...], b: tuple[str, ...]) -> int:
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b):
            cur.append(prev[j] + 1 if x == y else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]


def run(a: tuple[str, ...], b: tuple[str, ...]) -> int:
    best = 0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b):
            cur.append(prev[j] + 1 if x == y else 0)
        best = max(best, max(cur))
        prev = cur
    return best


def agree(a: tuple[str, ...], b: tuple[str, ...]) -> int:
    return sum(x == y for x, y in zip(a, b))


def window_overlap(circle: tuple[str, ...], column: tuple[str, ...]) -> tuple[int, int]:
    """The most tokens a window of WINDOW of the circle shares with one of the column (multisets), and how many pairs reach it."""
    ring_windows = [Counter((circle + circle)[k : k + WINDOW]) for k in range(len(circle))]
    column_windows = [Counter(column[k : k + WINDOW]) for k in range(len(column) - WINDOW + 1)]
    shared = [sum((a & b).values()) for a in ring_windows for b in column_windows]
    best = max(shared)
    return best, shared.count(best)


@functools.cache
def letters_of(token: str) -> str:
    return token.replace("@", "").replace(";", "").replace("'", "")


def key_in_order(circle: tuple[str, ...], lines: list[list[str]]) -> tuple[int, str]:
    best = (-1, "")
    for k, r in enumerate(rotations(circle)):
        hits = sum(any(letters_of(item) in word for word in line) for item, line in zip(r, lines))
        best = max(best, (hits, f"start {k % len(circle)} {'clockwise' if k < len(circle) else 'back'}"))
    return best


if __name__ == "__main__":
    main()
