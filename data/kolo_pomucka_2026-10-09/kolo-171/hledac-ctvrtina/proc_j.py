"""
Procedure (j), a try of my own: runs of three words of a ring of the wheel of f57v that a line of f66r
carries in order, and whether such a run starts at a ray of the sign of the line.

Runs      Every three words that follow one another on ring 1, 3 or 4 (marks and single signs between them
          skipped), and every line of the leaf that carries all three in order, each at least CLOSE alike
          (f66r_along_rings.likeness), with other words between allowed.
At        For every such line and run: the angle where the run starts (the end of the item before its first
          word to the start of the first word is the gap it starts in), the signs of the row that stand over
          that gap or over the first word, quarter by quarter, and whether the sign of the line is one of
          them (169 of the leaf is 169v of the row; 195 is tried as 172, a guess of the page).
Against   The signs of the leaf dealt again among its lines: in how many deals as many lines have a run
          starting at a ray of their sign.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_j.py
"""

from __future__ import annotations

import random
import common
import itertools
import statistics
import f66r_along_rings as along
import f57v_virtual_wheel as virtual

CLOSE = 0.75
RUN = 3
ROW_NAMES = {"169": ("169v",), "195": ("172",), "f": ("f", "p"), "p": ("f", "p")}


def main() -> None:
    drawn = common.wheel()
    found = common.items(drawn)
    row = common.row_of(drawn)
    lines = [line for line in common.lines_of_leaf() if line.number]

    carried = []
    for name in common.TEXT_RINGS:
        ring = [item for item in found if item.ring == name]
        words = [place for place, item in enumerate(ring) if item.is_word]
        for at in range(len(words)):
            places = [words[(at + step) % len(words)] for step in range(RUN)]
            run = [ring[place] for place in places]
            before = ring[places[0] - 1]
            over = [sign for sign in row if stands_over(sign, before.end, run[0].end)]
            for line in lines:
                how = in_order(line.words, [item.text for item in run])
                if how:
                    carried.append((line, name, run, over, how))

    print(f"== lines that carry a run of {RUN} words of a ring in order ==")
    for line, name, run, over, how in carried:
        own = any(sign.text in ROW_NAMES.get(line.sign, (line.sign,)) for sign in over)
        print(f"  line {line.number:>2} {line.sign:<4} ring {name[-1]} q{run[0].quarter} from {run[0].start:.0f}: {' '.join(item.text for item in run):<22} {how:<48} the row over its start: {' '.join(sign.text for sign in over)}   {'the sign of the line is there' if own else ''}")

    signs = [line.sign for line in lines]

    def at_own(order: list[str]) -> int:
        return len({line.number for (line, _, _, over, _) in carried if any(sign.text in ROW_NAMES.get(order[line.number - 1], (order[line.number - 1],)) for sign in over)})

    real = at_own(signs)
    counts = []
    for number in range(common.DEALS):
        again = list(signs)
        random.Random(common.SEED + number).shuffle(again)
        counts.append(at_own(again))
    print(f"\n  lines with a run that starts under their own sign: {real} of {len({line.number for line, *_ in carried})} lines that carry a run; signs dealt again usually {statistics.median(counts):g} (as many or more in {sum(count >= real for count in counts)} of {common.DEALS})")


def stands_over(sign: virtual.Standing, start: float, end: float) -> bool:
    """
    Whether the middle of a sign of the row lies over the stretch from one angle to another.
    """
    return (sign.middle - start) % 360 <= (end - start) % 360


def in_order(words: list[str], run: list[str]) -> str:
    for places in itertools.combinations(range(len(words)), len(run)):
        if all(along.likeness(words[place], item) >= CLOSE for place, item in zip(places, run)):
            return "  ".join(f"{words[place]}={item}" for place, item in zip(places, run))
    return ""


if __name__ == "__main__":
    main()
