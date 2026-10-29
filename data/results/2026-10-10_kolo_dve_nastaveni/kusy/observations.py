"""
Side observations of cracker 'kusy', each with a count and a null.

O1  Gallows down the leaf: share of t among k and t per line; are neighbouring lines alike (the leaf has stretches
    of k and stretches of t)? Sum of |share(line) - share(next line)| against the lines put in a random order.
    And does the sign of a line set its gallows: lines with the same sign pooled, words carrying the commonest
    gallows of their sign, against the signs dealt anew among the lines.
O2  Ring 4 cut 9/9/9/8 by count: does the item of quarter 3 hold the sign that stands at the same cell of quarter 2
    (ar>dar, o>teodar, y>sheky, t>oteeody, s>s)? Count against the nine signs of quarter 2 dealt anew among their
    cells, and against nine marks drawn from the 27 marks of quarters 0 to 2.
O3  Block salf: both lines carry the sign f. Under "the sign is the setting" the two lines would be one text.
    Words and pieces that agree column by column.
O4  The same sign before lines of different blocks (y: f66r.50, 54, 63, 66; o: 51, 56, 73, 78; d: 55, 61, 67, 81;
    f: 57, 64, 65, 69; x: 59, 72, 79): do lines with the same sign share more words or pieces than lines with
    different signs? Share of common pieces, against the signs dealt anew.

Run: python3 observations.py
"""

from __future__ import annotations

import random
import statistics
import kusy_common as kc
from collections import Counter

DRAWS = 5000
PARAGRAPH_FIRST = ("f66r.50", "f66r.63")


def main() -> None:
    rng = random.Random(8)
    gallows_down_the_leaf(rng)
    ring4_quarters(rng)
    same_sign_block()
    same_sign_lines(rng)


def gallows_down_the_leaf(rng: random.Random) -> None:
    print("O1  GALLOWS DOWN THE LEAF")
    lines = [line for line in kc.all_lines() if line.locus not in PARAGRAPH_FIRST]
    lines.sort(key=lambda line: int(line.locus.split(".")[1]))
    counted = []
    for line in lines:
        seen = Counter(kc.cut(cell, False).gallows for cell in line.cells)
        if seen["k"] + seen["t"] >= 3:
            counted.append((line.locus, line.sign, seen["k"], seen["t"]))
    print("    " + "  ".join(f"{locus[5:]}:{k}k{t}t" for locus, _, k, t in counted))
    shares = [t / (k + t) for _, _, k, t in counted]
    rough = lambda row: sum(abs(a - b) for a, b in zip(row, row[1:]))
    real = rough(shares)
    found = [rough(rng.sample(shares, len(shares))) for _ in range(DRAWS)]
    print(f"    lines with at least 3 of k and t: {len(counted)}; sum of steps of the share of t between neighbouring lines {real:.2f}; lines in random order mean {statistics.mean(found):.2f}; share of orders at most as rough {sum(f <= real for f in found) / DRAWS:.3f}")
    first, second = [c for c in counted if int(c[0][5:]) <= 62], [c for c in counted if int(c[0][5:]) >= 73 and int(c[0][5:]) <= 76]
    print(f"    lines 51-62: k {sum(c[2] for c in first)} t {sum(c[3] for c in first)}; lines 73-76: k {sum(c[2] for c in second)} t {sum(c[3] for c in second)}")
    every = [(line.sign, [g for g in (kc.cut(cell, False).gallows for cell in line.cells) if g != kc.EMPTY]) for line in lines]

    def by_sign(signs: list[str]) -> int:
        pools: dict[str, Counter] = {}
        for sign, (_, gallows) in zip(signs, every):
            pools.setdefault(sign, Counter()).update(gallows)
        return sum(pool.most_common(1)[0][1] for pool in pools.values() if pool)

    signs = [sign for sign, _ in every]
    real = by_sign(signs)
    found = [by_sign(rng.sample(signs, len(signs))) for _ in range(DRAWS)]
    print(f"    words carrying the commonest gallows of the lines of their sign: {real} of {sum(len(g) for _, g in every)}; signs dealt anew mean {statistics.mean(found):.1f}; share of deals at least as high {sum(f >= real for f in found) / DRAWS:.3f}")


