"""
Procedure (i), a try of my own: the ruler. The sign of a line of f66r stands under a numbered sign of the row
of the wheel of f57v (the hypothesis of trial 7); a ruler laid from it through the centre has two ends, and
the line is written from the words that stand at the two ends.

Rulers    For every sign of the hypothesis (s, y, sh, o, l under 171; d under 169, f under 170) the angle of
          the sign and the angle across the centre, and the words of rings 1, 3 and 4 whose ink comes
          within SPAN degrees of either end.
Lines     For every line whose sign names a ruler: how many of its words are at least CLOSE alike to a word
          of each ruler (f66r_along_rings.likeness; k and t, p and f, ch and sh count as one). A line fits
          when its own ruler gives more than each ruler that is not the same line on the wheel (rulers less
          than SAME degrees apart are one line: s with sh, and y with o and l).
Both      The same with the two ends counted apart: lines that have a word from each end of their ruler.

Against it the signs dealt again among the lines. The same for SPANS of the window.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_i.py
"""

from __future__ import annotations

import random
import common
import statistics
import f66r_along_rings as along

CLOSE = 0.75
SPANS = (8, 12, 18)
SAME = 12
UNDER = {"s": ("prstenec4", 1, 14), "y": ("prstenec4", 2, 14), "sh": ("prstenec3", 3, 14), "o": ("prstenec1", 4, 14), "l": ("prstenec4", 4, 14), "d": ("prstenec4", 1, 10), "f": ("prstenec4", 1, 13)}


def main() -> None:
    found = common.items(common.wheel())
    lines = common.determined(common.lines_of_leaf())
    angles = {sign: next(item.middle for item in found if item.ring == ring and item.quarter == quarter and item.place == place and item.text == sign) for sign, (ring, quarter, place) in UNDER.items()}
    for span in SPANS:
        ends = {sign: (near(found, angle, span), near(found, (angle + 180) % 360, span)) for sign, angle in angles.items()}
        print(f"==== the window {span} degrees to each side ====")
        for sign, (here, across) in ends.items():
            print(f"  {sign:<3} at {angles[sign]:5.1f}: {' '.join(here) or '-':<40} across: {' '.join(across) or '-'}")

        table = {(line.number, sign): (alike(line, here), alike(line, across)) for line in lines for sign, (here, across) in ends.items()}
        print("  -- lines --")
        for line in lines:
            here, across = table[line.number, line.sign]
            others = "  ".join(f"{sign}:{len(table[line.number, sign][0]) + len(table[line.number, sign][1])}" for sign in UNDER)
            print(f"  line {line.number:>2} {line.sign:<3} own {len(here) + len(across)} ({'fits' if fits(table, angles, line, line.sign) else '-':<4})  {others}   here: {' '.join(here) or '-'}   across: {' '.join(across) or '-'}")

        signs = [line.sign for line in lines]
        for said, count in (("own ruler gives more than every other line across the wheel", lambda line, sign: fits(table, angles, line, sign)), ("a word from each end of the ruler", lambda line, sign: bool(table[line.number, sign][0]) and bool(table[line.number, sign][1]))):
            real = sum(count(line, sign) for line, sign in zip(lines, signs))
            counts = []
            for number in range(common.DEALS):
                again = list(signs)
                random.Random(common.SEED + number).shuffle(again)
                counts.append(sum(count(line, sign) for line, sign in zip(lines, again)))
            print(f"  {said}: fits at {real} of {len(lines)}; signs dealt again usually {statistics.median(counts):g} (as many or more in {sum(found >= real for found in counts)} of {common.DEALS})")
        print()


def near(found: list[common.Item], angle: float, span: float) -> list[str]:
    """
    The words whose ink comes within span degrees of an angle, in the order of the rings.
    """
    return [item.text for item in found if item.is_word and (angle - item.start + span) % 360 <= (item.end - item.start) % 360 + 2 * span]


def alike(line: common.TextLine, words: list[str]) -> list[str]:
    return list(dict.fromkeys(f"{word}={item}" for word in line.words for item in words if along.likeness(word, item) >= CLOSE))


def fits(table: dict[tuple[int, str], tuple[list[str], list[str]]], angles: dict[str, float], line: common.TextLine, sign: str) -> bool:
    own = sum(len(end) for end in table[line.number, sign])
    others = [sum(len(end) for end in table[line.number, other]) for other in angles if not same_line(angles[sign], angles[other])]
    return own > 0 and all(own > other for other in others)


def same_line(one: float, other: float) -> bool:
    apart = abs((one - other + 90) % 180 - 90)
    return apart <= SAME


if __name__ == "__main__":
    main()
