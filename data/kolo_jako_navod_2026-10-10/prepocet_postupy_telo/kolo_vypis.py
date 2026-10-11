"""
The items of every ring of the wheel of f57v with their angles, as drawn (my own listing for the recount).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    for name in ("prstenec1", virtual.ROW, "prstenec3", "prstenec4"):
        print(f"## {name}")
        for place, item in enumerate(wheel.standing(name)):
            print(f"{place:>3} {item.shown:<10} {item.start:6.1f} {item.middle:6.1f} {item.end:6.1f}")
        print()


if __name__ == "__main__":
    main()
