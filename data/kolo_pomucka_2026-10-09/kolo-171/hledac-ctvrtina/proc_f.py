"""
Procedure (f), tries of my own: what is done with a line of f66r once its sign has named a quarter of the
wheel of f57v (the hypothesis of trial 7)?

Across    The operation of RemoteFox taken as the step to do: from the sign under its numbered sign of the
          row a line through the centre; where it ends, the rings are read on (clockwise and against the
          clock) and the first AHEAD words of the line are set against the first AHEAD words of the ring,
          word against word. A line fits when TWO of them are at least CLOSE alike on one ring. Beside it
          the same without crossing the centre (read on from the sign itself).
Ray       The first word of the line against the words that stand on a ray of its sign: every place of the
          sign in the row and by itself on rings 1, 3 and 4 (all 32 lines, the hypothesis is not needed).
          A line fits when a word on such a ray is at least CLOSE alike to its first word.
Beside    Two words of a line side by side that are two items of the wheel on one ray in different rings
          (qokar sheky of line 5): where such rays lie, and whether in the quarter of the line.
Dress     The two loose forms that can be read off a quarter put together: f or p (the ninth place of the
          row) and ch or sh (what the rings of the quarter write, proc_b). For every line how many of the
          two lean the way of its quarter.

Counts against the quarters (or signs) dealt again among the lines.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_f.py
"""

from __future__ import annotations

import random
import common
import proc_b
import proc_e
import statistics
import f66r_along_rings as along
import f57v_virtual_wheel as virtual

CLOSE = 0.75
AHEAD = 3
TWO = 2
REACH = 3.0
UNDER = {"s": ("prstenec4", 1), "y": ("prstenec4", 2), "sh": ("prstenec3", 3), "o": ("prstenec1", 4), "l": ("prstenec4", 4), "d": ("prstenec4", 1), "f": ("prstenec4", 1)}
NUMBERED_PLACE = {"s": 14, "y": 14, "sh": 14, "o": 14, "l": 14, "d": 10, "f": 13}
WAYS = {"clockwise": 1, "against the clock": -1}
QUARTERS = range(1, common.QUARTERS + 1)


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    every = common.lines_of_leaf()
    lines = common.determined(every)

    across(found, lines)
    on_ray(drawn, found, [line for line in every if line.number])
    beside(found, lines)
    dress(found, lines)


def across(found: list[common.Item], lines: list[common.TextLine]) -> None:
    spots = {sign: spot_of(found, sign) for sign in UNDER}
    print("== the sign under its numbered sign, and where a line from it through the centre ends ==")
    for sign, spot in spots.items():
        there = [f"ring {item.ring[-1]} {item.text}" for item in found if covers(item, (spot.middle + 180) % 360)]
        print(f"  {sign:<3} ring {spot.ring[-1]} q{spot.quarter} at {spot.middle:.0f}   across: {(spot.middle + 180) % 360:.0f}   there: {', '.join(there) or '-'}")
    print()

    for said, turn in (("across the centre", 180), ("from the sign itself", 0)):
        table = {}
        print(f"== read on {said}: the first {AHEAD} words of the line against the first {AHEAD} of a ring ==")
        for line in lines:
            for sign, spot in spots.items():
                table[line.number, sign] = best_reading(found, (spot.middle + turn) % 360, line.words)
            count, how = table[line.number, line.sign]
            others = sorted((table[line.number, sign][0] for sign in spots if sign != line.sign), reverse=True)
            print(f"  line {line.number:>2} {line.sign:<3} own {count}  the other signs {' '.join(str(other) for other in others)}   {how if count else ''}")
        signs = [line.sign for line in lines]
        real = sum(table[line.number, sign][0] >= TWO for line, sign in zip(lines, signs))
        counts = []
        for number in range(common.DEALS):
            again = list(signs)
            random.Random(common.SEED + number).shuffle(again)
            counts.append(sum(table[line.number, sign][0] >= TWO for line, sign in zip(lines, again)))
        print(f"  fits at {real} of {len(lines)}; signs dealt again usually {statistics.median(counts):g} (as many or more in {sum(count >= real for count in counts)} of {common.DEALS})\n")


def spot_of(found: list[common.Item], sign: str) -> common.Item:
    ring, quarter = UNDER[sign]
    return next(item for item in found if item.ring == ring and item.quarter == quarter and item.text == sign and item.place == NUMBERED_PLACE[sign])


def covers(item: common.Item, angle: float) -> bool:
    return (angle - item.start + REACH) % 360 <= (item.end - item.start) % 360 + 2 * REACH


def best_reading(found: list[common.Item], angle: float, words: list[str]) -> tuple[int, str]:
    """
    The most of the first AHEAD words of a line that are, word against word, the first AHEAD words of one
    ring read on from an angle, either way round; and how.
    """
    best = (0, "")
    for name in common.TEXT_RINGS:
        ring = [item for item in found if item.ring == name and item.is_word]
        for said, way in WAYS.items():
            if way > 0:
                ahead = sorted(ring, key=lambda item: (item.end - angle) % 360)[:AHEAD]
            else:
                ahead = sorted(ring, key=lambda item: (angle - item.start) % 360)[:AHEAD]
            alike = [f"{word}={item.text}" for word, item in zip(words, ahead) if along.likeness(word, item.text) >= CLOSE]
            if len(alike) > best[0]:
                best = (len(alike), f"ring {name[-1]} {said}: {' '.join(item.text for item in ahead)}   ({' '.join(alike)})")
    return best


