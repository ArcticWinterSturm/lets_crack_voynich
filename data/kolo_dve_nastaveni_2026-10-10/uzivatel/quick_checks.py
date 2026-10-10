"""
Two quick checks from trying things by hand.

1. The sign before a line as the 'end of the word before' for the first word of the line: sum of
   log ratios from the seam table of hands 2 and 3 (start of the next word after -y -o -d -s -l -r;
   'air' counts as -r), against the signs dealt anew among the same lines.
2. Do the lines of one block hold the same number of glyphs? Mean absolute difference inside blocks
   against pairs of lines from different blocks.

Run: python3 quick_checks.py
"""

from __future__ import annotations

import math
import random
from common import all_blocks, flat, glyphs, PACK

SEAM = {
    "y": {"-": 0.76, "o": 0.84, "qo": 1.77, "d": 1.17, "y": 0.78, "s": 1.40, "q": 1.66},
    "o": {"-": 1.34, "o": 0.27, "qo": 0.25, "d": 3.39, "y": 0.60, "s": 2.34, "q": 0.01},
    "d": {"-": 1.00, "o": 0.89, "qo": 1.15, "d": 0.52, "y": 2.19, "s": 0.76, "q": 0.83},
    "s": {"-": 1.27, "o": 1.16, "qo": 0.29, "d": 0.49, "y": 1.27, "s": 0.50, "q": 0.01},
    "l": {"-": 1.26, "o": 0.86, "qo": 0.51, "d": 1.17, "y": 0.72, "s": 0.99, "q": 0.75},
    "r": {"-": 1.27, "o": 1.24, "qo": 0.28, "d": 0.33, "y": 1.19, "s": 0.36, "q": 0.26},
}
AS_END = {"y": "y", "o": "o", "d": "d", "s": "s", "l": "l", "r": "r", "air": "r"}


def start_class(word: str) -> str:
    for start in ("qo", "o", "d", "y", "s", "q"):
        if word.startswith(start) and len(glyphs(word[len(start):])) >= 2 and not (start == "s" and word.startswith("sh")):
            return start
    return "-"


def seam_check() -> None:
    lines = [(line["sign"], line["words"][0]) for block in PACK["leaf_project"] for line in block["lines"] if line["words"]]
    usable = [(AS_END[sign], start_class(word), word) for sign, word in lines if sign in AS_END]
    real = sum(math.log(SEAM[end][start]) for end, start, _ in usable)
    print(f"1. seam: {len(usable)} lines with a sign that can end a word; sum of log ratios {real:.2f}")
    for end, start, word in usable:
        print(f"     -{end} then {word} (start {start}): {SEAM[end][start]}")
    rng = random.Random(5)
    ends = [end for end, _, _ in usable]
    beaten = 0
    draws = 5000
    for _ in range(draws):
        rng.shuffle(ends)
        beaten += sum(math.log(SEAM[end][start]) for end, (_, start, _) in zip(ends, usable)) >= real - 1e-9
    print(f"   signs dealt anew among these lines: share at least as high {beaten / draws:.3f}")


def length_check() -> None:
    blocks = all_blocks()
    counts = [(block["word"], [sum(len(glyphs(word)) for word in flat(line)) for line in block["lines"]], [len(flat(line)) for line in block["lines"]]) for block in blocks]
    for word, glyph_counts, word_counts in counts:
        print(f"     {word:7s} glyphs {glyph_counts} words {word_counts}")
    full = [(word, glyphs_of, words_of) for word, per_line, per_words in counts for glyphs_of, words_of in zip(per_line, per_words) if words_of >= 7]
    inside = [abs(one[1] - other[1]) for at, one in enumerate(full) for other in full[at + 1:] if one[0] == other[0]]
    outside = [abs(one[1] - other[1]) for at, one in enumerate(full) for other in full[at + 1:] if one[0] != other[0]]
    print(f"2. glyph counts of full lines (7 words and more): mean |difference| inside a block {sum(inside) / len(inside):.2f} ({len(inside)} pairs), between blocks {sum(outside) / len(outside):.2f} ({len(outside)} pairs)")
    inside_words = [abs(one[2] - other[2]) for at, one in enumerate(full) for other in full[at + 1:] if one[0] == other[0]]
    outside_words = [abs(one[2] - other[2]) for at, one in enumerate(full) for other in full[at + 1:] if one[0] != other[0]]
    print(f"   word counts: mean |difference| inside a block {sum(inside_words) / len(inside_words):.2f}, between blocks {sum(outside_words) / len(outside_words):.2f}; equal counts inside {sum(value == 0 for value in inside_words)} of {len(inside_words)}, between {sum(value == 0 for value in outside_words)} of {len(outside_words)}")
    rng = random.Random(6)
    labels = [word for word, _, _ in full]
    real = sum(inside) / len(inside)
    real_words = sum(inside_words) / len(inside_words)
    beaten = beaten_words = 0
    draws = 5000
    for _ in range(draws):
        mixed = labels[:]
        rng.shuffle(mixed)
        dealt = [abs(full[one][1] - full[other][1]) for one in range(len(full)) for other in range(one + 1, len(full)) if mixed[one] == mixed[other]]
        dealt_words = [abs(full[one][2] - full[other][2]) for one in range(len(full)) for other in range(one + 1, len(full)) if mixed[one] == mixed[other]]
        beaten += sum(dealt) / len(dealt) <= real + 1e-9
        beaten_words += sum(dealt_words) / len(dealt_words) <= real_words + 1e-9
    print(f"   block labels dealt anew among the full lines: share with glyph counts at least as close {beaten / draws:.3f}, with word counts at least as close {beaten_words / draws:.3f}")


if __name__ == "__main__":
    seam_check()
    length_check()
