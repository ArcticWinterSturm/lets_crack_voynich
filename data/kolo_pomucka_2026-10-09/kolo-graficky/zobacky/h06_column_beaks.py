"""
Play 6: the column of signs of f66r as orders "point the beak at this sign". For each of the fifteen words
of the column and each sign beside it that stands in the row: a ring with a beak (1, 3, 4) is turned so
that its beak stands on the ray of the sign, in each quarter; then is read
  fork    the signs of the row at which the other marks of the same ring stand (ring 4: 170 and 171, ring 3:
          172 and its other beak, ring 1: its other two beaks): are they the other signs of the group?
  windows what the turned ring has at the two beaks of the row in that quarter, at the first o of the
          quarter and at the drawn start (the beaks of rings 1 and 4): is it the word of the column, a piece
          of it, or the first word of a line of the group?
A rule is a ring, one of its beaks and a window; for every rule the words it fits are counted (of 15).
Also: at the stops of the beak of ring 4 (first o, beak of the row, beak beside 169) which sign of the row
stands over its o, l, y within half a place.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import zob
import h03_hang as hang
import f57v_virtual_wheel as virtual
from collections import defaultdict

HALF = zob.PLACE / 2
LEAF = [
    ("rary", ["y", "o"], ["pdaiin", "sair"]), ("sals", ["s", "sh"], ["ykshedy", "shdy"]), ("qor", ["y", "d", "o"], ["qokeeody", "ykeeody", "dsheol"]),
    ("dary", ["f", "169"], ["tocpheey", "dsholdaiir"]), ("ykeol", ["x", "air", "d"], ["qocheky", "shor", "qokchey"]), ("saly", ["sh", "y"], ["ol", "pchof"]),
    ("salf", ["f", "f"], ["dalcheeeky", "dor"]), ("fary", ["y", "o"], ["shor"]), ("qotesy", ["d", "s", "f"], ["psheody", "sair", "tosheo"]),
    ("ykaly", ["c", "172"], ["todeeey", "saiir"]), ("doly", ["x", "t"], ["sshedy"]), ("saiin", ["o", "172", "l"], ["ysheeod", "ydaiin", "tcheo"]),
    ("qokal", ["r", "t"], ["daiin", "qokey"]), ("qolsa", ["o", "x", "p"], ["dor", "sheol", "daiin"]), ("raral", ["d"], ["lchey"]),
]
IN_ROW = {"f": ("f", "p"), "p": ("f", "p"), "169": ("169v",), "r": ("r",), "172": ("172",)}
BEAKS = {zob.INNER: [("v", 0)], zob.THIRD: [("v", 0), ("vo", 0)], zob.OUTER: [("v", 0), ("vs", 0), ("v", 1)]}


def shared(one: str, other: str) -> int:
    best = 0
    for start in range(len(one)):
        for end in range(start + 1, len(one) + 1):
            if end - start > best and one[start:end] in other:
                best = end - start
    return best


def marks_of(wheel: virtual.Wheel, name: str) -> list[virtual.Standing]:
    wanted = {zob.INNER: ("v", "170", "171"), zob.THIRD: ("v", "vo", "172"), zob.OUTER: ("v", "vs")}[name]
    return [item for item in wheel.standing(name) if item.text in wanted]


def row_sign(wheel: virtual.Wheel, angle: float) -> str | None:
    sign, off = hang.nearest(wheel, angle)
    return sign.text if abs(off) <= HALF else None


def main() -> None:
    home = zob.build()
    row = home.standing(zob.ROW)
    fits = defaultdict(set)
    forks = []
    seen = []
    for word, signs, firsts in LEAF:
        for sign in dict.fromkeys(signs):
            places = [place for place, item in enumerate(row) if item.text in IN_ROW.get(sign, (sign,))]
            for name, beaks in BEAKS.items():
                for text, which in beaks:
                    for place in places:
                        wheel = zob.build()
                        beak = [item for item in wheel.standing(name) if item.text == text][which]
                        target = zob.beak_angle(row[place]) if row[place].text == "169v" else row[place].middle
                        wheel.turn(name, (target - zob.beak_angle(beak) + 180) % 360 - 180)
                        quarter = place // 17
                        others = []
                        for mark in marks_of(wheel, name):
                            angle = zob.beak_angle(mark) if mark.text != "172" and not mark.text.isdigit() else mark.middle
                            if virtual.apart(angle, target) > 0.5:
                                others.append(row_sign(wheel, angle))
                        rest = [IN_ROW.get(other, (other,)) for other in signs if other != sign or signs.count(sign) > 1]
                        got = [other for other in others if other and any(other in wanted for wanted in rest)]
                        if rest and len(got) >= min(len(rest), 2) and len(set(got)) >= min(len(rest), 2):
                            forks.append(f"{word} [{' '.join(signs)}]: ring {name[-1]} {text}#{which + 1} on {sign} of Q{quarter + 1}, its other marks at {others}")
                        elif rest and got:
                            seen.append((word, f"ring {name[-1]} {text}#{which + 1} on {sign} of Q{quarter + 1}: other marks at {others}"))
                        windows = {
                            "row beak": zob.beak_angle(row[quarter * 17 + 4]), "169 beak": zob.beak_angle(row[quarter * 17 + 9]),
                            "first o": row[quarter * 17].middle, "start": 308.0,
                        }
                        for window, angle in windows.items():
                            item = zob.at(wheel, name, angle)
                            if item.startswith("(") or len(item) < 2 or item in ("vs", "vo", "sh", "yf", "ar") or item[:3] in ("169", "170", "171", "172"):
                                continue
                            plain = item.rstrip("?")
                            piece = shared(plain, word)
                            line = max(shared(plain, first) for first in firsts)
                            if piece >= 3 or line >= 4:
                                fits[(name[-1], f"{text}#{which + 1}", window)].add(word)
                                print(f"   {word:<7} [{' '.join(signs)}] ring {name[-1]} {text}#{which + 1} on {sign} of Q{quarter + 1} -> at the {window}: {item}   (shares {piece} with the word, {line} with a first word of {firsts})")
    print()
    print("== fork: the other marks of the ring stand at the other signs of the group")
    print("\n".join("   " + line for line in forks) or "   none")
    one = defaultdict(list)
    for word, said in seen:
        one[word].append(said)
    print("== fork by one sign only (groups of two signs: that is the whole group)")
    for word, said in one.items():
        print(f"   {word}: {len(said)} settings, e.g. {said[0]}")
    print()
    print("== rules (ring, beak, window) by the number of words of the column they fit, of 15")
    for rule, words in sorted(fits.items(), key=lambda found: -len(found[1])):
        print(f"   ring {rule[0]} beak {rule[1]} read at the {rule[2]}: {len(words)}  {' '.join(sorted(words))}")
    print()
    print("== the stops of the beak of ring 4: sign of the row over its o, l and y (within half a place)")
    for stop, place in (("first o", 0), ("beak of the row", 4), ("beak beside 169", 9)):
        wheel = zob.build()
        beak = [item for item in wheel.standing(zob.INNER) if item.text == "v"][0]
        target = zob.beak_angle(row[place]) if row[place].text == "169v" else row[place].middle
        by = (target - beak.middle + 180) % 360 - 180
        wheel.turn(zob.INNER, by)
        said = []
        for item in wheel.standing(zob.INNER):
            if item.text in ("o", "l", "y", "s", "k", "d", "f"):
                sign, off = hang.nearest(wheel, item.middle)
                said.append(f"{item.text}@{item.middle:.0f}<{sign.shown}({off:+.1f})")
        print(f"   {stop} (ring 4 turned {by:+.1f}): " + " ".join(said))


if __name__ == "__main__":
    main()
