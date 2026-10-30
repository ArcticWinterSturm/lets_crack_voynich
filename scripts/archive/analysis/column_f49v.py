"""
What does the margin glyph of f49v say about its line? (T5 of mechanismus.md; RemoteFox, 2 Oct 2026)

The column before the 26 lines of f49v, with f read as p and @192 as r, is the series p o r y e @140 three
times over, with k s and @164 put in between and d y e k y after it. Asked here, with the glyphs permuted among
the lines as the null:
- do lines under the same glyph share a group of two or three glyphs in their first word (the best such group
  is looked for among all of them, and the same search is done on every permutation, so that picking the
  group after seeing the page costs nothing),
- the same for any word of the line,
- are lines at the same place of the three cycles more alike than lines at different places (shared words,
  shared cores, first glyph, number of words).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/column_f49v.py
"""

from __future__ import annotations

import re
import math
import random
from pathlib import Path
from lines import GLYPHS
from word_parts import parts
from collections import Counter

SAME = {"f": "p", "@192;": "r"}
RUNS = 5000


def main() -> None:
    column, lines = read()
    print("  column: " + " ".join(column))
    for glyph, line in zip(column, lines):
        print(f"     {glyph:<6} {' '.join(''.join(w) for w in line)}")
    rng = random.Random(1)
    for title, pick in (("first word", lambda line: line[:1]), ("any word", lambda line: line)):
        real, what = best(column, lines, pick)
        beaten = 0
        for _ in range(RUNS):
            mixed = column[:]
            rng.shuffle(mixed)
            beaten += best(mixed, lines, pick)[0] >= real
        print(f"\n  best group of glyphs shared by the lines of one margin glyph, {title}: {what}")
        print(f"     as strong or stronger with the margin glyphs shuffled: {beaten} of {RUNS}")
    cycle = [i for i in range(len(column)) if i in (*range(0, 6), *range(8, 14), *range(15, 21))]
    place = {i: k % 6 for k, i in enumerate(cycle)}
    measures = {
        "shared words": lambda a, b: len(set(a) & set(b)) / len(set(a) | set(b)),
        "shared cores": lambda a, b: jaccard({parts(w)[1] for w in a}, {parts(w)[1] for w in b}),
        "same first glyph": lambda a, b: float(a[0][0] == b[0][0]),
        "likeness of the number of words": lambda a, b: -abs(len(a) - len(b)),
    }
    print("\n  the three cycles: lines at the same place against lines at different places")
    for name, measure in measures.items():
        real = contrast(cycle, place, lines, measure)
        mixed = []
        for _ in range(RUNS):
            order = cycle[:]
            rng.shuffle(order)
            mixed.append(contrast(order, {i: k % 6 for k, i in enumerate(order)}, lines, measure))
        print(f"     {name:<34} same - different {real:+.3f}; shuffled places as high in {sum(m >= real for m in mixed)} of {RUNS}")


def read() -> tuple[list[str], list[list[tuple[str, ...]]]]:
    column, lines = [], []
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        found = re.match(r"<f49v\.\d+,[^>]*([LP])0>\s+(.*)", raw)
        if not found:
            continue
        body = re.sub(r"<[^>]*>", ".", found.group(2))
        body = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", body).replace("{", "").replace("}", "").replace("'", "")
        if found.group(1) == "L":
            column.append(SAME.get(body.strip(), body.strip()))
        else:
            words = [tuple(GLYPHS.findall(w)) for w in re.split(r"[.,]", re.sub(r"@\d+;", "", body)) if w]
            lines.append([w for w in words if w])
    return column, lines


def groups(words: list[tuple[str, ...]]) -> set[tuple[str, ...]]:
    return {w[i : i + n] for w in words for n in (2, 3) for i in range(len(w) - n + 1)}


def best(column: list[str], lines: list, pick) -> tuple[float, str]:
    seen = [groups(pick(line)) for line in lines]
    total = Counter(g for s in seen for g in s)
    top, what = 0.0, ""
    for glyph, size in Counter(column).items():
        if size < 3:
            continue
        mine = Counter(g for s, c in zip(seen, column) if c == glyph for g in s)
        for group, hits in mine.items():
            if hits < 3:
                continue
            surprise = -math.log10(tail(len(lines), total[group], size, hits))
            if surprise > top:
                top, what = surprise, f"{''.join(group)} in {hits} of {size} lines under {glyph}, in {total[group] - hits} of the other {len(lines) - size}"
    return top, what


def tail(population: int, marked: int, drawn: int, hits: int) -> float:
    return sum(math.comb(marked, k) * math.comb(population - marked, drawn - k) for k in range(hits, min(marked, drawn) + 1)) / math.comb(population, drawn)


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b)


def contrast(order: list[int], place: dict[int, int], lines: list, measure) -> float:
    same, other = [], []
    for x, i in enumerate(order):
        for j in order[x + 1 :]:
            (same if place[i] == place[j] else other).append(measure(lines[i], lines[j]))
    return sum(same) / len(same) - sum(other) / len(other)


if __name__ == "__main__":
    main()
