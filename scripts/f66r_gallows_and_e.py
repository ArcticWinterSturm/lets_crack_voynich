"""
The lines of f66r with only the gallows of every word and the number of e right after it (the chapter "Kolo
je dešifrovací pomůcka" of remotefox_analyza_spojeni_dokumentu.md, trial 11: the quarters of the wheel of
f57v say the same thing four times, each in another form; over 171 ring 1 has okey, otey, okeey and o k).

Printed    Every line with its sign; of every word a letter for each gallows (k, t, p, f; a gallows inside a
           bench as K, T, P, F) and the number of e that follow it at once; a word without a gallows as a
           dot. Beside it the line as written.

Nothing is measured: a sheet to look at. In line 2 the numbers after k run 1 2 0 1 2 0 1 0.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f66r_gallows_and_e.py > f66r_gallows_and_e_run.txt
"""

from __future__ import annotations

import f66r_line_decoding as decoding

GALLOWS = {"k": "k", "t": "t", "p": "p", "f": "f", "ckh": "K", "cth": "T", "cph": "P", "cfh": "F"}
WIDE = 5


def main() -> None:
    lines = [line for block in decoding.blocks_of_leaf() for line in block.lines if line.locus]
    for number, line in enumerate(lines, 1):
        bare = " ".join(f"{stripped(glyphs):<{WIDE}}" for glyphs in line.written)
        print(f"{number:>2} {line.sign:<4} {bare}   | {' '.join(''.join(glyphs) for glyphs in line.written)}")


def stripped(glyphs: tuple[str, ...]) -> str:
    """
    A word as its gallows, each with the number of e right after it; a dot when it has none.
    """
    marks = []
    for at, glyph in enumerate(glyphs):
        if glyph not in GALLOWS:
            continue

        run = 0
        while at + 1 + run < len(glyphs) and glyphs[at + 1 + run] == "e":
            run += 1
        marks.append(f"{GALLOWS[glyph]}{run}")

    return "".join(marks) or "·"


if __name__ == "__main__":
    main()
