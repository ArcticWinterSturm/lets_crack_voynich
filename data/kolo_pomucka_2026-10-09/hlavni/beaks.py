"""
Play: the sign v as a beak. Where every v of the wheel stands and what it points at on the rings next to it,
with the wheel as drawn and with ring 3 turned so that its last v points at each y of the row.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

RINGS = ("prstenec1", "prstenec2", "prstenec3", "prstenec4")
REACH = 3.5


def at(wheel: virtual.Wheel, name: str, angle: float) -> str:
    items = wheel.standing(name)
    covering = [item for item in items if item.covers(angle)]
    if covering:
        return covering[0].shown
    near = min(items, key=lambda item: virtual.apart(item.middle, angle))
    gap = virtual.apart(near.middle, angle)
    return f"{near.shown}" if gap <= REACH else f"({near.shown} {gap:.0f} deg off)"


def beaks(wheel: virtual.Wheel) -> None:
    for name in RINGS:
        for place, item in enumerate(wheel.standing(name)):
            if item.text in ("v", "vs", "vo", "169v"):
                others = "  ".join(f"{other[-1]}: {at(wheel, other, item.middle)}" for other in RINGS if other != name)
                print(f"   ring {name[-1]} {item.text:<4} at {item.middle:5.0f}  ->  {others}")


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    print("as drawn:")
    beaks(wheel)
    row_y = [place for place, item in enumerate(wheel.standing("prstenec2")) if item.text == "y"]
    last_v = [place for place, item in enumerate(wheel.standing("prstenec3")) if item.text == "v"][-1]
    for number, place in enumerate(row_y, 1):
        wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
        by = wheel.align(("prstenec3", last_v), ("prstenec2", place))
        target = wheel.standing("prstenec2")[place]
        print(f"\nring 3 turned by {by:+.1f} so that its v points at the y of the row at {target.middle:.0f} degrees:")
        beaks(wheel)


if __name__ == "__main__":
    main()
