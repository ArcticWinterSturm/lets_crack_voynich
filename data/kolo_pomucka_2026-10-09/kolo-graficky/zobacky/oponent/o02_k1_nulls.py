"""
Opponent, K1: do the marks of ring 3 hang under the signs of the row the book does not write?

The count is done in four wordings of the rule and against three controls:
  turns     ring 3 turned by half a degree all the way round (the finder's control, own code)
  shuffles  the units of ring 3 (a group of marks, or a word) and its gaps dealt again round the ring
  places    ring 3 left as drawn, and a random seven of the seventeen places of the row called "special"
            (the same seven in all four quarters); every one of the 19 448 sevens
Wordings:
  first     the first mark of every group within TIGHT degrees of the middle of a special sign (the finder's)
  split     the same with `yf` read as two marks, y and f, as the pairs o d, l o, s y are (the gap between
            y and f is on the scan; the table has them as one item)
  under     the middle of the first mark lies under the ink of a special sign
  every     every mark sign by itself, yf split, within TIGHT degrees
"""

from __future__ import annotations

import random
import itertools
import opp
from collections import Counter

TIGHT = 1.0
THIRD = "prstenec3"
MARKS = {"o", "d", "l", "yf", "s", "y", "k", "x", "vo", "sh", "172", "v", "f"}
SPLIT = {"yf": (("y", 66.70, 70.00), ("f", 70.72, 75.05))}
SHUFFLES = 400
Item = tuple[str, float, float]


def middle(item: Item) -> float:
    return (item[1] + (item[2] - item[1]) % 360 / 2) % 360


def groups(items: list[Item]) -> list[list[Item]]:
    out: list[list[Item]] = []
    last_was_mark = False
    for item in items:
        mark = item[0] in MARKS
        if mark and last_was_mark:
            out[-1].append(item)
        elif mark:
            out.append([item])
        last_was_mark = mark
    return out


def split(items: list[Item]) -> list[Item]:
    out: list[Item] = []
    for item in items:
        if item[0] in SPLIT:
            shift = item[1] - SPLIT[item[0]][0][1]
            out += [(text, (start + shift) % 360, (end + shift) % 360) for text, start, end in SPLIT[item[0]]]
        else:
            out.append(item)
    return out


def nearest(row: list[Item], angle: float) -> tuple[int, float]:
    place = min(range(len(row)), key=lambda index: opp.apart(middle(row[index]), angle))
    return place, opp.signed(angle, middle(row[place]))


def counts(items: list[Item], row: list[Item], special: set[int]) -> dict[str, int]:
    """
    The four wordings; special is the set of places of the quarter (0 to 16) taken as special.
    """
    out = Counter()
    for wording, source in (("first", items), ("split", split(items))):
        for group in groups(source):
            place, off = nearest(row, middle(group[0]))
            out[wording] += place % 17 in special and abs(off) <= TIGHT
    for group in groups(items):
        angle = middle(group[0])
        out["under"] += any(index % 17 in special and (angle - sign[1]) % 360 <= (sign[2] - sign[1]) % 360 for index, sign in enumerate(row))
    for item in split(items):
        if item[0] in MARKS:
            place, off = nearest(row, middle(item))
            out["every"] += place % 17 in special and abs(off) <= TIGHT
    return {wording: out[wording] for wording in ("first", "split", "under", "every")}


def turned(items: list[Item], by: float) -> list[Item]:
    return [(text, (start + by) % 360, (end + by) % 360) for text, start, end in items]


