"""
Does the glyph a line starts with go with a closing form at the end of the same line, inside one page?

Counted  for every first glyph: the lines starting with it, how many of them end in M (last word ends in m or
         g) and in Y (ly, ry); beside it the same count with the closing forms of every page dealt anew among
         the lines of that page SHUFFLES times (mean, deals with at least the count, deals with at most it).
         The same for the sign the corpus takes off the first word (column letter).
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
FLOOR = 25

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(57)
    for hands, name in (("1", "hand 1"), ("2", "hand 2"), ("3", "hand 3"), ("23", "hands 2 3"), (None, "all hands")):
        pages = defaultdict(list)
        for paragraph in corpus.paragraph_tokens(hands=hands):
            for line in paragraph[1:-1]:
                words = [word for token in line for word in corpus.words_of(token, ("unreadable",))]
                if len(words) >= MIN_WORDS:
                    pages[line[0].page].append((words[0][0], line[0].letter, kind_of(words[-1])))
        lines = [row for rows in pages.values() for row in rows]
        print(f"\n########## {name}: {len(lines)} lines on {len(pages)} pages")
        for label, pick in (("first glyph", 0), ("sign taken off by the corpus", 1)):
            marks = [mark for mark, times in Counter(row[pick] for row in lines).most_common() if times >= FLOOR]
            dealt = {(mark, kind): [] for mark in marks for kind in "MY"}
            for _ in range(SHUFFLES):
                counts = Counter()
                for rows in pages.values():
                    kinds = rng.sample([row[2] for row in rows], len(rows))
                    for row, kind in zip(rows, kinds):
                        counts[row[pick], kind] += 1
                for key in dealt:
                    dealt[key].append(counts[key])
            print(f"   {label}: lines | M: seen, mean of {SHUFFLES} deals inside pages, deals >= seen, deals <= seen | Y the same")
            for mark in marks:
                cells = []
                for kind in "MY":
                    seen = sum(row[pick] == mark and row[2] == kind for row in lines)
                    deals = dealt[mark, kind]
                    cells.append(f"{kind} {seen:4} | {sum(deals) / SHUFFLES:6.1f} | {sum(deal >= seen for deal in deals):4} | {sum(deal <= seen for deal in deals):4}")
                print(f"     {mark:5} {sum(row[pick] == mark for row in lines):5}   " + "    ".join(cells))


def kind_of(word: Word) -> str:
    if word[-1] in ("m", "g"):
        return "M"

    if word[-1] == "y" and len(word) > 1 and word[-2] in ("l", "r"):
        return "Y"

    return "o"


if __name__ == "__main__":
    main()
