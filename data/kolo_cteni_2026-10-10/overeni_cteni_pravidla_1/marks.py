"""
Shared pieces for checking the reading 'pravidla' of the mark groups of f57v.

A group is a list of signs. A group "reads" under a set of signs (the hub) when it holds exactly one member
of the set. Nulls deal the same signs anew among the same group places. The search for the best set says
what a reader who picks the set after looking can always get.
"""

from __future__ import annotations

import re
import json
import math
import random
import itertools
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
HUB = frozenset({"o", "r", "s"})
VOWEL_LIKE = frozenset({"o", "a", "y"})
MARK_SIGN = re.compile(r"\d+v?|sh|r\?|.")
ATTEMPTS = 100000

Group = list[str]


def mark_groups(ring: list[dict], joined: bool = False) -> list[Group]:
    """
    Mark groups of a ring, in the order they stand, of every size.

    Marks with no word between them are one group. A mark item written as two signs (vs, ar, yf, vo) is a
    group of its own, which is the proposal's step "vs and ar are counted as two groups"; with joined=True
    it stays in the run it stands in.

    Args:
        ring: Items of the ring from pack.json, clockwise from the start bar.
        joined: Keep a two-sign mark item inside its run of marks.

    Returns:
        Groups as lists of signs.
    """
    groups: list[Group] = []
    open_run = False
    for item in ring:
        if item["kind"] != "mark":
            open_run = False
            continue

        signs = MARK_SIGN.findall(item["text"])
        if len(signs) > 1 and not joined:
            groups.append(signs)
            open_run = False
            continue

        if open_run:
            groups[-1].extend(signs)
        else:
            groups.append(signs)
            open_run = True

    return groups


def counted(groups: list[Group]) -> list[Group]:
    """Groups of two or three signs, the only ones the proposal counts."""
    return [g for g in groups if 2 <= len(g) <= 3]


def members(group: Group, hub: frozenset[str]) -> int:
    return sum(sign in hub for sign in group)


def exactly_one(groups: list[Group], hub: frozenset[str]) -> int:
    return sum(members(g, hub) == 1 for g in groups)


def deal(groups: list[Group], rng: random.Random, distinct: bool = False) -> list[Group]:
    """
    The same signs dealt anew among the same group places.

    Args:
        groups: Groups whose signs and sizes are kept.
        rng: Source of the order.
        distinct: Deal again until no group holds one sign twice.

    Returns:
        Dealt groups in the order of the given ones.
    """
    signs = [s for g in groups for s in g]
    for _ in range(ATTEMPTS):
        rng.shuffle(signs)
        dealt, at = [], 0
        for g in groups:
            dealt.append(signs[at : at + len(g)])
            at += len(g)

        if not distinct or all_distinct(dealt):
            return dealt

    raise ValueError(f"no deal with distinct signs in {ATTEMPTS} attempts")


def all_distinct(groups: list[Group]) -> bool:
    return all(len(set(g)) == len(g) for g in groups)


def dealt_share(groups: list[Group], hub: frozenset[str], deals: int, rng: random.Random, distinct: bool = False) -> float:
    """Share of deals in which at least as many groups hold exactly one member of the fixed set."""
    real = exactly_one(groups, hub)
    return sum(exactly_one(deal(groups, rng, distinct), hub) >= real for _ in range(deals)) / deals


def exact_share(groups: list[Group], hub: frozenset[str]) -> float | None:
    """
    Exact share of free deals in which every sign of the set falls into a group of its own.

    That is the share of deals with at least as many groups holding exactly one member, but only when the
    real groups already keep all members apart; otherwise there is no such short count.

    Returns:
        The share, or None when some real group holds two members.
    """
    in_set = sum(members(g, hub) for g in groups)
    if exactly_one(groups, hub) != in_set:
        return None

    ways = [1] + [0] * in_set
    for group in groups:
        for taken in range(in_set, 0, -1):
            ways[taken] += ways[taken - 1] * len(group)

    return ways[in_set] / math.comb(sum(len(g) for g in groups), in_set)


class SetSearch:
    """
    Every set of signs of the allowed sizes, tried on groups over one inventory of signs.
    """

    def __init__(self, inventory: list[str], sizes: range | list[int]) -> None:
        self.inventory = sorted(inventory)
        self.index = {sign: n for n, sign in enumerate(self.inventory)}
        self.sets = [combo for size in sizes for combo in itertools.combinations(range(len(self.inventory)), size)]
        self.matrix = np.zeros((len(self.sets), len(self.inventory)), dtype=np.int16)
        for row, combo in enumerate(self.sets):
            self.matrix[row, list(combo)] = 1

    def scores(self, groups: list[Group]) -> np.ndarray:
        """Number of groups holding exactly one member, for every set."""
        held = np.zeros((len(groups), len(self.inventory)), dtype=np.int16)
        for row, group in enumerate(groups):
            for sign in group:
                held[row, self.index[sign]] += 1

        return ((self.matrix @ held.T) == 1).sum(axis=1)

    def best(self, groups: list[Group]) -> tuple[int, list[tuple[str, ...]]]:
        """The best score and every set that reaches it."""
        scores = self.scores(groups)
        top = int(scores.max())
        winners = [tuple(self.inventory[i] for i in self.sets[row]) for row in np.flatnonzero(scores == top)]
        return top, winners

    def best_score(self, groups: list[Group]) -> int:
        return int(self.scores(groups).max())


def inventory_of(groups: list[Group]) -> list[str]:
    return sorted({s for g in groups for s in g})


def shown(groups: list[Group]) -> str:
    return " | ".join(" ".join(g) for g in groups)
