"""
Statistics that take the position in the quire off, and plants with a value of their own for every page.

Link of two page quantities with the position taken off:
  residual_link    both quantities minus the mean of their group (a bifolium: all its pages), the correlation of the
                   residuals; null: one of them dealt anew among the pages of its group; p one sided (a positive link).
  difference_link  per leaf the difference recto - verso of both quantities, the correlation of the differences through
                   the origin (the sign of a difference is a convention); null: the signs of one quantity's differences
                   flipped at random; p one sided.
  shift_link       the correlation over pages inside a quire (quire means off), null: one quantity shifted in a circle
                   along the order of the quire's pages, every combination of shifts of the quires (neighbouring pages
                   stay neighbours); p one sided, exact over the combinations, the unshifted one among them.
Mirror with the order kept:
  shift_mirror     bifolio_common's statistic (the mean product of conjugate leaves standardised inside the quire) with
                   the leaves' values shifted in a circle along the order of the quire's leaves, every combination.
                   A quire of L leaves in nested bifolia has L / 2 different pairings under the shifts (a shift by
                   L / 2 gives the same pairs), so the least p is 1 / the product of L / 2 over the quires.
Plants:
  planted_values   every page gets its own shift (a number); `sh` <-> `ch`, `ain` <-> `aiin` or `t` <-> `k` rewritten
                   in the share of units that moves the page's quantity by about the shift.
"""

from __future__ import annotations

import math
import random
import itertools
import collections
from dataclasses import replace
from dataclasses import dataclass

import numpy as np

import bifolio_common as common

MOVES = {
    "ch": ("sh", "ch", ("ch", "sh")),
    "i": ("ain", "aiin", ("ain", "aiin", "aiiin")),
    "k": ("t", "k", ("k", "t")),
}


@dataclass(frozen=True)
class Link:
    r: float
    p: float
    n: int
    nulls: int


def residual_link(
    groups: list[tuple[np.ndarray, np.ndarray]], rng: np.random.Generator, draws: int = common.DRAWS
) -> Link:
    """The correlation of two quantities inside the groups, group means off, against one dealt anew inside its group."""
    centred = [(x - x.mean(), y - y.mean()) for x, y in groups if len(x) >= 2]
    n = sum(len(x) for x, _ in centred)
    scale = math.sqrt(sum(float((x * x).sum()) for x, _ in centred) * sum(float((y * y).sum()) for _, y in centred))
    if not centred or scale == 0:
        return Link(math.nan, math.nan, n, 0)

    observed = sum(float((x * y).sum()) for x, y in centred) / scale
    null = np.zeros(draws)
    for x, y in centred:
        order = np.argsort(rng.random((draws, len(y))), axis=1)
        null += (x[None, :] * y[order]).sum(axis=1)

    return Link(observed, upper_p(null / scale, observed, draws), n, draws)


def difference_link(dx: np.ndarray, dy: np.ndarray, rng: np.random.Generator, draws: int = common.DRAWS) -> Link:
    """The correlation through the origin of two sets of differences, against the signs of one flipped at random."""
    scale = math.sqrt(float((dx * dx).sum()) * float((dy * dy).sum()))
    if len(dx) < 3 or scale == 0:
        return Link(math.nan, math.nan, len(dx), 0)

    observed = float((dx * dy).sum()) / scale
    signs = rng.choice((-1.0, 1.0), size=(draws, len(dx)))
    null = (signs * (dx * dy)[None, :]).sum(axis=1) / scale
    return Link(observed, upper_p(null, observed, draws), len(dx), draws)


def upper_p(null: np.ndarray, observed: float, draws: int) -> float:
    return (1 + int(np.sum(null >= observed - 1e-12))) / (1 + draws)


def shift_link(groups: list[tuple[np.ndarray, np.ndarray]]) -> Link:
    """
    The correlation of two quantities over the pages of the quires (in order, quire means off) against one of them
    shifted in a circle inside its quire, every combination of the quires' shifts; p = the share of the combinations
    (the unshifted one among them) with a correlation at least the observed one.
    """
    centred = [(x - x.mean(), y - y.mean()) for x, y in groups]
    scale = math.sqrt(sum(float((x * x).sum()) for x, _ in centred) * sum(float((y * y).sum()) for _, y in centred))
    if not centred or scale == 0:
        return Link(math.nan, math.nan, sum(len(x) for x, _ in centred), 0)

    per_quire = [np.array([float((x * np.roll(y, s)).sum()) for s in range(len(y))]) for x, y in centred]
    sums = combined(per_quire) / scale
    observed = sum(float(found[0]) for found in per_quire) / scale
    return Link(observed, float(np.mean(sums >= observed - 1e-12)), sum(len(x) for x, _ in centred), len(sums))


