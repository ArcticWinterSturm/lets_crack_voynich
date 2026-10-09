"""
The opponent's own look at the wheel: every item of every ring with the angles of its ink, and the bounds of the
quarters taken from the row (the middle of the gap between place 17 and place 1).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing("prstenec2")
    bounds = []
    for quarter in range(4):
        last = row[(quarter * 17 - 1) % 68]
        first = row[quarter * 17]
        bounds.append((last.end + ((first.start - last.end) % 360) / 2) % 360)
    print("bounds of the quarters (middle of the gap 172|o):", " ".join(f"{bound:.1f}" for bound in bounds))
    for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
        print(f"\n== {name}")
        for place, item in enumerate(wheel.standing(name)):
            print(f"  {place:>2} {item.shown:<10} {item.start:7.2f} - {item.end:7.2f}  middle {item.middle:7.2f}  width {(item.end - item.start) % 360:5.2f}")


if __name__ == "__main__":
    main()
