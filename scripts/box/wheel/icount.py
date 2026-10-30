"""
The inside of the a family as an instruction for the wheel: the discs (DISCS), the codes of a word's i count and
ending (codes, groups), the fit of a turn to them (Fit, Shim, within) and the plug-in mutual information
(plug_in_mi). Taken verbatim from icount_instruction.py in phase 1b of the refactor.
"""

from __future__ import annotations

import re
import math
import random
import itertools
import numpy as np
from collections import Counter

from box import wheel

UNIT = re.compile(r"^a(i+)([nr])$")
WHEEL_FORM = {"n": "aiin", "r": "aiir"}
DISCS = "12|34"
CLICK = 360 / 68
CLIP = 17
MOST = 2


def codes(values: list) -> np.ndarray:
    index = {v: k for k, v in enumerate(dict.fromkeys(values))}
    return np.array([index[v] for v in values], dtype=np.int64)


def within(labels: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """An index that permutes the tokens among those with the same label: values[within(labels, rng)]."""
    out = np.empty(len(labels), dtype=np.int64)
    out[np.argsort(labels, kind="stable")] = np.lexsort((rng.random(len(labels)), labels))
    return out


def plug_in_mi(x: np.ndarray, y: np.ndarray) -> float:
    """I(x; y) in bits from the counts."""
    if len(x) == 0:
        return math.nan
    nx, ny = x.max() + 1, y.max() + 1
    table = np.bincount(x * ny + y, minlength=nx * ny).reshape(nx, ny).astype(float)
    p = table / table.sum()
    px, py = p.sum(1, keepdims=True), p.sum(0, keepdims=True)
    nz = p > 0
    return float((p[nz] * np.log2(p[nz] / (px @ py)[nz])).sum())


class Fit:
    """Words on the wheel f57v (box.wheel): placements of 1-2 pieces of one thread, fewest pieces only; pairs by the smallest step."""

    def __init__(self) -> None:
        self.state = wheel.Wheel(discs=DISCS)
        self.discs = len(self.state.groups)
        self.pieces = wheel.pieces(self.state, sides=(wheel.FRONT,))
        self._placed: dict[tuple, list] = {}
        self._pairs: dict[tuple, tuple | None] = {}

    def placed(self, readings: tuple) -> list:
        if readings not in self._placed:
            found = wheel.placements(readings, self.pieces, most=MOST)
            fewest = min((len(p.pieces) for p in found), default=0)
            self._placed[readings] = [p for p in found if len(p.pieces) == fewest]
        return self._placed[readings]

    def anchor(self, readings: tuple) -> tuple:
        """The anchor's readings: the a-family unit put back to the wheel's form; where that does not compose, the stem alone."""
        normal = tuple(dict.fromkeys(tuple(WHEEL_FORM[m.group(2)] if (m := UNIT.match(u)) else u for u in r) for r in readings))
        if self.placed(normal):
            return normal
        stem = tuple(dict.fromkeys(s for r in readings if (s := tuple(u for u in r if not UNIT.match(u)))))
        return stem if stem and self.placed(stem) else ()

    def pair(self, word: tuple, after: tuple) -> tuple | None:
        """(delta in clicks, rings of the next word, the two placements) of the smallest step, or None."""
        anchor = self.anchor(word)
        key = (anchor, after)
        if key not in self._pairs:
            first, second = self.placed(anchor) if anchor else [], self.placed(after)
            best = None
            for a, b in itertools.product(first, second):
                total, dtheta, turns = wheel.step_between(a, b, self.discs)
                if best is None or total < best[0]:
                    best = (total, centre_move(a, b, dtheta - (turns[1] if self.discs > 1 else 0.0)), a, b)
            if best is None:
                self._pairs[key] = None
            else:
                delta = int(max(-CLIP, min(CLIP, round(best[1] / CLICK))))
                rings = "+".join(str(r) for r in sorted({p.ring for p in best[3].pieces}))
                self._pairs[key] = (delta, rings, best[2], best[3])
        return self._pairs[key]


def centre_move(a, b, fallback: float) -> float:
    """
    The move between two placements from the middles of their arcs, on the inner disc when both use it, else on
    the outer one; neither shared: the smallest step's own move (fallback).
    """
    for disc in (1, 0):
        x, y = a.arc(disc), b.arc(disc)
        if x is not None and y is not None:
            return ((y[0] + y[1]) / 2 - (x[0] + x[1]) / 2 + 180) % 360 - 180
    return fallback


def groups(keys: list) -> np.ndarray:
    """The stratum of every token as a label."""
    return codes(keys) if keys else np.zeros(0, dtype=np.int64)


class Shim:
    """What control.plant.scribe takes from a Book, in the wheel's letters: the hand's units by frequency, a start unit for the third slip."""

    def __init__(self, tokens: list[tuple[str, ...]]) -> None:
        counts = Counter(u for w in tokens for u in w)
        self.units = [u for u, _ in counts.most_common()]
        self.weights = [c for _, c in counts.most_common()]
        self.seam = self

    def draw_overall(self, rng: random.Random) -> tuple[str, ...]:
        return (rng.choices(self.units, self.weights)[0],)
