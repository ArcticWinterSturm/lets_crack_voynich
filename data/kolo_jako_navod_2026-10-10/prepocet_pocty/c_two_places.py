"""
Second count, claim (c): two places of the inner disc (ring 3, ring 4, centre turned as one) a quarter of
the row apart. On the four rays of the sign 171 of the row: what ring 1 holds (fixed, the outer disc) and
what ring 3 holds after the turn.

An item is on a ray when its ink covers the angle; when the ray falls into a gap, the nearest item and how
far its edge is are printed, so that every 'k of n' can be read with reach 0, 1.5 and 3 degrees. The tall
sign of an item: k or t in it (marks too). kedar is counted once as transcribed and once as tedar.

Then the same for every place of the row and every half degree of turn: where else four rays of one row
sign carry k against t, or the same tall sign.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import wheel_common as common
import f57v_virtual_wheel as virtual
from collections import Counter

REACHES = (0.0, 1.5, 3.0)
HALF = 0.5
ROW_SIGNS = 17


def main() -> None:
    row = common.items_of(virtual.ROW)
    ring1 = common.items_of("prstenec1")
    ring3 = common.items_of("prstenec3")
    ring4 = common.items_of("prstenec4")

    print("## the row: the four copies of 169v and of 171")
    for item in row:
        if item.text in ("169v", "171"):
            print(f"  place {item.place % ROW_SIGNS + 1:>2} copy {item.place // ROW_SIGNS + 1}: {item.text:<5} {item.start:6.1f}-{item.end:6.1f} mid {item.middle:6.1f}  three quarters of the way {(item.start + 0.75 * ((item.end - item.start) % 360)) % 360:6.1f}")
    beak = ring3[-1]
    print(f"  beak of ring 3: {beak.text} {beak.start:.1f}-{beak.end:.1f} mid {beak.middle:.1f}")
    beaks = [(item.start + 0.75 * ((item.end - item.start) % 360)) % 360 for item in row if item.text == "169v"]
    turns = [round((angle - beak.middle) % 360, 1) for angle in beaks]
    print(f"  turns that bring the beak under the v of a 169v (v taken three quarters of the way through the item): {turns}")
    print(f"  turns that bring the beak under the middle of a 169v: {[round((item.middle - beak.middle) % 360, 1) for item in row if item.text == '169v']}")
    print()

    rays = [item.middle for item in row if item.text == "171"]
    for turn in (0.0, 64.0, 157.1, 247.8, 327.8):
        print(f"## inner disc turned by {turn}: the rays of 171")
        for copy, ray in enumerate(rays, 1):
            print(f"  copy {copy}, ray {ray:6.1f}: ring 1 {said(ring1, ray, 0.0)} | ring 3 {said(ring3, ray, turn)} | ring 4 {said(ring4, ray, turn)}")
        print()

    for tedar in (False, True):
        print(f"## every place of the row at the two turns, kedar read as {'tedar' if tedar else 'kedar'}")
        for turn in (64.0, 157.1):
            for reach in REACHES:
                told = []
                for place in range(ROW_SIGNS):
                    same, other, both = tall_on_rays(row, ring1, ring3, place, turn, reach, tedar)
                    told.append(f"{row[place].text}:{other}o/{same}s/{both}")
                print(f"  turn {turn}, reach {reach}: other / same / rays with a tall sign on both rings: " + " ".join(told))
        print()

    for tedar in (False, True):
        print(f"## all 720 turns x 17 places, kedar read as {'tedar' if tedar else 'kedar'}: how often a row sign has all its rays with a tall sign on both rings saying one thing")
        for reach in REACHES:
            found = Counter()
            best = []
            for step in range(720):
                turn = step * HALF
                for place in range(ROW_SIGNS):
                    same, other, both = tall_on_rays(row, ring1, ring3, place, turn, reach, tedar)
                    found[both, same, other] += 1
                    if both >= 3 and (same == both or other == both):
                        best.append((turn, row[place].text, same, other))
            print(f"  reach {reach}: (rays with tall on both, same, other) -> number of (turn, place) pairs: " + ", ".join(f"{key}: {count}" for key, count in sorted(found.items()) if key[0] >= 3))
            groups = runs(best)
            print(f"    (turn, place) with three or four rays all same or all other: {len(best)} of {720 * ROW_SIGNS}; as stretches of turn: " + "; ".join(groups))
        print()


def said(ring: list[common.Item], ray: float, turn: float) -> str:
    """
    The item of the ring on the ray after the ring is turned, or the nearest ones with their distance.
    """
    where = (ray - turn) % 360
    for item in ring:
        if item.covers(where):
            return f"{item.text} ({'word' if item.word else 'mark'}, inside by {min((where - item.start) % 360, (item.end - where) % 360):.1f})"

    near = sorted(ring, key=lambda item: edge(item, where))[:2]
    return "gap; " + ", ".join(f"{item.text} {edge(item, where):.1f} away" for item in near)


def edge(item: common.Item, where: float) -> float:
    return 0.0 if item.covers(where) else min(common.apart(item.start, where), common.apart(item.end, where))


def on_ray(ring: list[common.Item], where: float, reach: float) -> common.Item | None:
    near = min(ring, key=lambda item: edge(item, where))
    return near if edge(near, where) <= reach else None


def tall(item: common.Item | None, tedar: bool) -> str:
    if item is None:
        return ""

    if tedar and item.text == "kedar":
        return "t"

    found = [glyph for glyph in item.glyphs if glyph in ("k", "t")]
    return found[0] if found else ""


def tall_on_rays(row: list[common.Item], ring1: list[common.Item], ring3: list[common.Item], place: int, turn: float, reach: float, tedar: bool) -> tuple[int, int, int]:
    same = other = both = 0
    for copy in range(4):
        ray = row[place + copy * ROW_SIGNS].middle
        outer = tall(on_ray(ring1, ray, reach), tedar)
        inner = tall(on_ray(ring3, (ray - turn) % 360, reach), tedar)
        if outer and inner:
            both += 1
            same += outer == inner
            other += outer != inner
    return same, other, both


def runs(found: list[tuple[float, str, int, int]]) -> list[str]:
    by_place: dict[tuple[str, str], list[float]] = {}
    for turn, text, same, other in found:
        by_place.setdefault((text, "same" if same else "other"), []).append(turn)
    out = []
    for (text, kind), turns in sorted(by_place.items()):
        stretches, start, last = [], turns[0], turns[0]
        for turn in turns[1:]:
            if turn - last > HALF + 1e-9:
                stretches.append((start, last))
                start = turn
            last = turn
        stretches.append((start, last))
        out.append(f"{text} {kind}: " + ", ".join(f"{a:g}-{b:g}" if a != b else f"{a:g}" for a, b in stretches))
    return out


if __name__ == "__main__":
    main()
