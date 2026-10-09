"""
Opponent, K1 and K3: the best turn of ring 3. For the ring as drawn and for rings with the units and gaps dealt
again: the greatest count over all 720 turns of (a) first marks of groups and (b) all mark signs (yf split)
standing within TIGHT degrees of the middle of a sign of the row the book does not write. Says how often a
dealt ring has some turn as good as the best turn of the real one, and where the real ring has its best turns.
"""

from __future__ import annotations

import numpy
import random
import o02_k1_nulls as nulls
import opp

SHUFFLES = 300
TURNS = numpy.arange(720) / 2


def best(items: list[nulls.Item], middles: numpy.ndarray, special: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    For every turn the count of first marks of groups (yf split) and of all mark signs within TIGHT degrees
    of the middle of a special sign of the row.
    """
    source = nulls.split(items)
    firsts = numpy.array([nulls.middle(group[0]) for group in nulls.groups(source)])
    every = numpy.array([nulls.middle(item) for item in source if item[0] in nulls.MARKS])
    out = []
    for marks in (firsts, every):
        angles = (marks[None, :] + TURNS[:, None]) % 360
        apart = numpy.abs((angles[:, :, None] - middles[None, None, :] + 180) % 360 - 180)
        nearest = apart.argmin(axis=2)
        near = numpy.take_along_axis(apart, nearest[:, :, None], axis=2)[:, :, 0]
        out.append(((near <= nulls.TIGHT) & special[nearest]).sum(axis=1))
    return out[0], out[1]


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    middles = numpy.array([nulls.middle(sign) for sign in row])
    special = numpy.array([sign[0] in opp.SPECIAL for sign in row])
    firsts, every = best(third, middles, special)
    print(f"real ring 3, first marks of groups (yf split): drawn {firsts[0]}, best {firsts.max()} at turns {list(TURNS[firsts == firsts.max()])}")
    print(f"real ring 3, all mark signs (14): drawn {every[0]}, best {every.max()} at turns {list(TURNS[every == every.max()])}; turns with 7 or more: {list(TURNS[every >= 7])}")
    rng = random.Random(66)
    best_firsts, best_every = [], []
    for _ in range(SHUFFLES):
        one, other = best(nulls.shuffled(third, rng), middles, special)
        best_firsts.append(int(one.max()))
        best_every.append(int(other.max()))
    for name, found, real in (("first marks", best_firsts, int(firsts.max())), ("all mark signs", best_every, int(every.max()))):
        spread = {count: found.count(count) for count in sorted(set(found))}
        print(f"dealt rings, best turn of each, {name}: {spread}; as good as the real best ({real}) or better: {sum(1 for count in found if count >= real)} of {SHUFFLES}")


if __name__ == "__main__":
    main()
