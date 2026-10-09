"""
Are the rings of the wheel of f57v told as paragraphs of hand 4 only because that class is small?

Question   Among nine classes the 55 written words of rings 1, 3 and 4 are told P4 (o7_other_paragraphs.py). P4
           has 544 rows, P1 to P3 have over ten thousand each. Naive Bayes with a fixed smoothing gives a
           small class a flatter table, and a flat table may win whatever is unusual (the finder's shuffled
           pieces go to L1, her smallest class). Is P4 still told when every class is as small?
Measure    Her readers among the nine classes, every class cut down to SIZE rows drawn at random from its
           rows (a class with fewer rows keeps all of them); DRAWS draws. The class told of the rings and of
           the whole wheel in every draw, by reader; and where pieces that are no words go: pieces of 55
           consecutive rows of P1, C4 and L4 with the glyphs shuffled inside every word, read among the same
           equal classes (a class that takes those is a class that takes what is unusual).
Known      The same reading on true pieces of 55 consecutive rows of P4, P1, C4 and L4 taken outside the
answer     drawn rows where the class allows (P4, L1, R4 and L4 are read with the piece's rows left in: they
           have too few rows): the share told their class and their kind.
Null       The shuffled pieces.
Merged     Nothing in the units (wheel_kind.py).
Prediction None written before; added to check the opponent's own finding.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o12_equal_size.py > <this folder>/o12_equal_size_run.txt
"""

from __future__ import annotations

import opp
import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102112
SIZE = 283
DRAWS = 30
PIECES = 20
NINE = wk.TRAINED + ("P4", "P5")
PARTS = ("rings", "wheel")
SHOWN = ("all", "shape", "glyph pairs")
CHECKED = ("P4", "P1", "C4", "L4")
SHUFFLED = ("P1", "C4", "L4")


def main() -> None:
    rng = np.random.default_rng(SEED)
    parts = opp.parts_of_wheel()
    print(f"every class cut down to {SIZE} rows drawn at random ({DRAWS} draws); the smallest class, L1, has 283 rows")
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        told = {(part, reader): Counter() for part in PARTS for reader in SHOWN}
        known = {(name, reader): Counter() for name in CHECKED for reader in SHOWN}
        garbage = {reader: Counter() for reader in SHOWN}
        size = sum(map(len, parts["rings"]))
        shape = [len(run) for run in parts["rings"]]
        for draw in range(DRAWS):
            sides = {}
            for name in NINE:
                rows = shelf.streams[name].rows
                shelf.add(f"{name} draw {draw}", np.sort(rng.choice(rows, min(SIZE, len(rows)), replace=False)))
                sides[name] = (f"{name} draw {draw}",)

            for part in PARTS:
                wheel = shelf.units_read(part, wk.in_form(parts[part], form), sides)
                for reader in SHOWN:
                    told[part, reader][wheel.told(reader)] += 1

            for name in CHECKED:
                stream = shelf.streams[name]
                for start in stream.starts(size, PIECES, rng):
                    piece = shelf.rows_read(name, int(start), size, sides)
                    for reader in SHOWN:
                        known[name, reader][piece.told(reader)] += 1

            for name in SHUFFLED:
                stream = shelf.streams[name]
                for start in stream.starts(size, PIECES // 2, rng):
                    rows = [shelf.book.rows[at] for at in stream.rows[start : start + size]]
                    words = [wk.shuffled(wk.glyphs(row.written), rng) for row in rows if "?" not in row.written]
                    piece = shelf.units_read("shuffled", wk.in_form(wk.as_runs(words, shape), form), sides, int(shelf.book.page_of[stream.rows[start]]))
                    for reader in SHOWN:
                        garbage[reader][piece.told(reader)] += 1

        print(f"\n=== form {form} ===")
        for (part, reader), seen in told.items():
            print(f"  the {part:<6} reader {reader:<11}: told " + " ".join(f"{name} {count}/{DRAWS}" for name, count in seen.most_common()))
        for (name, reader), seen in known.items():
            whole = sum(seen.values())
            print(f"  known answer, pieces of {size} rows of {name}, reader {reader:<11}: told " + " ".join(f"{other} {count / whole:.0%}" for other, count in seen.most_common(5)) + f"; of its kind {sum(count for other, count in seen.items() if wk.kind_of(other) == wk.kind_of(name)) / whole:.0%}")
        for reader, seen in garbage.items():
            whole = sum(seen.values())
            print(f"  null, shuffled pieces, reader {reader:<11}: told " + " ".join(f"{other} {count / whole:.0%}" for other, count in seen.most_common()))


if __name__ == "__main__":
    main()
