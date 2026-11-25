"""
Do the STARTS of consecutive words of a line stand on neighbouring items of ring 1 of the wheel of f57v? The measure,
its three nulls and the planted texts. Shared by order_walk.py and test_order_common.py.

Who said  RemoteFox, 25 Nov 2026 (the wheel agent's chat), quoted in the README of the result: the scribe may copy
          `qo` or `qok` out of `qokar` several times because he does not jump over ring 1 at random. That the plain
          letter is then the STEP along the ring is the wheel agent's hypothesis, not his; so is every axis below.
Item      an item of the ring as its units (box.sources.wheel.glyphs), marks of one sign among them; the place of an
          item is its number along the ring in the order of reading, and a distance is counted in items, round.
Word      every reading of the word in the alphabet of the wheel (box.sources; `ch`, `sh` are signs of the wheel).
Set       the items a word may have been started from, by a rule:
            min1 / min2 / min3   the word and the item start with the same 1 / 2 / 3 units or more
            longest              the items with the longest common start, at least one unit
          A word with an empty set is left out; under `skip` the words on its two sides are a pair, under `break`
          they are not.
Step      of a pair of words: the smallest move from an item of the first set to an item of the second, with its
          sign (+ along the order of reading). 0 when the sets share an item (the scribe stands where he stood):
          that is kept apart, a dealt wheel keeps it. The value is the share of pairs with a step of 1 or 2 either
          way among the pairs with a step of at least 1.
Nulls     N1  the wheel dealt matched (box.wheel.dealt_items: an item only onto the place of an item with as many
              signs, the items with a special mark stay)
          N2  the items of the ring in a random order, the content as it is
          N3  the words dealt within their line, the wheel as drawn. It keeps which words stand in the line and
              loses their order, so it cannot tell a walk from a line whose words simply start alike.
          A null wheel is the place of every item: N1 and N2 keep every set and so every step of 0.
Plant     a text of the shape given, written by a finger on ring 1: per word the finger walks (a step of -2 to +2
          items) with a probability `walk`, else it jumps to any item; the word is the first 2 to 4 units of the
          item under the finger and an end (1 unit to all) of an item of ring 4.
Merged    nothing: units as box.sources gives them, every reading of a word counts.
"""

from __future__ import annotations

import math
import random
import functools
import itertools
import statistics
from dataclasses import dataclass

import numpy as np

from box.wheel import dealt_items
from box.sources import wheel as wheel_data

Units = tuple[str, ...]
Word = tuple[Units, ...]
RULES = ("min1", "min2", "min3", "longest")
GAPS = ("skip", "break")
WALK_STEPS = (-2, -1, 0, 1, 2)
HEAD_UNITS = (2, 4)
TAIL_RING = 4
NEAR = 2


@dataclass(frozen=True)
class Text:
    name: str
    loci: tuple[str, ...]
    written: tuple[tuple[str, ...], ...]
    lines: tuple[tuple[Word, ...], ...]


@dataclass(frozen=True)
class Walk:
    """The pairs of a text on one ring under one rule: the sets of every line and the pairs as (first, second)."""

    sets: tuple[tuple[tuple[int, ...], ...], ...]
    pairs: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]


@functools.cache
def items_of(ring: int) -> tuple[Units, ...]:
    return tuple(tuple(unit.eva for unit in item.units) for item in wheel_data.glyphs(ring))


def manuscript_text(name: str, lines: list) -> Text:
    """Lines of box.sources words as a Text; empty lines are dropped."""
    kept = [line for line in lines if line]
    return Text(
        name,
        tuple(line[0].locus for line in kept),
        tuple(tuple(word.written for word in line) for line in kept),
        tuple(tuple(tuple(tuple(reading) for reading in word.readings()) for word in line) for line in kept),
    )


def common_start(word: Word, item: Units) -> int:
    """The longest start, in units, that the item shares with a reading of the word."""
    best = 0
    for reading in word:
        same = 0
        for mine, theirs in zip(reading, item):
            if mine != theirs:
                break
            same += 1
        best = max(best, same)
    return best


def item_set(word: Word, items: tuple[Units, ...], rule: str) -> tuple[int, ...]:
    shared = [common_start(word, item) for item in items]
    least = max(shared) if rule == "longest" else int(rule[-1])
    if least == 0:
        return ()
    return tuple(k for k, same in enumerate(shared) if same >= least)


def walk_of(text: Text, items: tuple[Units, ...], rule: str, gaps: str) -> Walk:
    sets = tuple(tuple(item_set(word, items, rule) for word in line) for line in text.lines)
    return Walk(sets, tuple(pair for line in sets for pair in pairs_of(line, gaps)))


def pairs_of(line: tuple[tuple[int, ...], ...], gaps: str) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    if gaps == "skip":
        line = tuple(found for found in line if found)
    return [(first, second) for first, second in itertools.pairwise(line) if first and second]


