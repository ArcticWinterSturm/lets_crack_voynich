"""
Does ring 4 read as words of the book when its single signs are joined, and where would the breaks fall?

The single signs of ring 4 are written in one row (aiin as a-ii-n, ar as a-r, the doubted r? as r; the signs the
book does not write, v 170 171 c x, stay as they are and can be part of no word). Every run of two or more
neighbouring signs that is a word of the paragraph text of the book (raw EVA, f57v left out, at least MIN_COUNT
times) is listed, and the cut of the row into such words that covers most signs is printed. Null: the same signs
in random order, cut the same way. The same is done for the marks of rings 3 and 1 and for the leaf column.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import signs
import random
import label_pages
from collections import Counter

MIN_COUNT = 3
DEALS = 2000
SEED = 20261010
SPELL = {"aiin": ("a", "ii", "n"), "ar": ("a", "r"), "air": ("a", "i", "r"), "r?": ("r",), "195": ("172",)}
ROWS = {"ring 4 singles": signs.RING4_SINGLES, "ring 3 marks": signs.RING3, "ring 1 marks": signs.RING1, "leaf column": signs.COLUMN, "loop: ring 3 then ring 1": signs.LOOP}


def main() -> None:
    rng = random.Random(SEED)
    words = book_words()
    print(f"words of the book standing at least {MIN_COUNT} times: {len(words)}")
    for name, row in ROWS.items():
        covered, cut = best_cut(row, words)
        dealt = []
        for _ in range(DEALS):
            mixed = row[:]
            rng.shuffle(mixed)
            dealt.append(best_cut(mixed, words)[0])

        print()
        print(f"{name}: {len(row)} signs, {covered} covered by words of the book")
        print("   " + " ".join(cut))
        print(f"   same signs in random order: {sum(dealt) / DEALS:.1f} covered on average, at least {covered} in {sum(d >= covered for d in dealt) / DEALS:.3f}")
        found = runs(row, words)
        print("   every run that is a word: " + ", ".join(f"{''.join(run)} {words[run]}" for run in sorted(set(found), key=lambda run: -words[run])[:30]))


def book_words() -> Counter[tuple[str, ...]]:
    counts: Counter[tuple[str, ...]] = Counter()
    for name, page in label_pages.read().items():
        if name == "f57v":
            continue

        for line in page.lines:
            if line.kind.startswith("P"):
                counts.update(tuple(word) for word in line.words)

    return Counter({word: count for word, count in counts.items() if count >= MIN_COUNT and len(word) >= 2})


def spelled(sign: str) -> tuple[str, ...]:
    return SPELL.get(sign, (sign,))


def runs(row: list[str], words: Counter[tuple[str, ...]]) -> list[tuple[str, ...]]:
    found = []
    for start in range(len(row)):
        for end in range(start + 2, min(len(row), start + 6) + 1):
            glyphs = tuple(glyph for sign in row[start:end] for glyph in spelled(sign))
            if glyphs in words:
                found.append(glyphs)

    return found


def best_cut(row: list[str], words: Counter[tuple[str, ...]]) -> tuple[int, list[str]]:
    """
    The cut into words of the book that covers most signs; signs in no word stand alone in square brackets.
    """
    best = [(0, [])] + [None] * len(row)
    for end in range(1, len(row) + 1):
        covered, cut = best[end - 1]
        choice = (covered, cut + [f"[{row[end - 1]}]"])
        for start in range(max(0, end - 6), end - 1):
            glyphs = tuple(glyph for sign in row[start:end] for glyph in spelled(sign))
            if glyphs in words and best[start][0] + end - start > choice[0]:
                choice = (best[start][0] + end - start, best[start][1] + ["".join(glyphs)])

        best[end] = choice

    return best[-1]


if __name__ == "__main__":
    main()
