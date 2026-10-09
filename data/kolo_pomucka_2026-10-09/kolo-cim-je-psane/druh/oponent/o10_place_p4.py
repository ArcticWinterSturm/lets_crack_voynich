"""
Is "the words of the wheel of f57v have the shape of a last word" more than "they are as the text of hand 4"?

Question   The finder's reader of the place of a word in a piece of writing (inside, first, last) is learned in
           the paragraphs of hand 1 and of hands 2 and 3. The rings of the wheel are told as paragraphs of
           hand 4 when that class is offered (o7_other_paragraphs.py). What does the reader of the place tell
           of running paragraph text of hand 4, where most words stand inside lines? If it tells "last" or
           "first", the place told of the wheel is the hand, not the place.
Measure    Her four readers between the three places (learned in hand 1; in hands 2 and 3), on consecutive
           pieces of 65 rows of P4, and for comparison of P5 (a hand not learned either), C4, R4, L4: the
           place told. And the share of those pieces that lie as far towards the place told of the wheel
           as the wheel, against "inside".
Known      Consecutive pieces of the paragraphs of hands 1, 2, 3 taken whole (words of every place, most of
answer     them inside): the reader must tell "inside".
Null       None of its own.
Merged     Nothing in the units (wheel_kind.py).
Prediction None written before; added after o7_other_paragraphs.py came out.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o10_place_p4.py > <this folder>/o10_place_p4_run.txt
"""

from __future__ import annotations

import opp
import numpy as np
import wheel_kind as wk
from collections import Counter
from f_position import rows_at

SEED = 9102110
PIECES = 300
PLACES = ("inside", "first", "last")
HANDS = {"hand 1": "1", "hands 2 and 3": "23"}
READ = ("P1", "P2", "P3", "P4", "P5", "C4", "R4", "L4")
PARTS = ("wheel", "rings")


def main() -> None:
    rng = np.random.default_rng(SEED)
    parts = opp.parts_of_wheel()
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        for hands in HANDS.values():
            for place in PLACES:
                shelf.add(f"{place} {hands}", rows_at(shelf.book, hands, place))

        print(f"\n\n=== form {form} ===")
        for part in PARTS:
            runs = parts[part]
            size = sum(map(len, runs))
            units = wk.in_form(runs, form)
            for label, hands in HANDS.items():
                sides = {place: (f"{place} {hands}",) for place in PLACES}
                wheel = shelf.units_read(part, units, sides)
                pieces = {name: [shelf.rows_read(name, int(start), size, sides) for start in shelf.streams[name].starts(size, PIECES, rng)] for name in READ}
                print(f"\n--- the {part} ({size} written words), the place learned in {label}, form {form} ---")
                for reader in wk.READERS:
                    told = wheel.told(reader)
                    ahead = wheel.ahead(reader, told, "inside") if told != "inside" else float("nan")
                    cells = []
                    for name, found in pieces.items():
                        seen = Counter(piece.told(reader) for piece in found)
                        far = opp.share([piece.ahead(reader, told, "inside") >= ahead for piece in found]) if told != "inside" else float("nan")
                        cells.append(f"{name} " + "/".join(f"{seen[place] / len(found):.0%}" for place in PLACES) + f" ({far:.1%})")
                    print(f"    reader {reader:<11}: the {part} is told {told}, ahead of inside by {ahead:.3f}; consecutive pieces told inside/first/last (and the share as far from inside towards {told} as the {part}): " + "; ".join(cells))


if __name__ == "__main__":
    main()
