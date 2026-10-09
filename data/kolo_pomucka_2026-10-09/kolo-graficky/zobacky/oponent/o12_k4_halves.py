"""
Opponent, K4: "f stands only in the half of the wheel where the row has f, p only where it has p". Every item
of rings 1, 3 and 4 with f or p (cfh and cph too) and the half its middle lies in; the count of items in the
right half on the real rings, with pchchy read p and read f, and on rings with units and gaps dealt again.
Also where ring 3 lies after the quarter turn back of K4, and what the other lines with the sign y would give.
"""

from __future__ import annotations

import random
import o02_k1_nulls as nulls
import opp
import f66r_wheel_match as match

DEALS = 400
RING_MARKS = {
    "prstenec1": {"o", "d", "l", "g", "f", "s", "y", "a", "r", "k", "sh", "v", "vs", "ar"},
    "prstenec3": nulls.MARKS,
    "prstenec4": set(),
}


def kind(text: str) -> str | None:
    if text.isdigit():
        return None
    glyphs = match.glyphs(text)
    if any(glyph in ("f", "cfh") for glyph in glyphs):
        return "f"
    if any(glyph in ("p", "cph") for glyph in glyphs):
        return "p"
    return None


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    first_half_start = (row[67][2] + ((row[0][1] - row[67][2]) % 360) / 2) % 360
    first_half_end = (row[33][2] + ((row[34][1] - row[33][2]) % 360) / 2) % 360
    in_first = lambda angle: (angle - first_half_start) % 360 < (first_half_end - first_half_start) % 360
    print(f"the half with f in the row: {first_half_start:.1f} to {first_half_end:.1f} degrees clockwise")
    rings = {name: [(item.text, item.start, item.end) for item in wheel.standing(name)] for name in RING_MARKS}

    def right(found: dict[str, list[nulls.Item]], reading: dict[str, str]) -> tuple[int, int]:
        good = total = 0
        for items in found.values():
            for item in items:
                which = reading.get(item[0], kind(item[0]))
                if which:
                    total += 1
                    good += in_first(nulls.middle(item)) == (which == "f")
        return good, total

    for name, items in rings.items():
        for item in items:
            if kind(item[0]):
                print(f"   ring {name[-1]} {item[0]:<10} {nulls.middle(item):6.1f}  written with {kind(item[0])}, lies in the half with {'f' if in_first(nulls.middle(item)) else 'p'}")
    rng = random.Random(57)
    for said, reading in (("pchchy read p", {}), ("pchchy read f", {"pchchy": "f"})):
        good, total = right(rings, reading)
        dealt = []
        for _ in range(DEALS):
            found = {}
            for name, items in rings.items():
                saved = nulls.MARKS
                nulls.MARKS = RING_MARKS[name]
                found[name] = nulls.shuffled(items, rng)
                nulls.MARKS = saved
            dealt.append(right(found, reading)[0])
        spread = {value: dealt.count(value) for value in sorted(set(dealt))}
        print(f"{said}: real {good} of {total} in the right half; dealt rings {spread}; as many or more {sum(1 for value in dealt if value >= good)} of {DEALS}")

    print("\n== K4: ring 3 a quarter back, its end beak under each y of the row; where its first three words then lie and what stands on the axis")
    third = rings["prstenec3"]
    beak = third[-1]
    for index, sign in enumerate(row):
        if sign[0] != "y":
            continue
        by = opp.signed(nulls.middle(sign), nulls.middle(beak))
        turned = nulls.turned(third, by)
        start = nulls.middle(turned[0])
        place, _ = nulls.nearest(row, start)
        quarter = place // 17
        loop = next(item for item in turned if item[0] == "vo")
        loop_place, loop_off = nulls.nearest(row, nulls.middle(loop))
        print(f"   y of Q{index // 17 + 1}: ring 3 by {by:+.1f}; its start (daiin) under Q{quarter + 1}, where the row has {row[quarter * 17 + 8][0]} on the axis; its vo under {row[loop_place][0]} of Q{loop_place // 17 + 1} ({loop_off:+.1f})")


if __name__ == "__main__":
    main()
