"""
The wheel of f57v for the seam play: the row (ring 2) as 68 places and every other ring laid on those places.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

ROW = "prstenec2"
PLACE = 360 / 68


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def row_places(made: virtual.Wheel) -> list[virtual.Standing]:
    return made.standing(ROW)


def place_of(row: list[virtual.Standing], angle: float) -> tuple[int, float]:
    """
    The place of the row (0 to 67) nearest to an angle and how far from its middle the angle is (degrees,
    positive clockwise).
    """
    nearest = min(range(len(row)), key=lambda at: virtual.apart(row[at].middle, angle))
    off = (angle - row[nearest].middle + 180) % 360 - 180
    return nearest, off


def said(place: int) -> str:
    return f"Q{place // 17 + 1}.{place % 17 + 1}"


def main() -> None:
    made = wheel()
    row = row_places(made)
    print("ROW")
    for at, item in enumerate(row):
        print(f"  {at:>2} {said(at):<6} {item.shown:<5} {item.start:6.1f} {item.end:6.1f} mid {item.middle:6.1f}")
    for name in ("prstenec4", "prstenec3", "prstenec1"):
        print()
        print(name.upper())
        for at, item in enumerate(made.standing(name)):
            first, _ = place_of(row, item.start)
            last, _ = place_of(row, item.end)
            middle, off = place_of(row, item.middle)
            covered = [said(p) + ":" + row[p].shown for p in range(len(row)) if item.covers(row[p].middle)]
            print(
                f"  {at:>2} {item.shown:<10} {item.start:6.1f} {item.end:6.1f} mid {item.middle:6.1f}"
                f"  nearest {said(middle)}:{row[middle].shown:<5} off {off:+5.1f}  under {' '.join(covered) or '-'}"
            )


if __name__ == "__main__":
    main()
