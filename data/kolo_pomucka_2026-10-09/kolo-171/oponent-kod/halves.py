"""
The hypothesis of trial 7 (the sign before a line says the quarter, through 171) against trial 9 of the same
page (f stands on the wheel only in the half of quarters 1 and 2, p only in the half of quarters 3 and 4).

For every line of f66r whose sign stands under 171: the quarter or quarters the sign says, the half that
follows, and the f and p the line writes (f and cfh against p and cph; the first glyph of a paragraph is left
out, it is p or t in all five). A line fits when all its f and p are of the half its sign says.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/halves.py
"""

from __future__ import annotations

import kolo
import f66r_figure as leaf_figure
import f66r_line_decoding as decoding

NUMBER = "171"
OF_F = ("f", "cfh")
OF_P = ("p", "cph")


def main() -> None:
    wheel = kolo.drawn_wheel()
    quarters = kolo.quarters_under(kolo.places_of(wheel, NUMBER), kolo.single_signs(wheel), kolo.either_middle)
    ends = leaf_figure.paragraph_ends()
    starts_paragraph = True
    fits = told = 0
    for block in decoding.blocks_of_leaf():
        for line in block.lines:
            if not line.locus:
                continue

            glyphs = [glyph for word in line.written for glyph in word]
            if starts_paragraph:
                glyphs = glyphs[1:]
            starts_paragraph = line.locus in ends
            with_f = sum(glyph in OF_F for glyph in glyphs)
            with_p = sum(glyph in OF_P for glyph in glyphs)
            said = sorted(quarters.get(line.sign, ()))
            halves = sorted({"f" if quarter <= 2 else "p" for quarter in said})
            verdict = ""
            if said and with_f + with_p:
                told += 1
                fitting = (halves == ["f"] and not with_p) or (halves == ["p"] and not with_f) or len(halves) == 2
                fits += fitting
                verdict = "fits" if fitting else "does not fit"
            print(f"{line.locus:<8} {block.word:<7} sign {line.sign:<4} quarters {''.join(str(quarter) for quarter in said) or '-':<3} half {'/'.join(halves) or '-':<4} writes f {with_f} p {with_p}   {verdict}")
    print(f"\nlines whose sign stands under 171 and that write f or p: {told}; of them fit the half of the sign: {fits}")


if __name__ == "__main__":
    main()
