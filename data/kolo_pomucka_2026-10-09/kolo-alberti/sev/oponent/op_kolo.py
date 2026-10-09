"""
Opponent's own dump of the wheel of f57v: every item of every ring with its angles and the signs of the row
that stand over it (the sign whose middle is nearest, and every sign of the row whose middle the item covers).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

ROW = "prstenec2"


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(ROW)
    print(f"row: {len(row)} signs")
    for place, sign in enumerate(row):
        print(f"  {place:>2} Q{place // 17 + 1}.{place % 17 + 1:<2} {sign.shown:<5} {sign.start:7.2f} {sign.middle:7.2f} {sign.end:7.2f}")
    for name in ("prstenec4", "prstenec3", "prstenec1"):
        ring = wheel.standing(name)
        print(f"\n{name}: {len(ring)} items")
        for at, item in enumerate(ring):
            nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, item.middle))
            covered = [place for place, sign in enumerate(row) if item.covers(sign.middle)]
            said = " ".join(f"Q{place // 17 + 1}.{place % 17 + 1}:{row[place].shown}" for place in covered) or "-"
            off = (item.middle - row[nearest].middle + 180) % 360 - 180
            print(f"  {at:>2} {item.shown:<10} {item.start:7.2f} {item.middle:7.2f} {item.end:7.2f}  nearest Q{nearest // 17 + 1}.{nearest % 17 + 1}:{row[nearest].shown} ({off:+.1f})  covers {said}")


if __name__ == "__main__":
    main()
