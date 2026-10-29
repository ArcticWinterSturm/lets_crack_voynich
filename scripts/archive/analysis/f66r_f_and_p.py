"""
Where f and p stand in the text of f66r (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 9; RemoteFox, 9. 10. 2026: "f and p ... maybe the quarters can
be told from the text by how they alternate").

The row of the wheel of f57v has f at its ninth place in two quarters and p in the other two. Printed here,
paragraph by paragraph and line by line, is every word of the leaf that has f or p (cfh counts as f, cph as
p). The first word of a paragraph is marked: its first glyph is p or t in all five.

Nothing is measured.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_f_and_p.py > f66r_f_and_p_run.txt
"""

from __future__ import annotations

import f66r_figure as leaf
from lines import GLYPHS

HOOKED = {"f": "f", "cfh": "f", "p": "p", "cph": "p"}
FIRST = " (first word of the paragraph)"


def main() -> None:
    ends = leaf.paragraph_ends()
    paragraph, opens = 1, True
    for locus, words in leaf.read_lines():
        told = []
        for place, word in enumerate(words):
            kinds = [HOOKED[glyph] for glyph in GLYPHS.findall(word.replace(",", "")) if glyph in HOOKED]
            if kinds:
                told.append(f"{''.join(kinds)}:{word}" + (FIRST if opens and place == 0 else ""))

        print(f"paragraph {paragraph}  {locus:<8} {'  '.join(told) or '-'}")
        opens = locus in ends
        paragraph += opens


if __name__ == "__main__":
    main()
