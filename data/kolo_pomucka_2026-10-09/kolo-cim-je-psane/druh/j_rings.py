"""
The three rings of words of the wheel of f57v read together, without the centre and the word outside.

Question  The whole wheel is told as labels of hand 4 (c_kind.py), its rings one by one as circles and rays,
          its centre as labels. Is "labels" for the whole only the centre? What are the words of rings 1, 3
          and 4 together (55 written words) told as?
Measure   The four readers of c_kind.py among the seven classes, in the five forms of the corpus: the class
          told, its lead, and for every other class how far it lies behind and the share of its true
          pieces of 55 written words that lie this far towards the told class or farther (under LOW: shut
          out). The three measures of b_not_words.py beside them.
Control   The true pieces of 55 written words of the seven classes, read with their pages left out; how
          often the kind is told right (mean over the classes).
Null      Pieces mixed of rows of all seven classes: the share that reach the lead of the rings.
Merged    Nothing.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/j_rings.py > <this folder>/j_rings_run.txt
"""

from __future__ import annotations

import c_kind
import numpy as np
import wheel_kind as wk
import b_not_words as nw

SEED = 9102034
LOW = 0.025
RINGS = ("ring 1", "ring 3", "ring 4")


def main() -> None:
    rng = np.random.default_rng(SEED)
    wheel = wk.wheel_runs()
    runs = [run for place in RINGS for run in wheel[place]]
    size = sum(map(len, runs))
    print(f"the rings together: {size} written words")
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        known = [piece for name in wk.TRAINED for piece in c_kind.pieces_of(shelf, name, size, rng)]
        mixed = c_kind.mixed_pieces(shelf, size, rng)
        rings = shelf.units_read("rings", wk.in_form(runs, form), wk.SEVEN)
        measured = nw.measured(rings)
        print(f"\n=== form {form}: {rings.units} units; kind told right on the true pieces, mean over the classes: " + ", ".join(f"{reader} {c_kind.right(known, reader, 'kind'):.0%}" for reader in wk.READERS))
        print("  " + "; ".join(f"{measure} {value:.3f} (true pieces at or under it: " + ", ".join(f"{name} {np.mean([nw.measured(piece)[measure] <= value for piece in known if piece.true == name]):.0%}" for name in wk.TRAINED) + ")" for measure, value in measured.items()))
        for reader in wk.READERS:
            told, lead = rings.told(reader), rings.lead(reader)
            tests = []
            for other in sorted((name for name in wk.TRAINED if name != told), key=lambda name: rings.ahead(reader, told, name)):
                ahead = rings.ahead(reader, told, other)
                tests.append(f"{other} {ahead:.3f} ({np.mean([piece.ahead(reader, told, other) >= ahead for piece in known if piece.true == other]):.1%})")
            print(f"  reader {reader:<11}: told {told}, lead {lead:.3f} bits a unit, mixed pieces reach it in {np.mean([piece.lead(reader) >= lead for piece in mixed]):.0%}; ahead of (true pieces this far or farther): " + ", ".join(tests))


if __name__ == "__main__":
    main()
