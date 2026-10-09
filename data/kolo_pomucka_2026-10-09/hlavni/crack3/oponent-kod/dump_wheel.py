"""
Dump of the wheel of f57v as the virtual wheel has it: every item of every ring with its angles, the row by
quarters, and what lies around each of the four 171.
"""

from __future__ import annotations

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

START = 304
QUARTER = 17


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
        ring = wheel.standing(name)
        print(f"== {name}: {len(ring)} items ==")
        for place, item in enumerate(ring):
            print(f"  {place:>3} {item.shown:<10} {item.start:7.2f} {item.end:7.2f}  mid {item.middle:7.2f}  wide {(item.end - item.start) % 360:5.2f}")
        print()

    row = sorted(wheel.standing("prstenec2"), key=lambda item: (item.middle - START) % 360)
    print("== the row by quarters (from 304) ==")
    for quarter in range(4):
        print(f"  q{quarter + 1}: " + " ".join(f"{item.shown}@{item.middle:.1f}" for item in row[quarter * QUARTER : (quarter + 1) * QUARTER]))
    print()

    print("== raw transliteration items (before joined) around the 171s ==")
    raw = turntable.ring_items()
    for at, sign in enumerate(row):
        if sign.text != "171":
            continue

        print(f"  171 of quarter {at // QUARTER + 1}: {sign.start:.2f} to {sign.end:.2f}, middle {sign.middle:.2f}")
        for name in ("prstenec1", "prstenec3", "prstenec4"):
            for text, start, end in raw[name]:
                middle = (start + (end - start) % 360 / 2) % 360
                if virtual.apart(middle, sign.middle) <= 12:
                    print(f"      {name} raw {text:<10} {start:7.2f} {end:7.2f} mid {middle:7.2f}  off {((middle - sign.middle + 180) % 360) - 180:+6.2f}")


if __name__ == "__main__":
    main()