def ring4_quarters(rng: random.Random) -> None:
    print("\nO2  RING 4 CUT 9/9/9/8: DOES QUARTER 3 HOLD THE SIGN OF QUARTER 2 AT THE SAME CELL?")
    ring = kc.PACK["ring4"]
    quarters = [[item["text"] for item in ring if item["quarter_by_count"] == q] for q in range(4)]
    for q, items in enumerate(quarters):
        print(f"    quarter {q}: " + " ".join(items))
    holds = lambda sign, item: contains(kc.glyphs(item), kc.glyphs(sign))
    count = lambda signs: sum(holds(sign, item) for sign, item in zip(signs, quarters[3]))
    real = count(quarters[2])
    print("    cell by cell: " + "  ".join(f"{sign}>{item}:{'yes' if holds(sign, item) else 'no'}" for sign, item in zip(quarters[2], quarters[3])))
    dealt = [count(rng.sample(quarters[2], len(quarters[2]))) for _ in range(DRAWS)]
    marks = [item["text"] for item in ring if item["kind"] == "mark" and item["quarter_by_count"] < 3]
    drawn = [count(rng.sample(marks, len(quarters[2]))) for _ in range(DRAWS)]
    print(f"    held: {real} of {len(quarters[3])}; signs of quarter 2 dealt anew among their cells: mean {statistics.mean(dealt):.2f}, at least as many in {sum(d >= real for d in dealt) / DRAWS:.3f}; nine of the {len(marks)} marks of quarters 0-2 drawn: mean {statistics.mean(drawn):.2f}, at least as many in {sum(d >= real for d in drawn) / DRAWS:.3f}")
    for a, b in ((0, 1), (1, 2), (0, 2), (0, 3), (1, 3)):
        both = sum(holds(x, y) or holds(y, x) for x, y in zip(quarters[a], quarters[b]))
        print(f"    for comparison, quarter {a} against quarter {b}: one holds the other at {both} of {min(len(quarters[a]), len(quarters[b]))} cells")


def contains(long: tuple, short: tuple) -> bool:
    return any(long[at : at + len(short)] == short for at in range(len(long) - len(short) + 1))


def same_sign_block() -> None:
    print("\nO3  BLOCK salf: TWO LINES WITH THE SAME SIGN f")
    block = next(b for b in kc.project_blocks() if b.word == "salf")
    first, second = block.lines
    cols = kc.columns(first, second)
    print("    " + "  ".join(f"{a}|{b}" for a, b in cols))
    for name in ("word", "body", "residue", "front0", "back", "e", "gallows", "start"):
        print(f"    {name:<8} the same in {sum(kc.unit(a, name) == kc.unit(b, name) for a, b in cols)} of {len(cols)} columns")
    common = set(kc.folded(w) for w in first.cells) & set(kc.folded(w) for w in second.cells)
    print(f"    words the two lines share at any place: {len(common)} ({' '.join(sorted(common)) or 'none'})")


def same_sign_lines(rng: random.Random) -> None:
    print("\nO4  LINES OF DIFFERENT BLOCKS WITH THE SAME SIGN")
    lines = kc.all_lines()
    signs = [kc_sign(line.sign) for line in lines]
    seen = Counter(signs)
    print("    signs with more than one line: " + "  ".join(f"{s} x{n}" for s, n in seen.most_common() if n > 1))
    for name in ("word", "body", "back", "front0"):
        bags = [Counter(kc.unit(cell, name) for cell in line.cells) for line in lines]

        def shared(order: list[str]) -> float:
            total, pairs = 0.0, 0
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    if order[i] == order[j]:
                        total += sum((bags[i] & bags[j]).values()) / min(sum(bags[i].values()), sum(bags[j].values()))
                        pairs += 1
            return total / pairs

        real = shared(signs)
        found = [shared(rng.sample(signs, len(signs))) for _ in range(DRAWS // 5)]
        print(f"    {name:<7} share of common pieces between two lines with the same sign {real:.3f}; signs dealt anew mean {statistics.mean(found):.3f}; share of deals at least as high {sum(f >= real for f in found) / len(found):.3f}")


def kc_sign(sign: str) -> str:
    return {"p": "f", "169": "169v"}.get(sign, sign)


if __name__ == "__main__":
    main()