def steps_of(pairs: tuple, places: np.ndarray) -> np.ndarray:
    """
    The signed step of every pair on every wheel.

    Args:
        pairs: The pairs of a Walk.
        places: [wheel][item] the place of the item on that wheel.

    Returns:
        [wheel][pair] the step, 0 when the sets share an item.
    """
    size = places.shape[1]
    out = np.zeros((places.shape[0], len(pairs)), dtype=np.int64)
    for k, (first, second) in enumerate(pairs):
        ahead = (places[:, second][:, None, :] - places[:, first][:, :, None]) % size
        forward = ahead.min(axis=(1, 2))
        backward = ((-ahead) % size).min(axis=(1, 2))
        out[:, k] = np.where(forward <= backward, forward, -backward)
    return out


def near_share(steps: np.ndarray) -> np.ndarray:
    """Per wheel the share of steps of 1 or 2 among the steps of at least 1; nan with no such step."""
    size = np.abs(steps)
    moved = (size >= 1).sum(axis=1)
    near = ((size >= 1) & (size <= NEAR)).sum(axis=1)
    return np.where(moved > 0, near / np.maximum(moved, 1), np.nan)


def drawn_places(ring: int) -> np.ndarray:
    return np.arange(len(items_of(ring)))[None, :]


def dealt_places(ring: int, draws: int, seed: int) -> np.ndarray:
    """
    N1: [draw][item] the place of every drawn item on a wheel dealt matched. Items of the same text are told apart
    by nothing the measure reads, so which of them lands where is taken in order.

    Raises:
        ValueError: A dealt ring that does not hold the texts of the drawn one.
    """
    source = {found: tuple(wheel_data.glyphs(found)) for found in dealt_items.DEALT_RINGS}
    drawn = items_of(ring)
    out = np.zeros((draws, len(drawn)), dtype=np.int64)
    for draw in range(draws):
        dealt = dealt_items.dealt_rings(source, random.Random(seed * 100003 + draw), matched=True)[ring]
        waiting: dict[Units, list[int]] = {}
        for k, item in enumerate(drawn):
            waiting.setdefault(item, []).append(k)
        for place, item in enumerate(dealt):
            out[draw, waiting[tuple(unit.eva for unit in item.units)].pop(0)] = place
        if any(waiting.values()):
            raise ValueError("the dealt ring lost an item")
    return out


def shuffled_places(ring: int, draws: int, seed: int) -> np.ndarray:
    """N2: [draw][item] the items in a random order."""
    rng = np.random.default_rng(seed)
    return np.array([rng.permutation(len(items_of(ring))) for _ in range(draws)])


def line_shuffled_values(sets: tuple, gaps: str, places: np.ndarray, draws: int, rng: random.Random) -> list[float]:
    """N3: the value of the text with the words dealt within every line, `draws` times, on the wheel `places`."""
    tables = []
    for line in sets:
        known = [found for found in line if found] if gaps == "skip" else list(line)
        table = np.zeros((len(known), len(known)), dtype=np.int64)
        filled = [(a, b) for a in range(len(known)) for b in range(len(known)) if a != b and known[a] and known[b]]
        if filled:
            found = steps_of(tuple((known[a], known[b]) for a, b in filled), places)[0]
            for (a, b), step in zip(filled, found):
                table[a, b] = step
        tables.append((table, [bool(found) for found in known]))

    out = []
    for _ in range(draws):
        near, moved = 0, 0
        for table, full in tables:
            order = list(range(len(full)))
            rng.shuffle(order)
            for a, b in itertools.pairwise(order):
                if not (full[a] and full[b]):
                    continue
                size = abs(int(table[a, b]))
                moved += size >= 1
                near += 1 <= size <= NEAR
        out.append(near / moved if moved else float("nan"))
    return out


def tail_p(value: float, null: list[float]) -> float:
    """The share of the null at or above the value, the value itself counted in."""
    return (1 + sum(x >= value for x in null)) / (1 + len(null))


def against(value: float, null: np.ndarray | list[float]) -> tuple[float, float, float]:
    """Mean and sd of a null and the tail p of the value against it."""
    found = [float(x) for x in null if not math.isnan(x)]
    return statistics.fmean(found), statistics.stdev(found), tail_p(value, found)


def planted(name: str, shape: tuple[int, ...], walk: float, rng: random.Random, ring: int = 1) -> Text:
    """A text of `shape` (words per line) written by a finger on the ring (module, Plant)."""
    heads = items_of(ring)
    tails = items_of(TAIL_RING)
    finger = rng.randrange(len(heads))
    lines = []
    for number in shape:
        line = []
        for _ in range(number):
            if rng.random() < walk:
                finger = (finger + rng.choice(WALK_STEPS)) % len(heads)
            else:
                finger = rng.randrange(len(heads))
            tail = rng.choice(tails)
            line.append(heads[finger][: rng.randint(*HEAD_UNITS)] + tail[len(tail) - rng.randint(1, len(tail)) :])
        lines.append(tuple(line))
    return Text(
        name,
        tuple(f"{name}.{k}" for k in range(len(lines))),
        tuple(tuple("".join(word) for word in line) for line in lines),
        tuple(tuple((word,) for word in line) for line in lines),
    )
