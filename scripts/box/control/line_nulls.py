"""
Two nulls for a reader that gives every word one value (a class, a letter) and reads the values in order.

inner_order(lines, rng)      the words of every line in a new order, the first and the last word of the line where
                             they are. Kept: every line's words, so the vocabulary of every page, the words at the
                             edges of lines, how many times a word stands in a line. Gone: the order inside the
                             line, and with it neighbours and repeated words side by side. A shuffle over the whole
                             text would let the page's vocabulary and the edge words pass as order.
dealt_classes(types, classes, rest, rng)
                             the classes dealt among the TYPES of words: every type goes whole into one class, the
                             classes keep their numbers of tokens (as near as whole types allow; `off` says how far).
                             Says whether anything stands on the way the classes were cut, or whether any cut of the
                             types into as many classes of the same sizes does as well. `rest` is the class of what
                             is outside the cut (it is filled like the others).
subset_like(types, chosen, rng)
                             a random set of TYPES with as many types and (as near as whole types allow) as many
                             tokens as the chosen ones: per chosen type a type of the nearest count not yet taken,
                             drawn at random among equals. For a filter that picks words by a feature: a subset of
                             the same size, number of types and profile of counts, picked by nothing.
"""

from __future__ import annotations

import collections
from dataclasses import dataclass
from collections.abc import Hashable
from collections.abc import Sequence

import numpy as np

MIN_INNER = 2


@dataclass(frozen=True)
class Dealt:
    of_type: dict[Hashable, Hashable]
    off: int
    moved: float


def inner_order(lines: Sequence[Sequence], rng: np.random.Generator) -> list[list]:
    """Every line with its inner words in a new order (module, inner_order); a line of under four words stays."""
    out = []
    for line in lines:
        line = list(line)
        if len(line) >= MIN_INNER + 2:
            inner = [line[1 + k] for k in rng.permutation(len(line) - 2)]
            line = [line[0], *inner, line[-1]]
        out.append(line)
    return out


def dealt_classes(types: Sequence[Hashable], classes: Sequence[Hashable], rest: Hashable, rng: np.random.Generator) -> Dealt:
    """
    A class for every type (module, dealt_classes).

    Args:
        types: Per token its type.
        classes: Per token its class as the text has it.
        rest: The class of the tokens outside the cut.
        rng: The source of the draw.

    Returns:
        The class of every type, the largest difference of a class's tokens from what it had (`rest` aside), and
        the share of tokens whose class changed.
    """
    room = collections.Counter(classes)
    sizes = collections.Counter(types)
    names = sorted(room, key=repr)
    order = sorted(sizes, key=repr)
    order = [order[k] for k in rng.permutation(len(order))]
    order.sort(key=lambda found: -sizes[found])
    left = dict(room)
    of_type = {}
    for found in order:
        fits = [name for name in names if left[name] >= sizes[found]]
        if fits:
            name = fits[int(rng.integers(len(fits)))]
        else:
            most = max(left.values())
            widest = [name for name in names if left[name] == most]
            name = widest[int(rng.integers(len(widest)))]
        of_type[found] = name
        left[name] -= sizes[found]

    off = max((abs(count) for name, count in left.items() if name != rest), default=0)
    moved = sum(of_type[found] != had for found, had in zip(types, classes)) / max(1, len(types))
    return Dealt(of_type, off, moved)


def subset_like(types: Sequence[Hashable], chosen: Sequence[bool], rng: np.random.Generator) -> set:
    """The types of a random subset shaped like the chosen one (module, subset_like)."""
    sizes = collections.Counter(types)
    wanted = sorted((sizes[found] for found in {t for t, c in zip(types, chosen) if c}), reverse=True)
    free = sorted(sizes, key=repr)
    free = [free[k] for k in rng.permutation(len(free))]
    taken: set = set()
    for count in wanted:
        nearest = min(abs(sizes[found] - count) for found in free)
        pick = next(found for found in free if abs(sizes[found] - count) == nearest)
        free.remove(pick)
        taken.add(pick)
    return taken
