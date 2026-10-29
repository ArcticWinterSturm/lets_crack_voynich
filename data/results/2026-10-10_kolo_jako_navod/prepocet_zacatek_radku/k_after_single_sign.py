"""
Hypothesis 0 on other material: a word that stands after a single sign written apart against a word that
stands after a word, in the circular texts of other pages (loci C), in the texts along rays (R) and in the
text of paragraphs, by hand. Counted: how many of them begin with d y s t p. On the wheel it is 4 of 18 after
a written mark and 16 of 31 after a word.

A single sign is a token of one glyph; a word a token of two glyphs and more without a rare or unreadable
glyph. The first word of a locus is left out.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python k_after_single_sign.py
"""

from __future__ import annotations

import corpus
import common
from collections import Counter
from collections import defaultdict

FIVE = ("d", "y", "s", "t", "p")


def main() -> None:
    loci = defaultdict(list)
    for row in corpus.tokens():
        if row.page != "f57v":
            loci[(row.kind, row.hand, row.page, row.locus)].append(row)
    table = defaultdict(lambda: [0, 0, 0, 0])
    signs = defaultdict(Counter)
    for (kind, hand, _, _), rows in loci.items():
        for before, row in zip(rows, rows[1:]):
            word = common.glyphs(row.written)
            if len(word) < 2 or row.noise != "-":
                continue

            single = len(common.glyphs(before.written)) == 1
            for key in ((kind, "all"), (kind, hand)):
                found = table[key]
                found[0 if single else 2] += word[0] in FIVE
                found[1 if single else 3] += 1
            if single:
                signs[kind][before.written] += 1
    for (kind, hand), (a, b, c, d) in sorted(table.items()):
        if b >= 8:
            print(f"loci {kind}, hand {hand}: after a single sign {a} of {b} ({a / b:.0%}) begin with d y s t p; after a word {c} of {d} ({c / d:.0%})")
    for kind, found in signs.items():
        print(f"single signs before a word in loci {kind}: " + ", ".join(f"{sign} {count}" for sign, count in found.most_common(14)))


if __name__ == "__main__":
    main()
