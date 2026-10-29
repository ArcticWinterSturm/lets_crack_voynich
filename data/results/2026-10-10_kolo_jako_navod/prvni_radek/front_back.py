"""
The letters of the row of the wheel by their place in the words of the text: share of the occurrences that are
the first glyph of a word, the last glyph, or (for tall signs) the first glyph behind a start o/qo/y/d/s.
Text of paragraphs, raw EVA, words of two glyphs and more. Run from data/ with PYTHONPATH=../scripts.
"""

import corpus
from lines import GLYPHS
from collections import Counter

ROW = [(1, "o"), (2, "l"), (3, "d"), (4, "r"), (6, "x"), (7, "k"), (8, "m"), (9, "f"), (9, "p"), (11, "t"), (15, "y"), (0, "s"), (0, "n"), (0, "q"), (0, "a"), (0, "e")]
first, last, anywhere, lead = Counter(), Counter(), Counter(), Counter()
for token in corpus.tokens():
    if token.kind != "P":
        continue
    word = GLYPHS.findall(token.written)
    if len(word) < 2:
        continue
    anywhere.update(word)
    first[word[0]] += 1
    last[word[-1]] += 1
    for i, g in enumerate(word):
        if i and "".join(word[:i]) in ("o", "qo", "y", "d", "s", "q"):
            lead[g] += 1
print("place sign   all   first  last   first or right behind a start (o qo y d s q)")
for place, g in ROW:
    n = anywhere[g]
    print(f"{place or '-':>5} {g:>4} {n:>6}  {first[g] / n:.2f}   {last[g] / n:.2f}   {(first[g] + lead[g]) / n:.2f}")
