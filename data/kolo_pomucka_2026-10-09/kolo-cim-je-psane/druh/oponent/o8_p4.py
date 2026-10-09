"""
The rings of the wheel of f57v are told as paragraphs of hand 4 when that class is offered (o7_other_paragraphs.py).
How much does "told P4" say, and do the plain rates say the same?

Question   Among nine classes (the finder's seven and the paragraphs of hands 4 and 5) the 55 written words of
           rings 1, 3 and 4 are told P4 by most readers and forms. P4 is small (544 rows on 10 pages with
           circles) and its own pieces are told P4 seldom. (1) Of the pieces of the book told P4, how many are
           P4, how many are paragraphs of any hand, how many are of hand 4 in any kind of locus? (2) A second
           way without a reader: the plain rates of o1_rarity.py for the rings and the whole wheel against
           the ranges of P4 and P5 beside P1, L4, C4, R4.
Measure    (1) Her four readers among the nine classes on consecutive pieces of 55 and of 65 rows of every
           class, every class weighing the same: the share of the pieces told P4 that are P4, of the kind
           paragraph, of hand 4; and the same for the pieces told L4 and C4, for comparison.
           (2) o1_rarity.told_rates: the part against the range LOW to 1 - LOW of the consecutive and of the
           matched pieces of the six classes.
Known      (1) is itself the known answer of the nine-class reading.
answer
Null       The matched pieces of o1_rarity.py (the same rarity as the part).
Merged     Nothing in the units (wheel_kind.py).
Prediction None written before; added after o7_other_paragraphs.py came out.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o8_p4.py > <this folder>/o8_p4_run.txt
"""

from __future__ import annotations

import opp
import o1_rarity
import numpy as np
import wheel_kind as wk

SEED = 9102108
PIECES = 300
NINE = wk.TRAINED + ("P4", "P5")
RATED = ("P1", "P4", "P5", "L4", "C4", "R4")
TOLD = ("P4", "L4", "C4")
PARTS = ("rings", "wheel")


def main() -> None:
    rng = np.random.default_rng(SEED)
    parts = opp.parts_of_wheel()
    written = wk.book("written")
    rarity = opp.rarity_of_rows(written)
    sides = {name: (name,) for name in NINE}
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        matchers = {name: opp.Matcher(shelf.streams[name].rows, rarity) for name in NINE}
        print(f"\n\n=== form {form} ===")
        for part in PARTS:
            runs = parts[part]
            size = sum(map(len, runs))
            profile = opp.profile_of([word for run in runs for word in run], written)
            wheel = shelf.units_read(part, wk.in_form(runs, form), sides)
            consecutive = {name: [shelf.rows_read(name, int(start), size, sides) for start in shelf.streams[name].starts(size, PIECES, rng)] for name in NINE}
            matched = {name: [opp.read_rows(shelf, name, rows, sides) for rows, _ in matchers[name].pieces(profile, PIECES, rng)] for name in NINE}
            print(f"\n--- the {part}: {size} written words, form {form} ---")
            print("  (1) of the consecutive pieces of the book told a class (every class weighing the same): the share that are of that class / of its kind / of its hand")
            for reader in wk.READERS:
                cells = []
                for told in TOLD:
                    weight = {name: opp.share([piece.told(reader) == told for piece in found]) for name, found in consecutive.items()}
                    whole = sum(weight.values())
                    kind = sum(share for name, share in weight.items() if wk.kind_of(name) == wk.kind_of(told))
                    hand = sum(share for name, share in weight.items() if name[1] == told[1])
                    cells.append(f"told {told}: {weight[told] / whole:.0%} / {kind / whole:.0%} / {hand / whole:.0%}")
                print(f"    reader {reader:<11}: the {part} is told {wheel.told(reader)};  " + ";  ".join(cells))
            print("  (2)")
            o1_rarity.told_rates(part, wheel, {name: consecutive[name] for name in RATED}, {name: matched[name] for name in RATED})


if __name__ == "__main__":
    main()
