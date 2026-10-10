"""
Across the end of a paragraph: last glyph of the paragraph before (row) x the glyph that opens the next
paragraph on the same page (column). And inside paragraphs: last glyph of a line x first glyph of the line
below, only for the tall signs. Raw EVA. Run from data/ with PYTHONPATH=../scripts.
"""

import corpus
from lines import GLYPHS
from collections import Counter, defaultdict

paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
table = defaultdict(Counter)
for a, b in zip(paragraphs, paragraphs[1:]):
    if a[0][0].page != b[0][0].page:
        continue
    end = GLYPHS.findall(a[-1][-1].written)[-1]
    start = GLYPHS.match(b[0][0].written).group()
    table[end][start if start in "ptkf" else "other"] += 1
    table["all"][start if start in "ptkf" else "other"] += 1
print("last glyph of the paragraph before -> opening sign of the next (same page)")
print("  end     n     p     t     k     f  other   share p")
for end, c in sorted(table.items(), key=lambda item: -sum(item[1].values())):
    n = sum(c.values())
    if n >= 8:
        print(f"  {end:>4} {n:>5} " + " ".join(f"{c[g]:>5}" for g in ("p", "t", "k", "f", "other")) + f"    {c['p'] / n:.2f}")

lines = defaultdict(Counter)
for p in paragraphs:
    for a, b in zip(p, p[1:]):
        end = GLYPHS.findall(a[-1].written)[-1]
        start = GLYPHS.match(b[0].written).group()
        lines[end][start] += 1
        lines["all"][start] += 1
print("\nlast glyph of a line -> first glyph of the line below (inside a paragraph): share of t, p, d, y, s, o, q")
for end, c in sorted(lines.items(), key=lambda item: -sum(item[1].values())):
    n = sum(c.values())
    if n >= 60:
        print(f"  {end:>4} {n:>5} " + " ".join(f"{g} {c[g] / n:.2f}" for g in ("t", "p", "d", "y", "s", "o", "q", "ch", "sh")))
