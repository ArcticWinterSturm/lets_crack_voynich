"""
Play 2: the stops of a beak. The row has three marks in a quarter a beak of a ring can be set under: its
first sign o (where the beaks of rings 1 and 4 stand as drawn), its own beak (place 5) and the beak beside
169 (place 10). For every ring with a beak and every such stop of the first quarter: what then stands under
every sign of the row, and which pairs of marks of rings 1 and 3 and which groups of signs of f66r stand
there one under the other.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sys
import zob
import f57v_virtual_wheel as virtual

REACH = 3.0
RING_MARKS = {
    "3": [("o d", "okeeod"), ("l o", "lkeeol"), ("y f", "aros"), ("s y", "chedaiin"), ("k", "eeety"), ("x", "deeodal"), ("v o", "tchor"), ("sh", "kedar"), ("172", "daiin")],
    "1": [("v", "saly"), ("v s ar", "okees"), ("o d", "soefchees"), ("l g", "sos"), ("f o", "rkedam"), ("sh", "ofol"), ("s y", "daiir"), ("a r", "opaiin"), ("v r", "okeey"), ("d o l", "shkeal"), ("o k", "sher")],
}
LEAF = [("rary", "y o"), ("sals", "s sh"), ("qor", "y d o"), ("dary", "f 169"), ("ykeol", "x air d"), ("saly", "sh y"), ("salf", "f f"), ("fary", "y o"), ("qotesy", "d s f"), ("ykaly", "c 172"), ("doly", "x t"), ("saiin", "o 172 l"), ("qokal", "r t"), ("qolsa", "o x p"), ("raral", "d")]
SAME = {"p": "f", "169v": "169", "r?": "r", "g": "d"}
STOPS = {"o": 0, "^": 4, "169^": 9}


def plain(text: str) -> str:
    return SAME.get(text, text)


def facing(wheel: virtual.Wheel, name: str) -> list[tuple[str, str, float]]:
    """
    Every item of a ring with the sign of the row over it (inner rings) or under it (ring 1): the nearest
    sign of the row when it is within reach, and every sign the item covers.
    """
    row = wheel.standing(zob.ROW)
    out = []
    for item in wheel.standing(name):
        signs = [sign for sign in row if item.covers(sign.middle)]
        near = min(row, key=lambda sign: virtual.apart(sign.middle, item.middle))
        if virtual.apart(near.middle, item.middle) <= REACH and near not in signs:
            signs.append(near)
        for sign in signs:
            out.append((item.shown, sign.shown, sign.middle))
    return out


def held(pairs: list[tuple[str, str, float]], group: str) -> list[str]:
    signs = [plain(sign) for sign in group.split()]
    found = []
    for one in signs:
        for other in signs:
            if one == other and signs.count(one) < 2:
                continue
            for inner, outer, angle in pairs:
                if plain(inner) == one and plain(outer) == other:
                    found.append(f"{one} at {other}@{angle:.0f}")
    return sorted(set(found))


def cells(wheel: virtual.Wheel) -> None:
    row = wheel.standing(zob.ROW)
    for place, sign in enumerate(row):
        mark = " <" if sign.text in ("v", "169v") else ""
        print(f"   Q{place // 17 + 1} {place % 17 + 1:>2} {sign.shown:<5} {sign.middle:5.0f} | 1: {zob.at(wheel, zob.OUTER, sign.middle):<18} | 3: {zob.at(wheel, zob.THIRD, sign.middle):<18} | 4: {zob.at(wheel, zob.INNER, sign.middle):<16}{mark}")


def main() -> None:
    whole = "cells" in sys.argv
    home = zob.build()
    row = home.standing(zob.ROW)
    for ring, name in (("4", zob.INNER), ("3", zob.THIRD), ("1", zob.OUTER)):
        beak = [item for item in home.standing(name) if item.text == "v"][-1 if ring == "3" else 0]
        for stop, place in STOPS.items():
            target = row[place]
            angle = zob.beak_angle(target)
            wheel = zob.build()
            by = (angle - beak.middle + 180) % 360 - 180
            wheel.turn(name, by)
            print(f"== ring {ring}: its beak ({beak.middle:.0f}) under the {stop} of the first quarter ({angle:.0f}); turned {by:+.1f} ({by / zob.PLACE:+.1f} places)")
            pairs = facing(wheel, name)
            print("   beaks: " + "; ".join(f"{b_name[-1]}:{item.text}@{zob.beak_angle(item):.0f} -> 1:{zob.at(wheel, zob.OUTER, zob.beak_angle(item))} 2:{zob.at(wheel, zob.ROW, zob.beak_angle(item))} 3:{zob.at(wheel, zob.THIRD, zob.beak_angle(item))} 4:{zob.at(wheel, zob.INNER, zob.beak_angle(item))}" for b_name, _, item in zob.beaks(wheel) if b_name != zob.ROW))
            print("   under the beaks of the row: " + "; ".join(f"Q{place // 17 + 1} {sign.text}: {zob.at(wheel, name, zob.beak_angle(sign))}" for place, sign in enumerate(row) if sign.text in ("v", "169v")))
            for which, marks in RING_MARKS.items():
                hits = [(group, word, held(pairs, group)) for group, word in marks]
                print(f"   marks of ring {which} standing as (ring {ring}, row): " + ("; ".join(f"[{group}] {word}: {', '.join(found)}" for group, word, found in hits if found) or "-"))
            hits = [(word, group, held(pairs, group)) for word, group in LEAF]
            print(f"   signs of f66r standing as (ring {ring}, row): " + ("; ".join(f"{word} [{group}]: {', '.join(found)}" for word, group, found in hits if found) or "-"))
            if whole:
                cells(wheel)
            print()


if __name__ == "__main__":
    main()
