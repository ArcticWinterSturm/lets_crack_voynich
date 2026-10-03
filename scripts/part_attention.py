"""
Which part of which earlier word says something about which part of a word? (RemoteFox, 2 Oct 2026: "attention" over
prefix, core and ending)

Every word is cut into three parts. For every pair (part of the word `gap` places back -> part of this word)
the held-out bits that the earlier part adds to guessing the later one, minus the same after shuffling the
words inside every page (so what is left is carried by the exact distance, not by the page). Gap 0 = inside
one word (how much one part says about another part of the same word; no shuffle).

Two cuts:
- Voynich cut: prefix, core, ending (word_parts.py),
- crude cut, the same for Voynich and for every period text: first letter, middle, last two letters.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/part_attention.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from collections import Counter
from pages import voynich_pages
from word_parts import split
from lm_gain import read_text
from collections import defaultdict
from multiprocessing import Pool

ALPHA = 0.5
GAPS = (1, 2, 3, 4)
TEXT_GAPS = (1, 2, 3)
SIZE = 10_000
PAGE = 150
SHUFFLES = 3
NAMES = ("prefix", "core", "ending")
CRUDE = ("first", "middle", "last two")

Parts = tuple[str, str, str]


def main() -> None:
    pages = voynich_pages()
    hands = {hand: [[p.words for p in pages if p.hand == hand and len(p.words) >= 30]] for hand in ("1", "2", "3")}
    for cut, names, label in ((proper, NAMES, "Voynich cut"), (crude_glyphs, CRUDE, "crude cut")):
        print(f"\n  {label}: bits the part in the row (earlier word) adds to the part in the column (this word), above the shuffled page")
        for hand, (units,) in hands.items():
            parts = [[cut(w) for w in unit] for unit in units]
            inside = within(parts)
            print(f"\n  hand {hand}   inside one word: " + ", ".join(f"{names[a]} -> {names[b]} {inside[a, b]:.2f}" for a in range(3) for b in range(3) if a != b))
            tables = {gap: matrix(parts, gap) for gap in GAPS}
            print(f"  {'':<12}" + "".join(f"{'gap ' + str(g):^27}" for g in GAPS))
            print(f"  {'':<12}" + "".join("".join(f"{n:>9}" for n in names) for _ in GAPS))
            for a in range(3):
                print(f"  {names[a]:<12}" + "".join("".join(f"{tables[g][a, b]:>9.3f}" for b in range(3)) for g in GAPS))

    with Pool(4) as pool:
        texts = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]
    print(f"\n  crude cut on {len(texts)} texts (5 % / median / 95 %)")
    for k, gap in enumerate(TEXT_GAPS):
        print(f"  gap {gap}")
        for a in range(3):
            cells = ""
            for b in range(3):
                column = sorted(t[k][a, b] for t in texts)
                cells += f"{f'{column[len(column) // 20]:.3f} / {statistics.median(column):.3f} / {column[-len(column) // 20]:.3f}':>28}"
            print(f"  {CRUDE[a]:<12}{cells}")
    for a, b in ((0, 2), (2, 0), (1, 2), (2, 1), (0, 1), (1, 0)):
        column = sorted(t[len(TEXT_GAPS)][a, b] for t in texts)
        print(f"  inside one word, {CRUDE[a]} -> {CRUDE[b]}: {column[len(column) // 20]:.2f} / {statistics.median(column):.2f} / {column[-len(column) // 20]:.2f}")


def proper(word: tuple[str, ...]) -> Parts:
    prefix, core, ending = split(word)
    return "".join(prefix), "".join(core), "".join(ending)


def crude_glyphs(word: tuple[str, ...]) -> Parts:
    return word[0], "".join(word[1:-2]), "".join(word[1:][-2:])


def crude_letters(word: str) -> Parts:
    return word[0], word[1:-2], word[1:][-2:]


def gain(pairs_train: list[tuple[str, str]], pairs_test: list[tuple[str, str]]) -> float:
    unigram = Counter(b for _, b in pairs_train)
    table = defaultdict(Counter)
    for a, b in pairs_train:
        table[a][b] += 1
    total = sum(unigram.values())
    size = len({b for _, b in pairs_train + pairs_test})
    saved = 0.0
    for a, b in pairs_test:
        p_unigram = (unigram[b] + ALPHA) / (total + ALPHA * size)
        row = table.get(a)
        if row:
            saved += math.log2((row[b] + ALPHA * size * p_unigram) / (sum(row.values()) + ALPHA * size) / p_unigram)
    return saved / max(len(pairs_test), 1)


def raw(units: list[list[Parts]], gap: int) -> dict[tuple[int, int], float]:
    out = {}
    for a in range(3):
        for b in range(3):
            if gap == 0 and a == b:
                continue
            train = [(u[i][a], u[i + gap][b]) for u in units[::2] for i in range(len(u) - gap)]
            test = [(u[i][a], u[i + gap][b]) for u in units[1::2] for i in range(len(u) - gap)]
            out[a, b] = gain(train, test)
    return out


def within(units: list[list[Parts]]) -> dict[tuple[int, int], float]:
    return raw(units, 0)


def matrix(units: list[list[Parts]], gap: int) -> dict[tuple[int, int], float]:
    rng = random.Random(5)
    written = raw(units, gap)
    for _ in range(SHUFFLES):
        mixed = raw([rng.sample(u, len(u)) for u in units], gap)
        for key in written:
            written[key] -= mixed[key] / SHUFFLES
    return written


def scan(path: Path) -> list[dict] | None:
    words = read_text(path.stem)
    if len(words) < SIZE:
        return None
    parts = [[crude_letters(w) for w in words[i : i + PAGE]] for i in range(0, SIZE, PAGE)]
    return [matrix(parts, gap) for gap in TEXT_GAPS] + [within(parts)]


if __name__ == "__main__":
    main()