def shuffled(items: list[Item], rng: random.Random) -> list[Item]:
    """
    The units of the ring (a group of marks with the gaps inside it, or a word) and the gaps between the
    units dealt again round the ring, from the same start.
    """
    units: list[list[Item]] = []
    last_was_mark = False
    for item in items:
        mark = item[0] in MARKS
        if mark and last_was_mark:
            units[-1].append(item)
        else:
            units.append([item])
        last_was_mark = mark
    gaps = [(units[(index + 1) % len(units)][0][1] - unit[-1][2]) % 360 for index, unit in enumerate(units)]
    rng.shuffle(units)
    rng.shuffle(gaps)
    out: list[Item] = []
    at = items[0][1]
    for unit, gap in zip(units, gaps):
        base = unit[0][1]
        for text, start, end in unit:
            out.append((text, (at + (start - base) % 360) % 360, (at + (end - base) % 360) % 360))
        at = (out[-1][2] + gap) % 360
    return out


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(THIRD)]
    special = {index for index in range(17) if row[index][0] in opp.SPECIAL}
    numbered = {index for index in range(17) if row[index][0] in ("v", "169v", "170", "171", "172")}
    print("special places of the quarter (from 1):", sorted(index + 1 for index in special), "| numbered and v only:", sorted(index + 1 for index in numbered))

    print("\n== every mark of ring 3 (yf split) and the place of the row nearest to it")
    for item in split(third):
        if item[0] in MARKS:
            place, off = nearest(row, middle(item))
            sign = row[place]
            under = (middle(item) - sign[1]) % 360 <= (sign[2] - sign[1]) % 360
            print(f"   {item[0]:<4} {middle(item):7.2f}  place {place % 17 + 1:>2} {sign[0]:<5} Q{place // 17 + 1}  off {off:+5.2f}  {'special' if place % 17 in special else 'letter '}  {'under its ink' if under else 'beside it'}")

    real = counts(third, row, special)
    real_numbered = counts(third, row, numbered)
    print("\n== as drawn:", real, "| numbered and v only:", real_numbered, f"| groups {len(groups(third))}, groups with yf split {len(groups(split(third)))}, mark signs {sum(1 for item in split(third) if item[0] in MARKS)}")

    print("\n== turns of ring 3 by half a degree (720)")
    tried = [counts(turned(third, half / 2), row, special) for half in range(720)]
    for wording in real:
        spread = Counter(found[wording] for found in tried)
        as_good = [half / 2 for half, found in enumerate(tried) if found[wording] >= real[wording]]
        runs = sum(1 for index, turn in enumerate(as_good) if index == 0 or turn - as_good[index - 1] > 1.5)
        print(f"   {wording:<6} drawn {real[wording]}; turns by count {dict(sorted(spread.items()))}; as good or better at {len(as_good)} turns in {runs} separate places: {as_good[:12]}")

    print(f"\n== units of ring 3 and its gaps dealt again ({SHUFFLES} wheels)")
    rng = random.Random(57)
    dealt = [counts(shuffled(third, rng), row, special) for _ in range(SHUFFLES)]
    for wording in real:
        spread = Counter(found[wording] for found in dealt)
        print(f"   {wording:<6} drawn {real[wording]}; dealt wheels by count {dict(sorted(spread.items()))}; as good or better {sum(1 for found in dealt if found[wording] >= real[wording])} of {SHUFFLES}")

    print("\n== ring 3 as drawn, a random seven of the seventeen places called special (all 19 448)")
    sevens = list(itertools.combinations(range(17), len(special)))
    by_seven = [counts(third, row, set(seven)) for seven in sevens]
    for wording in real:
        spread = Counter(found[wording] for found in by_seven)
        better = sum(1 for found in by_seven if found[wording] > real[wording])
        same = sum(1 for found in by_seven if found[wording] == real[wording])
        print(f"   {wording:<6} drawn {real[wording]}; sevens by count {dict(sorted(spread.items()))}; better {better}, as good {same} of {len(sevens)}")
    fives = list(itertools.combinations(range(17), len(numbered)))
    by_five = [counts(third, row, set(five)) for five in fives]
    for wording in real_numbered:
        better = sum(1 for found in by_five if found[wording] > real_numbered[wording])
        same = sum(1 for found in by_five if found[wording] == real_numbered[wording])
        print(f"   numbered and v only, {wording:<6} drawn {real_numbered[wording]}; better {better}, as good {same} of {len(fives)} fives")

    print("\n== the other way: every special sign of the row and what stands under it in ring 3 (middle of the sign)")
    for index, sign in enumerate(row):
        if index % 17 not in special:
            continue
        angle = middle(sign)
        here = [item for item in split(third) if (angle - item[1]) % 360 <= (item[2] - item[1]) % 360]
        kind = "nothing (a gap)" if not here else ("MARK " if here[0][0] in MARKS else "word ") + here[0][0]
        print(f"   Q{index // 17 + 1} place {index % 17 + 1:>2} {sign[0]:<5} {angle:7.2f}  {kind}")


if __name__ == "__main__":
    main()
