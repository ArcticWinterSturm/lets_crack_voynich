"""
Details of the table 'extra sign x start of the word': which words carry it, and whether the sign follows the
last glyph of the line above (the line break as a seam). Count only, with the same count on signs dealt anew
among the marked lines of the same stem start.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import math
import random
import corpus
from lines import GLYPHS
from collections import Counter
from collections import defaultdict


def first(word: str) -> str:
    return GLYPHS.match(word).group()


def last(word: str) -> str:
    return GLYPHS.findall(word)[-1]


def information(pairs: list[tuple[str, str]]) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(v / n * math.log2(v * n / (left[a] * right[b])) for (a, b), v in joint.items())


def main() -> None:
    text = [t for t in corpus.tokens() if t.kind == "P" and t.noise == "-"]
    by_line = defaultdict(list)
    for t in text:
        by_line[t.page, t.locus].append(t)
    order = list(by_line)
    marked = [t for t in text if t.place == 1 and t.letter.startswith("L:") and t.length > 1]

    print("the commonest stems by sign taken off (line)")
    for sign in "ydtsp":
        stems = Counter(t.stem for t in marked if t.letter == f"L:{sign}")
        print(f"  {sign} {sum(stems.values()):>4}: " + ", ".join(f"{w} {n}" for w, n in stems.most_common(22)))
    print("\nthe commonest stems by sign taken off (paragraph)")
    para = [t for t in text if t.place == 1 and t.letter.startswith("P:")]
    for sign in "ptkf":
        stems = Counter(t.stem for t in para if t.letter == f"P:{sign}")
        print(f"  {sign} {sum(stems.values()):>4}: " + ", ".join(f"{w} {n}" for w, n in stems.most_common(18)))

    print("\nsame stem under different signs (line): stems met 6 times and more")
    stems = defaultdict(Counter)
    for t in marked:
        stems[t.stem][t.letter[2:]] += 1
    for stem, seen in sorted(stems.items(), key=lambda item: -sum(item[1].values())):
        if sum(seen.values()) >= 6:
            print(f"  {stem:<10} " + "  ".join(f"{s} {n}" for s, n in seen.most_common()))

    above = {}
    for i, key in enumerate(order):
        if i and order[i - 1][0] == key[0]:
            above[key] = by_line[order[i - 1]][-1]
    rows = [(t, above[t.page, t.locus]) for t in marked if (t.page, t.locus) in above and not t.opens]
    print(f"\nline break as a seam: {len(rows)} marked lines with a line above on the page")
    pairs = [(last(up.written), t.letter[2:]) for t, up in rows]
    ends = [e for e, _ in Counter(a for a, _ in pairs).most_common(8)]
    table = Counter(pairs)
    print("  end above  " + "".join(f"{s:>6}" for s in "ydtsp") + "     n")
    for end in ends:
        n = sum(table[end, s] for s in "ydtsp")
        print(f"  -{end:<9} " + "".join(f"{table[end, s] / n:>6.0%}" for s in "ydtsp") + f"  {n:>4}")
    real = information(pairs)
    rng = random.Random(1)
    groups = defaultdict(list)
    for i, (t, up) in enumerate(rows):
        groups[first(t.stem), t.hand].append(i)
    nulls = []
    for _ in range(300):
        dealt = [None] * len(rows)
        for members in groups.values():
            signs = [pairs[i][1] for i in members]
            rng.shuffle(signs)
            for i, s in zip(members, signs):
                dealt[i] = (pairs[i][0], s)
        nulls.append(information(dealt))
    nulls.sort()
    print(f"  end of the line above tells {real:.3f} bit about the sign; signs dealt anew within the same stem start and hand: median {nulls[150]:.3f}, 95th {nulls[285]:.3f}, max {nulls[-1]:.3f}")

    print("\nfirst glyph of every line (written) by the last glyph of the line above")
    every = [(by_line[key][0], above[key]) for key in order if key in above and not by_line[key][0].opens and by_line[key][0].length > 1]
    pairs = [(last(up.written), first(t.written)) for t, up in every]
    table = Counter(pairs)
    starts = [s for s, _ in Counter(b for _, b in pairs).most_common(9)]
    print("  end above  " + "".join(f"{s:>6}" for s in starts) + "     n")
    for end in [e for e, _ in Counter(a for a, _ in pairs).most_common(8)]:
        n = sum(v for (a, _), v in table.items() if a == end)
        print(f"  -{end:<9} " + "".join(f"{table[end, s] / n:>6.0%}" for s in starts) + f"  {n:>4}")
    real = information(pairs)
    nulls = []
    by_page = defaultdict(list)
    for i, (t, up) in enumerate(every):
        by_page[t.page].append(i)
    for _ in range(300):
        dealt = [None] * len(every)
        for members in by_page.values():
            got = [pairs[i][1] for i in members]
            rng.shuffle(got)
            for i, s in zip(members, got):
                dealt[i] = (pairs[i][0], s)
        nulls.append(information(dealt))
    nulls.sort()
    print(f"  {len(pairs)} lines: {real:.3f} bit; first glyphs dealt anew within the page: median {nulls[150]:.3f}, 95th {nulls[285]:.3f}, max {nulls[-1]:.3f}")


main()
