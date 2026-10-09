"""
Opponent of direction "citelnost": the positions of ring 4 that candidate K4 stands on, read off the virtual
wheel by code of my own (not cit2.disk), and the example of K4 done by hand.

Prints ring 4 as drawn, turned four places of the row clockwise, and turned so that its beak stands under
the first beak of the row: for every item the signs of the row whose middle its ink covers, the nearest sign
of the row to its middle and how far that is. Then every copy of o and y by quarter in the turned position,
which is what the example otey / oteedy of K4 needs.

Nothing is counted against chance here.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this folder>/op_wheel.py
"""

from __future__ import annotations

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

ROW = "prstenec2"
INNER = "prstenec4"
PLACE = 360 / 68
WANTED = (("o", "d"), ("l", "o"), ("y", "f"), ("y", "p"), ("v", "v"), ("o", "y"), ("y", "o"), ("s", "y"), ("o", "k"), ("a", "r"))


def main() -> None:
    drawn = new_wheel()
    beak = new_wheel()
    by = beak.align(beak.place("4:v"), beak.place("2:v"))
    four = new_wheel()
    four.turn(INNER, 4 * PLACE)

    print(f"four places of the row are {4 * PLACE:.2f} degrees; beak of ring 4 under the first beak of the row is {by:+.2f} degrees\n")
    for title, wheel in (("ring 4 as drawn", drawn), (f"ring 4 turned four places ({4 * PLACE:+.2f})", four), (f"ring 4 beak under beak ({by:+.2f})", beak)):
        print(f"## {title}")
        print(f"  {'item':<8} {'from':>6} {'to':>6} {'mid':>6}  quarter  covers            nearest (apart)")
        for item in wheel.standing(INNER):
            covered = " ".join(row.shown for row in wheel.standing(ROW) if item.covers(row.middle))
            quarter, sign, apart = nearest_of_row(wheel, item.middle)
            print(f"  {item.shown:<8} {item.start:>6.1f} {item.end:>6.1f} {item.middle:>6.1f}  {quarter:>7}  {covered:<17} {sign} ({apart:.1f})")
        print()

    for title, wheel in (("as drawn", drawn), ("four places", four), ("beak under beak", beak)):
        print(f"## pairs (sign of ring 4, sign of the row above it), {title}")
        for inner, above in WANTED:
            found = pairs(wheel, inner, above)
            print(f"  {inner} under {above}: " + ("; ".join(found) or "no"))
        print()

    print("## K4 by hand, ring 4 four places on: copies of o and y by quarter of the row above")
    for sign in ("o", "y", "l", "d", "s", "r"):
        for item in four.standing(INNER):
            if item.text != sign:
                continue

            quarter, above, apart = nearest_of_row(four, item.middle)
            print(f"  {sign} at {item.middle:>6.1f}: quarter {quarter}, under {above} ({apart:.1f} from its middle)")


def new_wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def nearest_of_row(wheel: virtual.Wheel, angle: float) -> tuple[int, str, float]:
    row = wheel.standing(ROW)
    place = min(range(len(row)), key=lambda at: virtual.apart(row[at].middle, angle))
    return place // 17 + 1, row[place].shown, virtual.apart(row[place].middle, angle)


def pairs(wheel: virtual.Wheel, inner: str, above: str) -> list[str]:
    """
    Every copy of a sign of ring 4 that stands under a given sign of the row: the row sign's middle inside
    the ink of the item, or the two middles within half a place.
    """
    found = []
    row = wheel.standing(ROW)
    for item in wheel.standing(INNER):
        if item.text != inner:
            continue

        for place, sign in enumerate(row):
            if sign.text.removeprefix("169") != above and sign.text != above:
                continue

            apart = virtual.apart(sign.middle, item.middle)
            if item.covers(sign.middle) or apart <= PLACE / 2:
                found.append(f"{inner}@{item.middle:.0f} under {sign.shown} of quarter {place // 17 + 1} ({apart:.1f} apart)")
    return found


if __name__ == "__main__":
    main()