def combined(per_quire: list[np.ndarray]) -> np.ndarray:
    """Every sum of one entry from each array."""
    out = np.zeros(1)
    for found in per_quire:
        out = (out[:, None] + found[None, :]).reshape(-1)

    return out


def ordered_quires(
    bifolia: dict[str, list[tuple[common.Leaf, common.Leaf]]],
    values: common.Column,
    order: dict[str, int],
    min_bifolia: int = common.MIN_BIFOLIA,
) -> dict[str, tuple[np.ndarray, list[tuple[int, int]], list[common.Leaf]]]:
    """
    Quire -> (the values of the leaves of its complete bifolia in the order of the book, the pairs of places that are
    conjugate, the leaves), for the quires that keep at least `min_bifolia` bifolia.
    """
    out = {}
    for quire, pairs in bifolia.items():
        kept = [pair for pair in pairs if all(math.isfinite(common.leaf_value(leaf, values)) for leaf in pair)]
        if len(kept) < min_bifolia:
            continue

        leaves = sorted((leaf for pair in kept for leaf in pair), key=lambda leaf: order[leaf.pages[0]])
        place = {leaf: at for at, leaf in enumerate(leaves)}
        found = np.array([common.leaf_value(leaf, values) for leaf in leaves])
        out[quire] = (found, [(place[a], place[b]) for a, b in kept], leaves)

    return out


def shift_mirror(quires: dict[str, tuple[np.ndarray, list[tuple[int, int]], list]]) -> tuple[float, float, int, float]:
    """
    The mirror statistic against the leaves' values shifted in a circle inside every quire.

    Returns:
        r, the exact p over every combination of shifts, the number of combinations, the least p that can be reached
        (the share of the combinations that give the observed pairing itself).
    """
    if not quires:
        return math.nan, math.nan, 0, math.nan

    per_quire = []
    bifolia = 0
    for values, pairs, _ in quires.values():
        z = common.standardised(values)
        first = np.array([a for a, _ in pairs])
        second = np.array([b for _, b in pairs])
        per_quire.append(np.array([float((np.roll(z, s)[first] * np.roll(z, s)[second]).sum()) for s in range(len(z))]))
        bifolia += len(pairs)

    sums = combined(per_quire) / bifolia
    observed = sum(float(found[0]) for found in per_quire) / bifolia
    least = math.prod(least_share(len(values), pairs) for values, pairs, _ in quires.values())
    return observed, float(np.mean(sums >= observed - 1e-12)), len(sums), least


def least_share(leaves: int, pairs: list[tuple[int, int]]) -> float:
    """The share of the circular shifts of a quire that give its own pairing back."""
    own = {frozenset(pair) for pair in pairs}
    same = sum({frozenset(((a + s) % leaves, (b + s) % leaves)) for a, b in pairs} == own for s in range(leaves))
    return same / leaves


def planted_values(
    pages: list[common.PageText],
    shift_of: dict[str, float],
    quire_of: dict[str, str],
    family: str,
    rng: random.Random,
) -> list[common.PageText]:
    """
    Every page rewritten so that its quantity moves by about its own shift: each unit that can move (to the other form
    of its family, MOVES) does so with the chance |shift| / (the quire's share of such units), at most 1.
    """
    low, high, units = MOVES[family]
    share: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for page in pages:
        share[quire_of[page.name]].update(u for t in page.tokens for u in t.units if u in units)

    out = []
    for page in pages:
        seen = share[quire_of[page.name]]
        shift = shift_of.get(page.name, 0.0)
        source, target = (low, high) if shift > 0 else (high, low)
        chance = min(1.0, abs(shift) * sum(seen.values()) / max(seen[source], 1))
        tokens = tuple(
            common.Token(tuple(target if u == source and rng.random() < chance else u for u in t.units), t.first_line)
            for t in page.tokens
        )
        out.append(replace(page, tokens=tokens))

    return out


def arc_of(bifolia: dict[str, list[tuple[common.Leaf, common.Leaf]]]) -> dict[str, float]:
    """Page -> -1 on the outermost and the innermost bifolium of its quire, +1 on the others (the arc of the look)."""
    out = {}
    for pairs in bifolia.values():
        for at, pair in enumerate(pairs):
            for page in itertools.chain(pair[0].pages, pair[1].pages):
                out[page] = -1.0 if at in (0, len(pairs) - 1) else 1.0

    return out
