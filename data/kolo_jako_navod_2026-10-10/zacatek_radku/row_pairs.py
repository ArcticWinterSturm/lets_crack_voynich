"""
Neighbours in the row of seventeen as pairs of the text: for every two written signs of the row that stand next
to each other (odd place then even place, and even place then odd place), how many times more often than by the
shares of both the pair stands in the text as (a) the frame of a word: first glyph and last glyph, (b) a seam:
last glyph of a word and first glyph of the next, (c) side by side inside a word.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import corpus
from lines import GLYPHS
from collections import Counter

ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "p", "169", "t", "r?", "170", "171", "y", "c", "172"]
WRITTEN = {"o", "l", "d", "r", "k", "m", "p", "t", "y"}


def lift(pairs: Counter, a: str, b: str) -> str:
    total = sum(pairs.values())
    left = sum(v for (x, _), v in pairs.items() if x == a)
    right = sum(v for (_, y), v in pairs.items() if y == b)
    if not left or not right:
        return "   -  "
    return f"{pairs[a, b] * total / (left * right):5.2f}x ({pairs[a, b]})"


def main() -> None:
    text = corpus.paragraphs(("noise",))
    merge = {"f": "p"}
    lines = [[[merge.get(g, g) for g in word] for word in line if len(word) > 1] for paragraph in text for line in paragraph]
    words = [w for line in lines for w in line]
    frame = Counter((w[0], w[-1]) for w in words)
    seam = Counter((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]))
    inside = Counter((a, b) for w in words for a, b in zip(w, w[1:]))
    print("pair         frame first..last      seam -a b-          inside ab")
    for step, name in ((1, "next place"), (2, "every other place")):
        print(name)
        for i in range(17):
            a, b = ROW[i], ROW[(i + step) % 17]
            if a in WRITTEN and b in WRITTEN:
                print(f"  {i + 1:>2} {a} > {(i + step) % 17 + 1:>2} {b}:  {lift(frame, a, b):<18} {lift(seam, a, b):<18} {lift(inside, a, b)}")


main()
