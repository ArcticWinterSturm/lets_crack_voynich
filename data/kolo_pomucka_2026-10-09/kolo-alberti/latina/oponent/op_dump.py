"""
The opponent's listing of the wheel: every item with its angles and quarter, and the table 17 x 4 told three ways.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import opwheel


def main() -> None:
    wheel = opwheel.drawn_wheel()
    bounds = opwheel.quarter_bounds(wheel)
    print("## quarters begin at " + ", ".join(f"{bound:.2f}" for bound in bounds))

    for name in (opwheel.OUTER, opwheel.ROW, opwheel.THIRD, opwheel.INNER):
        ring = wheel.standing(name)
        print()
        print(f"## ring {opwheel.SAID[name]}: {len(ring)} items")
        for place, item in enumerate(ring):
            quarter = opwheel.quarter_of(bounds, item.middle) + 1
            spans = "" if opwheel.quarter_of(bounds, item.start) == opwheel.quarter_of(bounds, item.end) else "  spans a boundary"
            print(f"  {place:>2}  {item.shown:<10} {item.start:7.2f} to {item.end:7.2f}  middle {item.middle:7.2f}  Q{quarter}{spans}")

    for how in ("ray", "ink", "near"):
        print()
        print(f"## table 17 x 4, under = {how}")
        for quarter, place, sign in opwheel.cells(wheel):
            found = " | ".join(f"{opwheel.SAID[name]}: " + (" ".join(item.shown for item in opwheel.under(wheel, name, sign, how)) or "-") for name in opwheel.TEXT_RINGS)
            print(f"  Q{quarter + 1} {place + 1:>2} {sign.shown:<5} {sign.start:7.2f}-{sign.end:7.2f}  {found}")


if __name__ == "__main__":
    main()
