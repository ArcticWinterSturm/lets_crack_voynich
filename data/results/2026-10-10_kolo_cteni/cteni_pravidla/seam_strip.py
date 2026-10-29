"""
One definite form of "rewrite rule applied before the lookup": the mark groups read as joins of two words.
When the last sign of the word before and the first sign of this word stand together in a mark group of
rings 1 or 3 (either order), the first sign of this word is taken off as put there by the rule; then the
word is read sign by sign from ring 4 to the row (first copy), at the turn of the block.
q is dropped before the test; the first word of a line has no word before it.

Usage (from data/): seam_strip.py <folder of this script>
"""

import sys

sys.path.insert(0, sys.argv[1])
import wheel
from read_lines import read_a

GROUPS = [{"o", "d"}, {"l", "o"}, {"y", "f"}, {"s", "y"}, {"v", "o"}, {"v", "s"}, {"a", "r"}, {"l", "m"}, {"f", "o"}, {"v", "r"}, {"o", "k"}, {"d", "o"}, {"o", "l"}]


def edge(word: str, last: bool) -> str:
    cut = [g for g in wheel.cut(word) if g != "q"]
    piece = cut[-1] if last else cut[0]
    if piece[0] == "a" and len(piece) > 1:
        return piece[-1] if last else "a"
    return "f" if piece == "p" else piece


taken = total = 0
for column, sign, locus, words in wheel.leaf_lines():
    if column not in wheel.BLOCK_TURN:
        continue
    turn = wheel.BLOCK_TURN[column]
    out = []
    shown = []
    for n, word in enumerate(words):
        bare = word.lstrip("q")
        total += 1
        if n and {edge(words[n - 1], True), edge(word, False)} in GROUPS and len(wheel.cut(bare)) > 1:
            first = wheel.cut(bare)[0]
            bare = bare[len(first):]
            taken += 1
            shown.append(f"{word}>{bare}")
        else:
            shown.append(word)
        out.append(".".join(read_a(bare, turn, "first")))
    print(f"{locus} {sign:4s} " + " ".join(shown))
    print("          " + "   ".join(out))
print(f"first sign taken off in {taken} of {total} words")
