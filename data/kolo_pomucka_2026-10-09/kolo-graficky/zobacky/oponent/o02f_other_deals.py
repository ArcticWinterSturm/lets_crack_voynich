"""
Opponent, K1: the control of dealt rings done in two gentler ways, so that two groups of marks never merge:
  gaps    the items of ring 3 keep their order and widths, only the gaps between them are dealt again
  blocks  blocks (a group of marks with the words up to the next group) and the gaps are dealt again
For each: the counts of the four wordings on DEALS rings without turning, against the ring as drawn.
"""

from __future__ import annotations

import random
import o02_k1_nulls as nulls
import opp
from collections import Counter

DEALS = 1000


def gaps_dealt(items: list[nulls.Item], rng: random.Random) -> list[nulls.Item]:
    gaps = [(items[(index + 1) % len(items)][1] - item[2]) % 360 for index, item in enumerate(items)]
    rng.shuffle(gaps)
    out: list[nulls.Item] = []
    at = items[0][1]
    for (text, start, end), gap in zip(items, gaps):
        out.append((text, at % 360, (at + (end - start) % 360) % 360))
        at = out[-1][2] + gap
    return out


def blocks_dealt(items: list[nulls.Item], rng: random.Random) -> list[nulls.Item]:
    blocks: list[list[nulls.Item]] = []
    last_was_mark = False
    for item in items:
        mark = item[0] in nulls.MARKS
        if not blocks or (mark and not last_was_mark):
            blocks.append([item])
        else:
            blocks[-1].append(item)
        last_was_mark = mark
    gaps = [(blocks[(index + 1) % len(blocks)][0][1] - block[-1][2]) % 360 for index, block in enumerate(blocks)]
    rng.shuffle(blocks)
    rng.shuffle(gaps)
    out: list[nulls.Item] = []
    at = items[0][1]
    for block, gap in zip(blocks, gaps):
        base = block[0][1]
        for text, start, end in block:
            out.append((text, (at + (start - base) % 360) % 360, (at + (end - base) % 360) % 360))
        at = out[-1][2] + gap
    return out


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    special = {index for index in range(17) if row[index][0] in opp.SPECIAL}
    real = nulls.counts(third, row, special)
    print("as drawn:", real)
    for name, deal in (("gaps", gaps_dealt), ("blocks", blocks_dealt)):
        rng = random.Random(57)
        found = [nulls.counts(deal(third, rng), row, special) for _ in range(DEALS)]
        for wording in real:
            spread = Counter(one[wording] for one in found)
            print(f"   {name:<6} {wording:<6} dealt {dict(sorted(spread.items()))}; as good or better {sum(1 for one in found if one[wording] >= real[wording])} of {DEALS}")


if __name__ == "__main__":
    main()
