"""
Is the pair of columns on f66r a glossary: a word explained by, or standing for, the glyph next to it?

The column of 15 words stands left of the column of 34 single glyphs; the places of the words against the glyphs
were read from the scan (docs/pozorovani/cisla.md). Asked, with the words dealt again among their places as the
null:
- does the word end, or begin, with the glyph it stands at, or with the glyph just below it,
- do words standing at the same pair of glyphs resemble each other more than other pairs of words,
- does the word, or a word one glyph away from it, stand in the line of text at its height (the glyphs of lines
  1 to 17 stand one a line; below that 17 glyphs stand at 15 lines),
- how many of the words of the column have a near twin (one glyph changed, added or dropped) in the text of the
  page, against words of the same length drawn from the rest of hand 5.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glossary_f66r.py
"""

from __future__ import annotations

import random
from lines import GLYPHS
from label_pages import read
from burst_structure import edit_distance

GLYPH = "y o s sh y d o f @169; x air d sh y f f y o d s f c @172; x t o @195; l r t o x p d".split()
WORDS = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()
PLACE = [1, 3, 5, 8, 10, 13, 15, 17, 19, 22, 24, 26, 29, 31, 33]
LINE = {**{i: i for i in range(1, 18)}, 18: 18, 19: 18, 20: 19, 21: 20, 22: 21, 23: 22, 24: 23, 25: 24, 26: 25, 27: 25, 28: 26, 29: 27, 30: 28, 31: 29, 32: 30, 33: 31, 34: 32}
RUNS = 20000


def main() -> None:
    pages = read()
    text = [line.words for line in pages["f66r"].lines if line.kind.startswith("P")]
    words = [tuple(GLYPHS.findall(w)) for w in WORDS]
    print(f"  {len(text)} lines of text; word, glyph at its place, glyph below, line of text at its height:")
    for word, place in zip(WORDS, PLACE):
        print(f"     {word:<8}{GLYPH[place - 1]:<7}{GLYPH[place]:<7}{' '.join(''.join(w) for w in text[LINE[place] - 1])}")
    rng = random.Random(1)
    tests = {
        "word ends with the glyph at its place": lambda order: sum(w[-1] == GLYPH[p - 1] for w, p in zip(order, PLACE)),
        "word ends with that glyph or the one below": lambda order: sum(w[-1] in (GLYPH[p - 1], GLYPH[p]) for w, p in zip(order, PLACE)),
        "word begins with that glyph or the one below": lambda order: sum(w[0] in (GLYPH[p - 1], GLYPH[p]) for w, p in zip(order, PLACE)),
        "word holds the glyph at its place": lambda order: sum(GLYPH[p - 1] in w for w, p in zip(order, PLACE)),
        "likeness of words at the same pair of glyphs": lambda order: same_pair(order),
        "word found in its line of text": lambda order: sum(w in text[LINE[p] - 1] for w, p in zip(order, PLACE)),
        "a word one glyph away found in its line": lambda order: sum(any(edit_distance(w, v) <= 1 for v in text[LINE[p] - 1]) for w, p in zip(order, PLACE)),
        "nearest word of its line (mean distance, lower = closer)": lambda order: -sum(min(edit_distance(w, v) for v in text[LINE[p] - 1]) for w, p in zip(order, PLACE)) / len(order),
    }
    print()
    for name, measure in tests.items():
        real = measure(words)
        mixed = []
        for _ in range(RUNS):
            order = words[:]
            rng.shuffle(order)
            mixed.append(measure(order))
        print(f"     {name:<58}{abs(real):6.2f}   dealt again {abs(sum(mixed) / RUNS):5.2f}   as high in {sum(m >= real for m in mixed)} of {RUNS}")
    page = [w for line in text for w in line]
    twins = sum(any(0 < edit_distance(w, v) <= 1 for v in page) for w in words)
    others = [w for p in pages.values() if p.hand == "5" and p.name != "f66r" for line in p.lines for w in line.words]
    drawn = []
    for _ in range(2000):
        sample = [rng.choice([v for v in others if len(v) == len(w)]) for w in words]
        drawn.append(sum(any(0 < edit_distance(w, v) <= 1 for v in page) for w in sample))
    print(f"\n     words of the column with a near twin in the text of the page: {twins} of {len(words)}; words of the same length from the rest of hand 5: mean {sum(drawn) / len(drawn):.1f}, as few or fewer in {sum(d <= twins for d in drawn)} of {len(drawn)}")
    inside = sum(w in page for w in words)
    print(f"     words of the column that stand in the text of the page as they are: {inside} of {len(words)}")


def same_pair(order: list) -> float:
    pairs = {}
    for word, place in zip(order, PLACE):
        pairs.setdefault((GLYPH[place - 1], GLYPH[place]), []).append(word)
    values = [1 - edit_distance(a, b) / max(len(a), len(b)) for group in pairs.values() for i, a in enumerate(group) for b in group[i + 1 :]]
    return sum(values) / len(values) if values else 0.0


if __name__ == "__main__":
    main()