def on_ray(drawn: virtual.Wheel, found: list[common.Item], lines: list[common.TextLine]) -> None:
    row = common.row_of(drawn)
    signs = [line.sign for line in lines]
    rays = {sign: rays_of(row, found, sign) for sign in dict.fromkeys(signs)}
    words = [item for item in found if item.is_word]
    alike = {}
    for line in lines:
        for sign, angles in rays.items():
            alike[line.number, sign] = sorted({f"{item.text} (ring {item.ring[-1]}, q{item.quarter}, {said})" for said, angle in angles for item in words if covers(item, angle) and along.likeness(line.words[0], item.text) >= CLOSE})

    print("== the first word of the line and the words on the rays of its sign ==")
    for line in lines:
        print(f"  line {line.number:>2} {line.sign:<4} {line.words[0]:<12} {'; '.join(alike[line.number, line.sign]) or '-'}")
    real = sum(bool(alike[line.number, sign]) for line, sign in zip(lines, signs))
    counts = []
    for number in range(common.DEALS):
        again = list(signs)
        random.Random(common.SEED + number).shuffle(again)
        counts.append(sum(bool(alike[line.number, sign]) for line, sign in zip(lines, again)))
    print(f"  fits at {real} of {len(lines)}; signs dealt again usually {statistics.median(counts):g} (as many or more in {sum(count >= real for count in counts)} of {common.DEALS})\n")


def rays_of(row: list[virtual.Standing], found: list[common.Item], sign: str) -> list[tuple[str, float]]:
    wanted = virtual.LOOKED_FOR.get(sign, (sign,))
    in_row = [(f"row q{place // common.QUARTER + 1}", item.middle) for place, item in enumerate(row) if item.text in wanted]
    alone = [(f"ring {item.ring[-1]} q{item.quarter}", item.middle) for item in found if item.text == sign]
    return in_row + alone


def beside(found: list[common.Item], lines: list[common.TextLine]) -> None:
    words = [item for item in found if item.is_word]
    table = {}
    print("== two words of a line side by side that are two items of the wheel on one ray, in different rings ==")
    for line in lines:
        seen = []
        for one, other in zip(line.words, line.words[1:]):
            for item in words:
                for facing in words:
                    if item.ring == facing.ring or not on_one_ray(item, facing):
                        continue

                    if along.likeness(one, item.text) >= CLOSE and along.likeness(other, facing.text) >= CLOSE:
                        seen.append((item.quarter, f"{one} {other} = {item.text} (ring {item.ring[-1]}) {facing.text} (ring {facing.ring[-1]}) q{item.quarter}"))
        for quarter in QUARTERS:
            table[line.number, quarter] = sum(1 for where, _ in seen if where == quarter)
        print(f"  line {line.number:>2} {line.sign:<3} q{line.quarters[0]}  " + " ".join(f"{table[line.number, quarter]:>2}" for quarter in QUARTERS) + "  " + "; ".join(dict.fromkeys(how for _, how in seen)))
    print(f"  in the quarter of the line: {common.said(lines, lambda line, quarter: table[line.number, quarter] > 0)}\n")


def on_one_ray(item: common.Item, facing: common.Item) -> bool:
    return (facing.start - item.start) % 360 <= (item.end - item.start) % 360 or (item.start - facing.start) % 360 <= (facing.end - facing.start) % 360


def dress(found: list[common.Item], lines: list[common.TextLine]) -> None:
    one, other = proc_b.VARIANTS["ch or sh"]
    leans = {quarter: proc_b.leaning(proc_b.texts_of_quarter(found, quarter, True), one, other) for quarter in QUARTERS}
    print("== the dress of the quarter: f or p by its half, ch or sh by what its rings write ==")

    def looped(line: common.TextLine, quarter: int) -> int:
        letter = proc_e.letter_of_line(line)
        return int(bool(letter) and letter == proc_e.HALF[quarter])

    def benched(line: common.TextLine, quarter: int) -> int:
        return int(proc_b.leans_alike(proc_b.leaning(line.words, one, other), leans[quarter]))

    def both(line: common.TextLine, quarter: int) -> int:
        return looped(line, quarter) + benched(line, quarter)

    for line in lines:
        own = line.quarters[0]
        letter = proc_e.letter_of_line(line) or "-"
        bench = proc_b.leaning(line.words, one, other)
        print(f"  line {line.number:>2} {line.sign:<3} q{own}  writes {letter} (half {proc_e.HALF[own]})  ch to sh {bench[0]} to {bench[1]} (quarter {leans[own][0]} to {leans[own][1]})   {'f/p ' if looped(line, own) else ''}{'ch/sh' if benched(line, own) else ''}")
    for said, count in (("f or p", looped), ("ch or sh", benched), ("the two together (a line counts once for each)", both)):
        print(f"  {said}: {common.said(lines, count)}")


if __name__ == "__main__":
    main()
