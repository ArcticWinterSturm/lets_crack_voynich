"""
A ring as blocks along the circle: every item with the gap in front of it and its signs with their arcs, so the
items can be dealt in a new order and the ring laid out again with every angle following. box.wheel.windows knows
only the order of the signs; here a run of signs along the ring (the borders of the items not minded) and a border
of two neighbouring items come with the arc a thread may stand in, and two rings with the turns of one against the
other at which one thread stands in an arc of both.

A ring is counted from its own start: the end of its last item (`origin_of` on the wheel). A turn of ring B against
ring A is counted the same way, so a thread at the angle a on A stands at a + turn + origin_of(B) - origin_of(A) on B.
"""

import random
import collections
from typing import NamedTuple

import numpy as np

from box.wheel import cut

Signs = tuple[str, ...]
Block = tuple[float, list[tuple[str, float, float]]]

GRID = 360
LONGEST = 10
SLACK = 0.5


class Laid(NamedTuple):
    """The signs of a ring in the order of its blocks, their arcs from the start of the ring, and the block of every sign."""

    signs: list[str]
    arcs: list[tuple[float, float]]
    owner: list[int]


class Stand(NamedTuple):
    """An arc a thread may stand in, and what it stands at: the first (or last) sign of a run, or the block behind a border."""

    low: float
    high: float
    at: int


def blocks_of(ring: int) -> list[Block]:
    """The items of a ring, each as the gap in front of it and its signs with their arcs from the start of the item."""
    items = cut.ring_atoms(ring, cut.SIGN)
    out = []
    for index, item in enumerate(items):
        gap = (item[0].start - items[index - 1][-1].end) % 360
        out.append((gap, [(atom.text, (atom.start - item[0].start) % 360, (atom.end - item[0].start) % 360) for atom in item]))
    return out


def origin_of(ring: int) -> float:
    """The angle of the wheel where the count of the ring's blocks begins: the end of its last item."""
    return cut.ring_atoms(ring, cut.SIGN)[-1][-1].end


def dealt(wheel: dict[int, list[Block]], rng: random.Random) -> dict[int, list[Block]]:
    """Every ring with its blocks (an item and the gap in front of it) in a new order."""
    return {ring: rng.sample(blocks, len(blocks)) for ring, blocks in wheel.items()}


def written(block: Block) -> str:
    return "".join(text for text, _, _ in block[1])


def laid(blocks: list[Block]) -> Laid:
    """The signs of a ring in the order of its blocks and their arcs, the ring scaled to the whole circle."""
    signs, arcs, owner, at = [], [], [], 0.0
    for number, (gap, item) in enumerate(blocks):
        at += gap
        for text, start, end in item:
            signs.append(text)
            arcs.append((at + start, at + end))
            owner.append(number)
        at += item[-1][2]
    scale = 360.0 / at
    return Laid(signs, [(start * scale, end * scale) for start, end in arcs], owner)


def runs_of(ring: Laid, ending: bool, longest: int = LONGEST) -> dict[Signs, list[Stand]]:
    """
    Every run of up to `longest` signs with the arc the thread may stand in: behind its last sign (`ending`), or
    in front of its first sign. `at` is the sign the thread stands at.
    """
    signs, arcs, _ = ring
    count = len(signs)
    out: dict[Signs, list[Stand]] = {}
    for start in range(count):
        for length in range(1, longest + 1):
            run = tuple(signs[(start + k) % count] for k in range(length))
            if ending:
                last = (start + length - 1) % count
                low, high = arcs[last][1], arcs[(last + 1) % count][0]
                out.setdefault(run, []).append(Stand(low, low + (high - low) % 360, last))
                continue

            low, high = arcs[start - 1][1], arcs[start][0]
            out.setdefault(run, []).append(Stand(low, low + (high - low) % 360, start))
    return out


def borders_of(blocks: list[Block]) -> dict[tuple[str, str], list[Stand]]:
    """
    The borders of neighbouring items as pairs (the last sign of an item, the first sign of the next), each with
    the arc of the gap between the two. `at` is the block behind the border.
    """
    out = collections.defaultdict(list)
    at, total, gaps = 0.0, sum(gap + item[-1][2] for gap, item in blocks), []
    for gap, item in blocks:
        gaps.append((at, at + gap))
        at += gap + item[-1][2]
    for index, (low, high) in enumerate(gaps):
        pair = (blocks[index - 1][1][-1][0], blocks[index][1][0][0])
        out[pair].append(Stand(low * 360 / total, high * 360 / total, index))
    return dict(out)


def turns_of(first: list[Stand], second: list[Stand], slack: float = SLACK, grid: int = GRID) -> np.ndarray:
    """
    The turns of the second ring against the first (whole degrees, `grid` of them) at which one thread stands in
    an arc of the first and in an arc of the second, `slack` degrees let in at either end.
    """
    turns = np.zeros(grid, dtype=bool)
    for low_a, high_a, _ in first:
        for low_b, high_b, _ in second:
            turns[np.arange(int(np.ceil(low_b - high_a - slack)), int(np.floor(high_b - low_a + slack)) + 1) % grid] = True
    return turns
