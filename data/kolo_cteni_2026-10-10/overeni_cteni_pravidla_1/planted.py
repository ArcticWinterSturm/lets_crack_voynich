"""
Power of the control "set picked after looking": would it see a real rule of this kind in fifteen groups?

Planted groups: fourteen pairs and one triple from the wheel's own marks, every group holding exactly one of
o / r / s (drawn 7 : 3 : 3 as on the wheel) and otherwise signs outside the set (d l v y a f m k, drawn
3 3 3 3 2 2 1 1), no sign twice in a group. With exceptions, that many groups hold no sign of the set, as
l m and y f do on the wheel. Each planted set of groups is then treated as the wheel was: best set of three
signs, and the share of deals of its own signs in which some set of three does as well.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import sys
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from marks import deal
from marks import Group
from marks import SetSearch
from marks import inventory_of

PLANTS = 100
DEALS = 1000
SIZES = [2] * 14 + [3]
SET_SIGNS = {"o": 7, "r": 3, "s": 3}
OTHER_SIGNS = {"d": 3, "l": 3, "v": 3, "y": 3, "a": 2, "f": 2, "m": 1, "k": 1}


def main() -> None:
    rng = random.Random(3)
    for exceptions in (0, 1, 2, 3):
        for distinct in (False, True):
            shares = sorted(share_of_one_plant(exceptions, distinct, rng) for _ in range(PLANTS))
            seen = sum(share <= 0.05 for share in shares)
            kind = "no sign twice in a group" if distinct else "dealt freely"
            print(f"planted rule with {exceptions} groups outside it, {kind}: median share {shares[PLANTS // 2]:.3f}, from {shares[0]:.3f} to {shares[-1]:.3f}; seen at 5 % in {seen} of {PLANTS} plants")


def share_of_one_plant(exceptions: int, distinct: bool, rng: random.Random) -> float:
    groups = planted(exceptions, rng)
    search = SetSearch(inventory_of(groups), [3])
    real = search.best_score(groups)
    return sum(search.best_score(deal(groups, rng, distinct)) >= real for _ in range(DEALS)) / DEALS


def planted(exceptions: int, rng: random.Random) -> list[Group]:
    outside = set(rng.sample(range(len(SIZES)), exceptions))
    groups = []
    for place, size in enumerate(SIZES):
        others = size if place in outside else size - 1
        group = different_signs(OTHER_SIGNS, others, rng)
        if place not in outside:
            group.append(rng.choices(list(SET_SIGNS), list(SET_SIGNS.values()))[0])

        rng.shuffle(group)
        groups.append(group)

    return groups


def different_signs(weights: dict[str, int], count: int, rng: random.Random) -> Group:
    drawn: Group = []
    while len(drawn) < count:
        sign = rng.choices(list(weights), list(weights.values()))[0]
        if sign not in drawn:
            drawn.append(sign)

    return drawn


if __name__ == "__main__":
    main()
