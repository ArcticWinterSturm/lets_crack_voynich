"""
What a unit of writing begins with, by the kind of unit: share of the first glyphs that are o (place 1 of the
row of the wheel, 8 places from the middle of the quarter), d or y (places 3 and 15, 6 from the middle), k or t
(7 and 11, 2 from the middle), p or f (place 9, the middle), and s (not on the row). Words inside lines are the
comparison. Raw EVA; f57v left out. Run from data/ with PYTHONPATH=../scripts.
"""

import corpus
import label_pages
from collections import Counter

GROUPS = {"o": "o (8)", "d": "d y (6)", "y": "d y (6)", "k": "k t (2)", "t": "k t (2)", "p": "p f (0)", "f": "p f (0)", "s": "s (-)", "q": "q", "ch": "ch sh", "sh": "ch sh"}
ORDER = ["o (8)", "d y (6)", "k t (2)", "p f (0)", "s (-)", "q", "ch sh", "other"]
counts = {}


def add(kind, glyph):
    counts.setdefault(kind, Counter())[GROUPS.get(glyph, "other")] += 1


for name, page in label_pages.read().items():
    if name == "f57v":
        continue
    for line in page.lines:
        if not line.words:
            continue
        kind = {"L": "label", "C": "ring of text", "R": "ray"}.get(line.kind[0])
        if kind:
            add(kind, line.words[0][0])
for paragraph in corpus.paragraph_tokens():
    if not paragraph[0][0].opens:
        continue
    for number, line in enumerate(paragraph):
        for index, token in enumerate(line):
            glyph = corpus.first_glyph(token.written)
            add("paragraph" if number == 0 and index == 0 else "line of a paragraph" if index == 0 else "word inside a line", glyph)
print(f"{'unit':<22} {'n':>6}  " + "  ".join(f"{g:>8}" for g in ORDER))
for kind in ("word inside a line", "label", "ring of text", "ray", "line of a paragraph", "paragraph"):
    c = counts[kind]
    n = sum(c.values())
    print(f"{kind:<22} {n:>6}  " + "  ".join(f"{c[g] / n:>8.2f}" for g in ORDER))
