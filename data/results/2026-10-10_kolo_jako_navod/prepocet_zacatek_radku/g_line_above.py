"""
Does the end of the line above tell which sign the first word of a line gets? The plug-in mutual information
(bits) between the last glyph of the line above on the same page and the sign the rule of the corpus takes off
the first word of the line; beside it the same with the signs dealt anew among the lines of the same hand and
the same first glyph of the stem (300 deals). The same for the first glyph of every line as written, dealt
anew within the page.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python g_line_above.py
"""

from __future__ import annotations

import math
import random
import corpus
import common
import statistics
from collections import Counter
from collections import defaultdict

DEALS = 300


def information(pairs: list[tuple[str, str]]) -> float:
    whole = len(pairs)
    both, one, other = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    return sum(count / whole * math.log2(count * whole / (one[a] * other[b])) for (a, b), count in both.items())


def main() -> None:
    rows = [row for row in corpus.tokens() if row.kind == "P" and row.noise == "-"]
    lines: dict[tuple[str, str], list] = defaultdict(list)
    for row in rows:
        lines[(row.page, row.locus)].append(row)
    keys = list(lines)
    marked, every = [], []
    for at, key in enumerate(keys):
        if at == 0 or keys[at - 1][0] != key[0]:
            continue

        above = common.glyphs(lines[keys[at - 1]][-1].written)[-1]
        head = lines[key][0]
        if head.place != 1:
            continue

        every.append((above, common.glyphs(head.written)[0], key[0]))
        if head.letter.startswith("L:"):
            marked.append((above, head.letter[2:], (head.hand, common.glyphs(head.stem)[0])))
    real = information([(a, b) for a, b, _ in marked])
    rng = random.Random(8)
    dealt = []
    groups = defaultdict(list)
    for at, (_, _, group) in enumerate(marked):
        groups[group].append(at)
    for _ in range(DEALS):
        signs = [sign for _, sign, _ in marked]
        for found in groups.values():
            moved = [signs[at] for at in found]
            rng.shuffle(moved)
            for at, sign in zip(found, moved):
                signs[at] = sign
        dealt.append(information([(above, sign) for (above, _, _), sign in zip(marked, signs)]))
    dealt.sort()
    print(f"lines with a sign taken off and a line above on the page: {len(marked)}; the end above tells {real:.3f} bit about the sign; dealt anew within hand and start of the stem: median {statistics.median(dealt):.3f}, 95th {dealt[int(0.95 * DEALS)]:.3f}, max {dealt[-1]:.3f}; as much or more in {sum(value >= real for value in dealt)} of {DEALS}")
    ends = Counter(a for a, _, _ in marked)
    for end, count in ends.most_common(8):
        signs = Counter(sign for a, sign, _ in marked if a == end)
        print(f"   above -{end} ({count}): " + ", ".join(f"{sign} {signs[sign] / count:.0%}" for sign in "ydtsp"))

    real = information([(a, b) for a, b, _ in every])
    pages = defaultdict(list)
    for at, (_, _, page) in enumerate(every):
        pages[page].append(at)
    dealt = []
    for _ in range(DEALS):
        firsts = [first for _, first, _ in every]
        for found in pages.values():
            moved = [firsts[at] for at in found]
            rng.shuffle(moved)
            for at, first in zip(found, moved):
                firsts[at] = first
        dealt.append(information([(above, first) for (above, _, _), first in zip(every, firsts)]))
    dealt.sort()
    print(f"every line with a line above ({len(every)}): the end above tells {real:.3f} bit about the first glyph of the line; first glyphs dealt anew within the page: median {statistics.median(dealt):.3f}, 95th {dealt[int(0.95 * DEALS)]:.3f}; as much or more in {sum(value >= real for value in dealt)} of {DEALS}")


if __name__ == "__main__":
    main()
