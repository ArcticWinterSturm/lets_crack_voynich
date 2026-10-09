"""
The two places of ring 3 of the wheel of f57v against the row: as drawn, and turned clockwise until its 172
stands under the last 172 of the row (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 15; the second place was found in trial 5 by the odd signs and
again by an opponent of the night by the marks of the ring).

Under     For both places what ring 3 has under each of the four 171 of the row, beside what ring 1 has
          over them (okey, otey, okeey, o k), and what it has under the other signs the book does not write.
Turned    For every turn of ring 3 by STEP degrees: how many of its words with a gallows and e (the family
          of okey: otey, okeeod, lkeeol, dkedar, eeety, kedar) stand under a 171 of the row. The second
          place has two; the count says how many turns have as many.

Nothing else is measured.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_ring3_second_place.py > f57v_ring3_second_place_run.txt
"""

from __future__ import annotations

import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

ROW = virtual.ROW
OUTER = "prstenec1"
TURNED = "prstenec3"
HUB = "171"
UNWRITTEN = ("v", "x", "169v", "170", "171", "c", "172")
FAMILY = ("otey", "okeeod", "lkeeol", "dkedar", "eeety", "kedar")
QUARTER = 17
STEP = 0.5


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    second = wheel.copy()
    by = second.align(second.place("3:172"), second.place("2:172#4"))
    print(f"the second place: ring 3 turned by {by:+.1f} degrees, its 172 under the last 172 of the row\n")

    for said, setting in (("as drawn", wheel), ("the second place", second)):
        print(f"== {said}: under the signs of the row the book does not write ==")
        for at, sign in enumerate(from_start(setting.standing(ROW))):
            if sign.text not in UNWRITTEN:
                continue

            over = standing_at(setting, OUTER, sign)
            under = standing_at(setting, TURNED, sign)
            print(f"  quarter {at // QUARTER + 1}  {sign.text:<5} ring 1: {over:<12} ring 3: {under}")
        print()

    print(f"== words of the family of okey under a {HUB} of the row, ring 3 turned by {STEP} degrees at a time ==")
    counts = []
    for step in range(round(360 / STEP)):
        turned = wheel.copy()
        turned.turn(TURNED, step * STEP)
        counts.append(len(family_under_hub(turned)))
    here = len(family_under_hub(second))
    print(f"  as drawn {counts[0]}, the second place {here}: {' '.join(family_under_hub(second))}")
    print(f"  turns with {here} or more: {sum(count >= here for count in counts)} of {len(counts)}; with one: {sum(count == 1 for count in counts)}; with none: {sum(count == 0 for count in counts)}")


def from_start(items: list[virtual.Standing]) -> list[virtual.Standing]:
    return sorted(items, key=lambda item: (item.middle - along.DRAWN_START) % 360)


def standing_at(wheel: virtual.Wheel, name: str, sign: virtual.Standing) -> str:
    found = [item.shown for item in wheel.standing(name) if item.covers(sign.middle) or sign.covers(item.middle)]
    return " ".join(found) or "-"


def family_under_hub(wheel: virtual.Wheel) -> list[str]:
    hubs = [sign for sign in wheel.standing(ROW) if sign.text == HUB]
    return [item.text for item in wheel.standing(TURNED) if item.text in FAMILY and any(item.covers(hub.middle) or hub.covers(item.middle) for hub in hubs)]


if __name__ == "__main__":
    main()
