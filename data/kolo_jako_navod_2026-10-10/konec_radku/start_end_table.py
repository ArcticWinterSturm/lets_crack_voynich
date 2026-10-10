"""
The joint of one line: the glyph a line starts with against the glyph it ends with, inside one page.

Counted  every pair (first glyph of the line, last glyph of the line): seen, and the mean with the last words
         of every page dealt anew among the lines of that page SHUFFLES times; a cell is printed when the mean
         is at least FLOOR, with how many deals reach the count from above and from below. m and g are one
         column (M); a last word ending in ly or ry is the column Y, not y.
Lines    paragraphs as written, unreadable words dropped; lines of at least MIN_WORDS words that neither open
         nor close a paragraph.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import random
import corpus
from collections import Counter
from collections import defaultdict

MIN_WORDS = 3
SHUFFLES = 1000
FLOOR = 4.0
ROWS = ("o", "l", "d", "r", "k", "p", "f", "t", "y", "s", "q", "ch", "sh")
COLUMNS = ("M", "Y", "y", "n", "l", "r", "s", "d", "o")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(57)
    for hands, name in (("1", "hand 1"), ("23", "hands 2 3"), (None, "all hands")):
        pages = defaultdict(list)
        for paragraph in corpus.paragraph_tokens(hands=hands):
            for line in paragraph[1:-1]:
                words = [word for token in line for word in corpus.words_of(token, ("unreadable",))]
                if len(words) >= MIN_WORDS:
                    pages[line[0].page].append((words[0][0], end_of(words[-1])))
        lines = [row for rows in pages.values() for row in rows]
        seen = Counter(lines)
        dealt = defaultdict(list)
        for _ in range(SHUFFLES):
            counts = Counter()
            for rows in pages.values():
                ends = rng.sample([end for _, end in rows], len(rows))
                counts.update((first, end) for (first, _), end in zip(rows, ends))
            for first in ROWS:
                for end in COLUMNS:
                    dealt[first, end].append(counts[first, end])
        print(f"\n########## {name}: {len(lines)} lines on {len(pages)} pages; cell = seen / mean of deals inside pages (deals >= seen, deals <= seen), * when either is under 25 of {SHUFFLES}")
        print("       " + "".join(f"{'-' + end:>24}" for end in COLUMNS))
        for first in ROWS:
            cells = []
            for end in COLUMNS:
                deals = dealt[first, end]
                mean = sum(deals) / SHUFFLES
                if mean < FLOOR:
                    cells.append(f"{'.':>24}")
                    continue

                above = sum(deal >= seen[first, end] for deal in deals)
                below = sum(deal <= seen[first, end] for deal in deals)
                flag = "*" if min(above, below) < 25 else " "
                cells.append(f"{seen[first, end]:5}/{mean:5.1f} ({above:4},{below:4}){flag}")
            print(f"   {first:3} " + "".join(cells))


def end_of(word: Word) -> str:
    if word[-1] in ("m", "g"):
        return "M"

    if word[-1] == "y" and len(word) > 1 and word[-2] in ("l", "r"):
        return "Y"

    return word[-1]


if __name__ == "__main__":
    main()
