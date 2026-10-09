"""
Dump of the wheel as a table of 17 places by 4 quarters, and of every item of every ring with its angles.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib


def main() -> None:
    wheel = latlib.new_wheel()
    for name in (latlib.OUTER, latlib.ROW, latlib.THIRD, latlib.INNER):
        print(f"## {name}")
        for index, item in enumerate(wheel.standing(name)):
            print(f"  {index:>2} {item.shown:<10} {item.start:7.2f} {item.end:7.2f}  mid {item.middle:7.2f}")
        print()

    cells = latlib.table(wheel)
    print("## table: quarter place sign angle | ring 1 | ring 3 | ring 4   (~ = ray falls into a gap, nearest item within half a place)")
    for quarter, place, sign in latlib.row_cells(wheel):
        cell = cells[quarter, place]
        shown = [cell[name].shown if cell[name] else "·" for name in (latlib.OUTER, latlib.THIRD, latlib.INNER)]
        print(f"  Q{quarter} {place:>2} {sign.shown:<5} {sign.middle:6.1f} | {shown[0]:<11} | {shown[1]:<10} | {shown[2]}")
        if place == 17:
            print()


if __name__ == "__main__":
    main()
