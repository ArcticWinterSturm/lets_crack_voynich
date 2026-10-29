"""
Word order with the seam taken out of the picture.

Only pairs of neighbouring words in which the first has an ending and the second has a beginning: the two
cores then do not touch the boundary. Held-out bits the core of the first word adds to the core of the
second, minus the same with the second cores permuted among the selected pairs of the page. The same two
places apart (the word between them is ignored). Every period text with the crude cut (first letter,
middle, last two letters; words of at least 5 letters), pages of 150 words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/core_order.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from pages import voynich_pages
from word_parts import split
from lm_gain import read_text
from part_attention import gain
from multiprocessing import Pool

SHUFFLES = 20
SIZE = 10_000


def main() -> None:
    pages = voynich_pages()
    print("  bits the core of a word adds to the core of the next word (boundary parts present on both sides), above the page permuted")
    for hand in ("1", "2", "3"):
        units = [[tuple("".join(part) for part in split(w)) for w in line] for p in pages if p.hand == hand for line in p.lines]
        page_of = [i for i, p in enumerate(p for p in pages if p.hand == hand) for _ in p.lines]
        print(f"     Voynich hand {hand}: " + "; ".join(f"distance {gap}: {value:.3f} ({count} pairs)" for gap, (value, count) in ((g, measure(units, page_of, g)) for g in (1, 2))))
    with Pool(4) as pool:
        rows = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    for k, gap in enumerate((1, 2)):
        column = sorted(r[k] for r in rows)
        print(f"     {len(rows)} texts, distance {gap}: minimum {column[0]:.3f}, 5 % {column[len(column) // 20]:.3f}, median {statistics.median(column):.3f}")


def measure(lines: list[list[tuple[str, str, str]]], page_of: list[int], gap: int) -> tuple[float, int]:
    rng = random.Random(127)
    pairs = [(page, line[i][1], line[i + gap][1]) for page, line in zip(page_of, lines) for i in range(len(line) - gap) if line[i][2] and line[i + gap][0] and line[i][1] and line[i + gap][1]]
    half = len(pairs) // 2
    order = list(range(len(pairs)))
    rng.shuffle(order)

    def score(rows: list[tuple[int, str, str]]) -> float:
        train = [(a, b) for k, (_, a, b) in enumerate(rows) if k % 2 == 0]
        test = [(a, b) for k, (_, a, b) in enumerate(rows) if k % 2 == 1]
        return gain(train, test)

    nulls = []
    for _ in range(SHUFFLES):
        by_page = {}
        for page, _, b in pairs:
            by_page.setdefault(page, []).append(b)
        for values in by_page.values():
            rng.shuffle(values)
        nulls.append(score([(page, a, by_page[page].pop()) for page, a, _ in pairs]))
    return score(pairs) - statistics.fmean(nulls), len(pairs)


def scan(path: Path) -> tuple[float, float] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    words = words[:SIZE]
    lines = [[(w[:1], w[1:-2], w[-2:]) if len(w) >= 5 else ("", "", "") for w in words[i : i + 9]] for i in range(0, len(words), 9)]
    page_of = [i * 9 // 150 for i in range(len(lines))]
    return measure(lines, page_of, 1)[0], measure(lines, page_of, 2)[0]


if __name__ == "__main__":
    main()
