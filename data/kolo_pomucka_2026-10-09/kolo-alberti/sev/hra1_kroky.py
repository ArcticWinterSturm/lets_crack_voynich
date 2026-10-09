"""
Play 1, nothing measured: the seam of the text laid on ring 4 and on the row of f57v. For every word end
(y, n as aiin, l, r, s, o, d, m) and every place where it stands, what stands 1 to 4 steps further clockwise
and against the clock. A step is taken three ways: by items of the ring (signs the book does not write
counted, then skipped), and by places of the row (what stands on ring 4 that many places further).

After every item stands how the text takes the pair (last glyph of the end, first glyph of the item):
hand 1 / language B; ++ twice as common as chance, + 1.3 times, = about chance, - 0.7, -- half, ? not said.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sevlib

STEPS = (1, 2, 3, 4)
END_ITEMS = {"y": ("y",), "n": ("aiin",), "l": ("l",), "r": ("r", "ar", "dar", "teodar"), "s": ("s",), "o": ("o",), "d": ("d",), "m": ("m",)}
WORD_ENDS = {"y": ("sheky", "oteeody"), "l": ("otodal",)}


def taken(tables, last: str, item: sevlib.Laid) -> str:
    if not item.written:
        return f"[{item.shown}]"
    return f"{item.shown}({'/'.join(sevlib.mark(table, last, item.first) for table in tables)})"


def main() -> None:
    made = sevlib.wheel()
    inner = sevlib.laid(made, sevlib.INNER)
    row = sevlib.laid(made, sevlib.ROW)
    tables = (sevlib.seam("ruka 1"), sevlib.seam("podoba B"))

    print("# ring 4 on the places of the row (quarter.column)")
    for item in inner:
        print(f"  {item.at:>2} {item.shown:<8} Q{item.quarter} col {(item.start % 17) + 1:5.1f} .. {(item.end % 17) + 1:5.1f}  mid {item.column:5.1f}")
    print()

    print("# A. steps by items of ring 4, every item counted")
    for last, texts in END_ITEMS.items():
        for item in inner:
            if item.text not in texts + WORD_ENDS.get(last, ()):
                continue
            ahead = [inner[(item.at + step) % len(inner)] for step in STEPS]
            back = [inner[(item.at - step) % len(inner)] for step in STEPS]
            print(f"  -{last} {item.said():<16} cw: " + "  ".join(taken(tables, last, found) for found in ahead))
            print(f"     {'':<16} ccw: " + "  ".join(taken(tables, last, found) for found in back))
        print()

    print("# B. steps by items of ring 4, the signs the book does not write skipped")
    kept = [item for item in inner if item.written]
    for last, texts in END_ITEMS.items():
        for at, item in enumerate(kept):
            if item.text not in texts + WORD_ENDS.get(last, ()):
                continue
            ahead = [kept[(at + step) % len(kept)] for step in STEPS]
            back = [kept[(at - step) % len(kept)] for step in STEPS]
            print(f"  -{last} {item.said():<16} cw: " + "  ".join(taken(tables, last, found) for found in ahead))
            print(f"     {'':<16} ccw: " + "  ".join(taken(tables, last, found) for found in back))
        print()

    print("# C. steps by places of the row: what stands on ring 4 so many places further (from the middle of the item)")
    for last, texts in END_ITEMS.items():
        for item in inner:
            if item.text not in texts:
                continue
            for way, sign in (("cw", 1), ("ccw", -1)):
                cells = []
                for step in STEPS + (5, 6):
                    found = sevlib.under(inner, item.middle + sign * step)
                    cells.append(f"{sign * step:+d}: " + (" ".join(taken(tables, last, one) for one in found if one is not item) or "."))
                print(f"  -{last} {item.said():<16} {way}: " + "   ".join(cells))
        print()

    print("# D. the end found on the ROW: what stands on the row 1 to 6 places further, and under that place on ring 4")
    for last in ("o", "l", "d", "r", "m", "y", "k", "t", "f"):
        for sign in row:
            if sign.text.rstrip("?") != last or sign.quarter != 1 and last not in ("f",):
                continue
            for way, direction in (("cw", 1), ("ccw", -1)):
                cells = []
                for step in STEPS + (5, 6):
                    there = row[(sign.at + direction * step) % len(row)]
                    cells.append(taken(tables, last, there))
                print(f"  -{last} row Q{sign.quarter}.{sign.column:.0f} {way}: " + "  ".join(cells))
        print()

    print("# E. the end found on the ROW, ring 4 as drawn: what stands UNDER the places 0 to 4 further, all four quarters")
    for last in ("o", "l", "d", "r", "m", "y"):
        column = sevlib.ROW_SIGNS.index(last)
        for step in (0,) + STEPS:
            found = []
            for quarter in range(4):
                found += [one for one in sevlib.under(inner, quarter * 17 + column + step) if one not in found]
            print(f"  -{last} +{step} (under {sevlib.ROW_SIGNS[(column + step) % 17]:<4}): " + "  ".join(taken(tables, last, one) for one in found))
        print()


if __name__ == "__main__":
    main()
