"""
Where does q come from: words whose first tall sign (k, p; t and f merged into them) comes early, and what stands
before that tall sign, by the last glyph of the word before. Also the first word of a line, and the row of -m.

Counted in the bucket form with free variants merged, as the model table; hands given on the command line.
Run: python3 q_table.py 123
"""

from __future__ import annotations

import sys
from collections import Counter

import seamlib as s

TALL = {"k", "p", "ckh", "cph"}
HANDS = sys.argv[1] if len(sys.argv) > 1 else "123"


def before_tall(word: tuple[str, ...]) -> str | None:
    """
    What stands before the first tall sign of the word, when that is at most two glyphs of o q y d s l r; else None.
    """
    for place, glyph in enumerate(word[:3]):
        if glyph in ("k", "p"):
            head = word[:place]
            return "".join(head) or "nic" if all(g in "oqydslr" for g in head) else None
    return None


def main() -> None:
    lines = s.text_lines()
    table: dict[str, Counter] = {}
    first_of_line, first_of_paragraph = Counter(), Counter()
    after_m_words = Counter()
    for line in lines:
        if line["hand"] not in HANDS:
            continue
        words = [tuple(word) for word in line["bucket"]]
        if words and len(words[0]) > 1:
            head = before_tall(words[0])
            if head is not None:
                (first_of_paragraph if line["line_in_paragraph"] == 0 else first_of_line)[head] += 1
        for before, word in zip(words, words[1:]):
            if len(before) < 2 or len(word) < 2:
                continue
            head = before_tall(word)
            if head is None:
                continue
            table.setdefault(before[-1], Counter())[head] += 1
            if before[-1] == "m":
                after_m_words["".join(before) + " " + "".join(word)] += 1

    heads = [name for name, _ in sum(table.values(), Counter()).most_common(12)]
    print(f"hands {HANDS}: the word with an early tall sign, what stands before the tall sign, by the end of the word before (share in %, n)")
    print("  after   " + "".join(f"{head:>6}" for head in heads) + "      n")
    for last, found in sorted(table.items(), key=lambda item: -sum(item[1].values())):
        total = sum(found.values())
        if total < 20:
            continue
        print(f"  -{last:6} " + "".join(f"{100 * found[head] / total:6.0f}" for head in heads) + f"  {total:5}")
    for name, found in (("first word of a line (not of a paragraph)", first_of_line), ("first word of a paragraph", first_of_paragraph)):
        total = sum(found.values())
        print(f"  {name}: " + "".join(f"{head} {100 * found[head] / total:.0f}%  " for head, _ in found.most_common(9)) + f" n {total}")
    print("  after -m, the pairs:", after_m_words.most_common(40))


if __name__ == "__main__":
    main()
