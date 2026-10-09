"""
The wheel of f57v is read without its items of one glyph; the pieces of the book keep their words of one glyph.
Does that alone make the wheel look unlike a class of the book?

Question   In our reading the items of one glyph of rings 1, 3 and 4 are marks, not words, and the finder leaves
           them out (also when she reads the wheel as the transliteration divides it: "of two glyphs and
           more"). Her pieces of the book are rows as written, words of one glyph among them. The two are
           not read alike.
Measure    (1) The share of the rows of every class whose written word is one glyph.
           (2) Her four readers among the seven classes, each class once whole (hers) and once made of its
           rows of two glyphs and more: the class told of the wheel and, for every other class, the share
           of its consecutive pieces of 65 rows that lie as far towards the told class as the wheel.
Known      The kind of the pieces told right (mean over the classes), whole and without the words of one
answer     glyph: the reader must not get worse.
Null       None of its own; the check is whether the shares move.
Merged     Nothing.
Prediction In the notes (oponent/poznamky.txt, O10), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o6_single.py > <this folder>/o6_single_run.txt
"""

from __future__ import annotations

import opp
import numpy as np
import wheel_kind as wk

SEED = 9102106
PIECES = 300
FORMS = ("written", "standing", "bucket")
LONG = "x"


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()["wheel"]
    size = sum(map(len, runs))
    written = wk.book("written")
    long = np.array([len(units) == 1 and len(units[0]) > 1 for units in written.units])
    one = np.array([len(units) == 1 and len(units[0]) == 1 for units in written.units])
    print("(1) rows of a class whose written word is one glyph: " + ", ".join(f"{name} {np.mean([one[at] for at, row in enumerate(written.rows) if wk.class_of(row) == name]):.1%}" for name in wk.CLASSES))
    print("(2) the wheel among the seven classes, every class whole / without its words of one glyph")
    for form in FORMS:
        shelf = wk.Shelf(form)
        for name in wk.TRAINED:
            shelf.add(name + LONG, np.array([at for at in shelf.streams[name].rows if long[at]]))

        print(f"\n=== form {form} ===")
        for label, sides, pools in (("whole", wk.SEVEN, {name: name for name in wk.TRAINED}), ("without words of one glyph", {name: (name + LONG,) for name in wk.TRAINED}, {name + LONG: name for name in wk.TRAINED})):
            wheel = shelf.units_read("wheel", wk.in_form(runs, form), sides)
            pieces = {true: [shelf.rows_read(name, int(start), size, sides) for start in shelf.streams[name].starts(size, PIECES, rng)] for name, true in pools.items()}
            print(f"  {label}: kind told right, mean over the classes: " + ", ".join(f"{reader} {np.mean([opp.share([wk.kind_of(piece.told(reader)) == wk.kind_of(true) for piece in found]) for true, found in pieces.items()]):.0%}" for reader in wk.READERS))
            for reader in wk.READERS:
                told = wheel.told(reader)
                tests = [f"{other} {wheel.ahead(reader, told, other):.3f} ({opp.share([piece.ahead(reader, told, other) >= wheel.ahead(reader, told, other) for piece in pieces[other]]):.1%})" for other in wk.TRAINED if other != told]
                print(f"    reader {reader:<11}: told {told}, lead {wheel.lead(reader):.3f}; ahead of (pieces this far or farther): " + ", ".join(tests))


if __name__ == "__main__":
    main()
