"""
Opponent: the count of o02g (marks hanging as drawn or at the best other turn) in less friendly wordings:
vo read as two marks, a tolerance of three quarters of a degree, both, and the items as the table has them.
"""

from __future__ import annotations

import numpy
import random
import o02_k1_nulls as nulls
import o02f_other_deals as deals
import o02g_two_positions as two
import opp

DEALS = 200
VO = (("v", 173.20, 176.90), ("o", 177.40, 179.45))
VARIANTS = (
    ("yf and vo split, 1.0 deg", {"yf": nulls.SPLIT["yf"], "vo": VO}, 1.0),
    ("yf split, 0.75 deg", {"yf": nulls.SPLIT["yf"]}, 0.75),
    ("yf and vo split, 0.75 deg", {"yf": nulls.SPLIT["yf"], "vo": VO}, 0.75),
    ("nothing split, 1.0 deg", {}, 1.0),
    ("yf split, 1.25 deg", {"yf": nulls.SPLIT["yf"]}, 1.25),
)


def main() -> None:
    wheel = opp.wheel()
    row = [(item.text, item.start, item.end) for item in wheel.standing(opp.ROW)]
    third = [(item.text, item.start, item.end) for item in wheel.standing(nulls.THIRD)]
    middles = numpy.array([nulls.middle(sign) for sign in row])
    special = numpy.array([sign[0] in opp.SPECIAL for sign in row])
    for name, split, tight in VARIANTS:
        nulls.SPLIT, nulls.TIGHT = split, tight
        found = two.hanging(third, middles, special)
        drawn, union, turn = two.both(found)
        said = [f"{name} ({found.shape[1]} marks): drawn {drawn}, drawn or best other turn ({turn:+.1f}) {union}"]
        for deal_name, deal in (("gaps", deals.gaps_dealt), ("blocks", deals.blocks_dealt)):
            rng = random.Random(66)
            unions = [two.both(two.hanging(deal(third, rng), middles, special))[1] for _ in range(DEALS)]
            ranked = sorted(unions)
            said.append(f"{deal_name}: median {ranked[len(ranked) // 2]}, most {ranked[-1]}, as many or more {sum(1 for value in unions if value >= union)} of {DEALS}")
        print("; ".join(said))


if __name__ == "__main__":
    main()
