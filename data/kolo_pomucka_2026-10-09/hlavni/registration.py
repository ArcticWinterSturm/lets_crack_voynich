"""
Play: the signs the book does not write (v, 169, 170, 171, 172) as marks a ring is set by. For rings 1, 3
and 4: the turns at which most of the ring's marks stand under the same mark of the row; and at those turns
what stands under what (signs of ring 4 under the same sign of the row, the pairs of marks of rings 1 and 3
read as "sign of ring 4, sign of the row above it", the pairs of signs of f66r the same way).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

ROW = "prstenec2"
REACH = 3.0
KINDS = {"v": ("v",), "vs": ("v",), "vo": ("v", "169"), "169v": ("169", "v"), "170": ("170",), "171": ("171",), "172": ("172",)}
RING_PAIRS = [("o", "d"), ("l", "o"), ("y", "f"), ("s", "y"), ("l", "g"), ("f", "o"), ("a", "r"), ("v", "r"), ("o", "k"), ("d", "o"), ("o", "l")]
LEAF = {"rary": "y o", "sals": "s sh", "qor": "y d o", "dary": "f 169", "ykeol": "x air d", "saly": "sh y", "salf": "f f", "fary": "y o", "qotesy": "d s f", "ykaly": "c 172", "doly": "x t", "saiin": "o 172 l", "qokal": "r t", "qolsa": "o x p", "raral": "d"}
SAME = {"p": "f", "g": "d", "169v": "169"}


def kinds(text: str) -> tuple[str, ...]:
    return KINDS.get(text, ())


def plain(text: str) -> str:
    return SAME.get(text, text)


def marks_matched(wheel: virtual.Wheel, name: str) -> list[str]:
    row = wheel.standing(ROW)
    out = []
    for item in wheel.standing(name):
        for kind in kinds(item.text):
            if any(kind in kinds(sign.text) and virtual.apart(sign.middle, item.middle) <= REACH for sign in row):
                out.append(f"{item.text}@{item.middle:.0f}")
                break
    return out


def facing_pairs(wheel: virtual.Wheel, name: str) -> list[tuple[str, str]]:
    row = wheel.standing(ROW)
    out = []
    for item in wheel.standing(name):
        above = min(row, key=lambda sign: virtual.apart(sign.middle, item.middle))
        if virtual.apart(above.middle, item.middle) <= REACH:
            out.append((plain(item.text), plain(above.text)))
    return out


def told(wheel: virtual.Wheel, name: str) -> None:
    pairs = facing_pairs(wheel, name)
    same = sorted({inner for inner, outer in pairs if inner == outer})
    print(f"      same sign on the ring and on the row: {' '.join(same) or '-'}")
    if name == "prstenec4":
        held = [f"{a} {b}" for a, b in RING_PAIRS if (plain(a), plain(b)) in pairs]
        print(f"      pairs of rings 1 and 3 that stand as (ring 4, row): {', '.join(held) or '-'}")
        leaf = []
        for word, signs in LEAF.items():
            given = [plain("172" if s == "195" else s) for s in signs.split()]
            hits = [f"{a}/{b}" for a in given for b in given if a != b and (a, b) in pairs]
            if hits:
                leaf.append(f"{word}: {' '.join(sorted(set(hits)))}")
        print(f"      signs beside a word of f66r that stand as (ring 4 / row): {'; '.join(leaf) or '-'}")
    print("      under the row: " + " ".join(f"{outer}>{inner}" for inner, outer in pairs))


def main() -> None:
    for name in ("prstenec4", "prstenec3", "prstenec1"):
        base = virtual.Wheel(reading.joined(turntable.ring_items()))
        marks = [item.text for item in base.standing(name) if kinds(item.text)]
        print(f"== ring {name[-1]}: its marks {marks}")
        scored = []
        for half in range(720):
            wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
            wheel.turn(name, half / 2)
            matched = marks_matched(wheel, name)
            scored.append((len(matched), half / 2, matched))
        best = max(count for count, _, _ in scored)
        shown = []
        for count, turn, matched in sorted(scored, key=lambda row: (-row[0], row[1])):
            if count < max(best - 1, 2) and turn != 0:
                continue
            if any(virtual.apart(turn, other) < 4 for other in shown):
                continue
            shown.append(turn)
            wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
            wheel.turn(name, turn)
            print(f"   turn {turn:+6.1f} ({turn / (360 / 68):+5.1f} places): {count} marks on the same mark of the row: {' '.join(matched)}")
            told(wheel, name)
            if len(shown) >= 7:
                break
        print()


if __name__ == "__main__":
    main()
