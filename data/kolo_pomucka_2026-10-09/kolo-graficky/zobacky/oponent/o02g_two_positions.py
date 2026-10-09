"""
Opponent: the two positions of ring 3 taken together. How many of its fourteen mark signs (yf split) stand
within a degree of the middle of a sign of the row the book does not write either as drawn or at one other
turn, the other turn being the one that adds most; the same for rings with the gaps dealt again (order of
the items kept) and with blocks dealt again, each with its own best second turn.
"""

from __future__ import annotations

import numpy
import random
import o02_k1_nulls as nulls
import o02f_other_deals as deals
import opp

DEALS = 300
TURNS = numpy.arange(720) / 2


def hanging(items: list[nulls.Item], middles: numpy.ndarray, special: numpy.ndarray) -> numpy.ndarray:
    """
    For every turn and every mark sign: whether it stands within TIGHT degrees of the middle of a special sign.
    """
    marks = numpy.array([nulls.middle(item) for item in nulls.split(items) if item[0] in nulls.MARKS])
    angles = (marks[None, :] + TURNS[:, None]) % 360
    apart = numpy.abs((angles[:, :, None] - middles[None, None, :] + 180) % 360 - 180)
    nearest = apart.argmin(axis=2)
    near = numpy.take_along_axis(apart, nearest[:, :, None], axis=2)[:, :, 0]
    return (near <= nulls.TIGHT) & special[nearest]


def both(found: numpy.ndarray) -> tuple[int, int, float]:
    union = (found[0][None, :] | found).sum(axis=1)
    union[:6] = found[0].sum()
    union[-6:] = found[0].sum()
    best = int(union.argmax())
    return int(found[0].sum()), int(union[best]), float(TURNS[best])


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    middles = numpy.array([nulls.middle(sign) for sign in row])
    special = numpy.array([sign[0] in opp.SPECIAL for sign in row])
    found = hanging(third, middles, special)
    drawn, union, turn = both(found)
    names = [item[0] for item in nulls.split(third) if item[0] in nulls.MARKS]
    print(f"real ring 3: as drawn {drawn} of {len(names)}; as drawn or at the best other turn ({turn:+.1f}) {union} of {len(names)}")
    at = int(turn * 2)
    print("   as drawn:   " + " ".join(name for name, hit in zip(names, found[0]) if hit))
    print(f"   at {turn:+.1f}:   " + " ".join(name for name, hit in zip(names, found[at]) if hit))
    print("   in neither: " + " ".join(name for name, one, other in zip(names, found[0], found[at]) if not one and not other))
    for name, deal in (("gaps dealt again", deals.gaps_dealt), ("blocks dealt again", deals.blocks_dealt)):
        rng = random.Random(66)
        unions, drawns = [], []
        for _ in range(DEALS):
            one, two, _ = both(hanging(deal(third, rng), middles, special))
            drawns.append(one)
            unions.append(two)
        spread = {value: unions.count(value) for value in sorted(set(unions))}
        print(f"{name}: as drawn or at the ring's own best other turn: {spread}; as many as the real ring or more {sum(1 for value in unions if value >= union)} of {DEALS}")


if __name__ == "__main__":
    main()
