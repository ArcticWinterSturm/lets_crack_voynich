"""
How common is a line that carries a descent of the count like a series of ring 3?

A descent: neighbouring words whose counts of curves never rise, going from three (or more) through two and one
down to none, within at most WINDOW words (so 3 2 1 0, 3 3 2 2 1 0, 3 2 2 1 0 0 ...). Counted: lines of
paragraph text with such a descent, by hand; the same with the words of every line in shuffled order; and for
f66r and for the first lines of paragraphs apart. The lines of f66r are listed.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import random

import corpus
from curves import curves

WINDOW = 6
SHUFFLES = 200


def main() -> None:
    rng = random.Random(8)
    for hands in ("1", "2", "3", "5"):
        paragraphs = corpus.paragraph_tokens(hands=hands)
        lines = []
        for paragraph in paragraphs:
            for number, line in enumerate(paragraph):
                words = [token.written for token in line]
                if len(words) >= 4:
                    lines.append((line[0].page, line[0].locus, number == 0, words))
        counted = [[curves(word) for word in words] for _, _, _, words in lines]
        found = sum(map(descent, counted))
        dealt = sum(sum(descent(rng.sample(counts, len(counts))) for counts in counted) for _ in range(SHUFFLES)) / SHUFFLES
        first = [counts for (_, _, opening, _), counts in zip(lines, counted) if opening]
        first_found = sum(map(descent, first))
        first_dealt = sum(sum(descent(rng.sample(counts, len(counts))) for counts in first) for _ in range(SHUFFLES)) / SHUFFLES
        print(f"hand {hands}: lines of four and more words {len(lines)}; with a descent {found} ({100 * found / len(lines):.1f} %), words shuffled inside the line {dealt:.1f}; first lines of paragraphs {len(first)}: {first_found}, shuffled {first_dealt:.1f}")
        if hands == "5":
            for (page, locus, opening, words), counts in zip(lines, counted):
                if page == "f66r" and descent(counts):
                    print(f"   {page}.{locus}{' (first line of a paragraph)' if opening else ''}: {' '.join(words)}   {' '.join(map(str, counts))}")


def descent(counts: list[int]) -> bool:
    for start in range(len(counts)):
        if counts[start] < 3:
            continue
        seen = {min(counts[start], 3)}
        for index in range(start + 1, min(start + WINDOW, len(counts))):
            if counts[index] > counts[index - 1]:
                break
            seen.add(min(counts[index], 3))
            if seen == {0, 1, 2, 3}:
                return True
    return False


if __name__ == "__main__":
    main()
