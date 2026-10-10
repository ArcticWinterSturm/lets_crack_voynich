"""
A test without the text: does the column of signs on f66r list pairs 'row sign over ring-4 sign' that
are true at ONE position of the two wheels?

A pair = two signs that stand one under the other in the column (the upper one looked up in the row,
the lower one on ring 4; air counts as the item aiin, p as f, 195 as 172). Two readings of which
signs make pairs: neighbours inside one block of the project reading, or every two neighbours of the
whole column of 34 signs.
A pair holds at a turn when some copy of the row sign stands over an item of ring 4 that reads the
lower sign (first: only its first occurrence; any: any occurrence).
Number: the largest count of pairs that hold at one and the same turn, the turn scanned
(count geometry: one quarter in steps of 0.05 row cell; angle geometry: the full turn in steps of 0.5 degree).
Null b: the 34 signs dealt anew among the places of the column. Null c: ring 4 dealt anew.

Run: python3 aligned_pairs.py [draws]
"""

from __future__ import annotations

import sys
import random
from common import PACK
from wheel import Wheel, PLACE, CELLS, ROW_MIDDLE, ITEM_AT

AS_INNER = {"air": "aiin", "p": "f", "195": "172", "169": "169v"}
AS_OUTER = {"195": "172"}


def column() -> list[list[str]]:
    return [[line["sign"] for line in block["lines"]] for block in PACK["leaf_project"]]


def pairs_of(blocks: list[list[str]], reading: str) -> list[tuple[str, str]]:
    if reading == "blocks":
        raw = [(block[at], block[at + 1]) for block in blocks for at in range(len(block) - 1)]
    else:
        flat = [sign for block in blocks for sign in block]
        raw = list(zip(flat, flat[1:]))
    return [(AS_OUTER.get(upper, upper), AS_INNER.get(lower, lower)) for upper, lower in raw]


def best_turn(wheel: Wheel, pairs: list[tuple[str, str]], geometry: str, occurrence: str) -> tuple[int, float, list]:
    """
    The turn at which most pairs hold, and which.
    """
    texts = wheel.texts["ring4"]
    usable = []
    for upper, lower in pairs:
        if upper not in PLACE:
            continue

        cells = wheel.every("ring4", lower)
        if occurrence == "first" and cells:
            cells = frozenset([min(cells)])
        if cells:
            usable.append((PLACE[upper], cells, (upper, lower)))
    top = (0, 0.0, [])
    if geometry == "count":
        steps = [step * 0.05 for step in range(340)]
        for shift in steps:
            turn = shift / 68
            holding = []
            for place, cells, pair in usable:
                for quarter in range(4):
                    cell = int((((quarter * 17 + place + 0.5) / 68 - turn) % 1.0) * 36) % 36
                    if cell and cell - 1 in cells:
                        holding.append(pair)
                        break
            if len(holding) > top[0]:
                top = (len(holding), shift, holding)
        return top

    table = ITEM_AT["ring4"]
    for half in range(720):
        turn = half / 2
        holding = []
        for place, cells, pair in usable:
            for quarter in range(4):
                item = table[int(round(((ROW_MIDDLE[quarter * 17 + place] - turn) % 360) * 10)) % 3600]
                if item in cells:
                    holding.append(pair)
                    break
        if len(holding) > top[0]:
            top = (len(holding), turn, holding)
    return top


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    rng = random.Random(34)
    wheel = Wheel()
    blocks = column()
    flat = [sign for block in blocks for sign in block]
    print("the column:", " | ".join(" ".join(block) for block in blocks))
    for reading in ("blocks", "neighbours"):
        pairs = pairs_of(blocks, reading)
        for geometry in ("count", "angle"):
            for occurrence in ("first", "any"):
                real, turn, holding = best_turn(wheel, pairs, geometry, occurrence)
                usable = sum(upper in PLACE and bool(wheel.every("ring4", lower)) for upper, lower in pairs)
                beaten_b = beaten_c = 0
                mean_b = mean_c = 0.0
                for _ in range(draws):
                    mixed = flat[:]
                    rng.shuffle(mixed)
                    dealt_blocks, at = [], 0
                    for block in blocks:
                        dealt_blocks.append(mixed[at:at + len(block)])
                        at += len(block)
                    score = best_turn(wheel, pairs_of(dealt_blocks, reading), geometry, occurrence)[0]
                    beaten_b += score >= real
                    mean_b += score / draws
                    score = best_turn(wheel.dealt(rng, ("ring4",)), pairs, geometry, occurrence)[0]
                    beaten_c += score >= real
                    mean_c += score / draws
                unit = "row cells" if geometry == "count" else "degrees"
                print(f"{reading:10s} {geometry:5s} {occurrence:5s}: {real} of {usable} usable pairs hold at one turn ({turn:.2f} {unit}): {' '.join(upper + '|' + lower for upper, lower in holding)}")
                print(f"{'':24s} null b: mean {mean_b:.2f} share {beaten_b / draws:.3f}   null c: mean {mean_c:.2f} share {beaten_c / draws:.3f}", flush=True)


if __name__ == "__main__":
    main()
