"""
The plain rates of the words of the wheel of f57v beside pieces of the book of the same size, class by class.

Question   What, in plain shares of words, makes the wheel like one class of the book and unlike another
           (c_kind.py tells the class by a sum over features; here every share stands by itself)?
Measure    RATES: shares of the units of a piece that begin or end in a given way, hold a bench, a tall
           glyph or e, are long, are one word of the pattern, stand elsewhere in the book; and the share
           of different units among the units of the piece. For every class the median and the range from
           LOW to 1 - LOW over pieces of as many consecutive rows as the part of the wheel has written
           words. A rate of the wheel is in the range of a class when it lies inside that range.
Known      The same count for true pieces: how many rates a piece of class A has in the range of class B,
answer     on average (a piece is not left out of the range of its own class, so the diagonal is the
           ceiling, near (1 - 2 LOW) of the rates). And how often "the class with the most rates in
           range" is the true class or its kind.
Null       The mixed pieces of c_kind.py are not repeated here; the count is a crude third reader beside
           the four of c_kind.py, shown for what it rests on.
Wheel      Its rates, the classes whose range each lies in, and the count for every class.
Merged     Nothing in the units (wheel_kind.py).

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/e_rates.py > <this folder>/e_rates_run.txt
"""

from __future__ import annotations

import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102029
PIECES = 300
LOW = 0.025
SHOWN = ("P1", "P2", "P3", "L1", "L4", "C4", "R4", "L2", "P4", "C2")
RATES = {
    "begins with o": [("first", "o")],
    "begins with q": [("first", "q")],
    "begins with d, s or y": [("first", "d"), ("first", "s"), ("first", "y")],
    "begins with a bench": [("first", "ch"), ("first", "sh")],
    "begins with a tall glyph": [("first", "k"), ("first", "t"), ("first", "p"), ("first", "f"), ("first", "c*h")],
    "holds a bench": [("bench", "ch"), ("bench", "sh"), ("bench", "several")],
    "holds a tall glyph": [("tall", value) for value in wk.TALLS[1:]],
    "holds a tall glyph in a bench": [("tall", "c*h")],
    "holds e": [("e", "1"), ("e", "2"), ("e", "3+")],
    "ends in edy, eedy": [("ending", "edy"), ("ending", "eedy")],
    "ends in ey, eey": [("ending", "ey"), ("ending", "eey")],
    "ends in y, dy": [("ending", "y"), ("ending", "dy")],
    "ends in ain, aiin": [("ending", "ain"), ("ending", "aiin")],
    "ends in ar, or, al, ol": [("ending", "ar"), ("ending", "or"), ("ending", "al"), ("ending", "ol")],
    "ends in am": [("ending", "am")],
    "ends in no ending": [("ending", "+s"), ("ending", "+d"), ("ending", "+o"), ("ending", "+other")],
    "six glyphs and more": [("length", "6"), ("length", "7"), ("length", "8+")],
    "in the pattern": [("fits", "yes")],
    "stands elsewhere": [("elsewhere", "1-5"), ("elsewhere", "6-50"), ("elsewhere", "51+")],
    "stands elsewhere 51 times and more": [("elsewhere", "51+")],
    "stands elsewhere as a label": [("as label", "yes")],
    "stands elsewhere in a circle or ray": [("in circle", "yes")],
    "stands elsewhere in a paragraph": [("in paragraph", "yes")],
}
DIFFERENT = "different units among the units"


def main() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()
    sizes = {part: sum(map(len, runs[part])) for part in wk.PARTS}
    names = list(RATES) + [DIFFERENT]
    summary = []
    for form in wk.FORMS:
        shelf = wk.Shelf(form)
        print(f"\n\n=== form {form} ===")
        for part, size in sizes.items():
            print(f"\n--- size {size} written words (the {part}), form {form} ---")
            pieces = {name: [rates_of_rows(shelf, name, int(start), size) for start in shelf.streams[name].starts(size, PIECES, rng)] for name in SHOWN}
            pieces = {name: np.array(found) for name, found in pieces.items() if found}
            low = {name: np.percentile(found, 100 * LOW, axis=0) for name, found in pieces.items()}
            high = {name: np.percentile(found, 100 * (1 - LOW), axis=0) for name, found in pieces.items()}
            units = wk.in_form(runs[part], form)
            wheel = rates_of(wk.vector_of(units, shelf.book), units)
            print(f"  {'rate':<38}{'the ' + part:>10}   " + "".join(f"{name + ': median (range)':<24}" for name in pieces) + "  * the wheel outside the range")
            for at, rate in enumerate(names):
                cells = "".join(f"{np.median(found[:, at]):>5.2f} ({low[name][at]:.2f}-{high[name][at]:.2f}){'*' if not low[name][at] <= wheel[at] <= high[name][at] else ' ':<7}" for name, found in pieces.items())
                print(f"  {rate:<38}{wheel[at]:>10.2f}   {cells}")
            inside = {name: int(np.sum((low[name] <= wheel) & (wheel <= high[name]))) for name in pieces}
            print(f"  rates of the {part} in the range of a class, of {len(names)}: " + ", ".join(f"{name} {count}" for name, count in inside.items()))
            print("  known answer, rates of a true piece of the class in the row in the range of the class in the column, on average")
            print(f"    {'':<5}" + "".join(f"{name:>6}" for name in pieces))
            told = Counter()
            for true, found in pieces.items():
                counts = {name: np.sum((low[name] <= found) & (found <= high[name]), axis=1) for name in pieces}
                print(f"    {true:<5}" + "".join(f"{counts[name].mean():>6.1f}" for name in pieces))
                if true in wk.TRAINED:
                    learned = np.array([counts[name] for name in wk.TRAINED])
                    best = [wk.TRAINED[at] for at in learned.argmax(axis=0)]
                    told[true, "class"] = np.mean([name == true for name in best])
                    told[true, "kind"] = np.mean([wk.kind_of(name) == wk.kind_of(true) for name in best])
            print("    the learned class with the most rates in range is the true class / of its kind: " + ", ".join(f"{name} {told[name, 'class']:.0%} / {told[name, 'kind']:.0%}" for name in wk.TRAINED))
            summary.append(f"{form:<9}{part:<7} " + ", ".join(f"{name} {count}" for name, count in inside.items()))

    print(f"\n\n=== summary: rates of the wheel in the range of a class, of {len(names)} ===")
    print("\n".join(summary))


def rates_of_rows(shelf: wk.Shelf, name: str, start: int, size: int) -> list[float]:
    stream = shelf.streams[name]
    units = [unit for at in stream.rows[start : start + size] for unit in shelf.book.units[at]]
    return rates_of(stream.vector(start, size), units)


def rates_of(vector: np.ndarray, units: list[wk.Word]) -> list[float]:
    """
    The RATES of a piece from its summed features, and the share of different units among its units.
    """
    count = max(wk.units_in(vector), 1)
    return [sum(vector[wk.column(feature, value)] for feature, value in values) / count for values in RATES.values()] + [len(set(units)) / max(len(units), 1)]


if __name__ == "__main__":
    main()
