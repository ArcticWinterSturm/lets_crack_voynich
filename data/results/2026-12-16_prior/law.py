"""Exact conditional comparisons of counts with fixed margins. Import overlap from the I549 directory."""

from __future__ import annotations

import math
import dataclasses

import numpy as np
from follow import overlap

ALPHA = 0.025


@dataclasses.dataclass
class Law:
    observed: int
    mass: np.ndarray
    cells: int
    informative: int
    sites: int

    def tilted(self, log_odds: float) -> np.ndarray:
        support = np.flatnonzero(self.mass)
        weights = np.log(self.mass[support]) + support * log_odds
        result = np.zeros_like(self.mass)
        result[support] = np.exp(weights - max(weights))
        return result / result.sum()

    def tails(self) -> np.ndarray:
        left = self.mass.cumsum()
        right = self.mass[::-1].cumsum()[::-1]
        return np.minimum(1, 2 * np.minimum(left, right))

    def solve(self, value: str) -> float:
        """Invert the conditional mean or either tail on the log odds scale."""
        low, high = np.flatnonzero(self.mass)[[0, -1]]
        k = self.observed
        if low == high and value == "estimate":
            return math.nan
        if k == low and value != "upper":
            return 0.0
        if k == high and value != "lower":
            return math.inf

        a, b = -80.0, 80.0
        for _ in range(80):
            mid = (a + b) / 2
            prob = self.tilted(mid)
            residual = {
                "estimate": prob @ np.arange(len(prob)) - k,
                "lower": prob[k:].sum() - ALPHA / 2,
                "upper": ALPHA / 2 - prob[: k + 1].sum(),
            }[value]
            if residual < 0:
                a = mid
            else:
                b = mid

        return math.exp((a + b) / 2)

    def report(self) -> dict:
        reject = self.tails() <= ALPHA + 1e-14
        power = {
            f"power_{odds}": round(float(self.tilted(math.log(odds))[reject].sum()), 5) for odds in (0.25, 0.5, 1, 2, 4)
        }
        assert power["power_1"] <= ALPHA
        return dict(
            cells=self.cells,
            informative=self.informative,
            sites=self.sites,
            observed=self.observed,
            expected=round(float(self.mass @ np.arange(len(self.mass))), 4),
            odds=round(self.solve("estimate"), 5),
            lower=round(self.solve("lower"), 5),
            upper=round(self.solve("upper"), 5),
            p=round(float(self.tails()[self.observed]), 8),
            **power,
        )


def conditioned(groups: list[list[tuple[bool, bool]]]) -> Law:
    mass = np.ones(1)
    observed = informative = sites = 0
    for cell in groups:
        a = sum(x for x, _ in cell)
        b = sum(y for _, y in cell)
        observed += sum(x and y for x, y in cell)
        mass = np.convolve(mass, overlap(len(cell), a, b))
        if 0 < min(a, b) and max(a, b) < len(cell):
            informative += 1
            sites += len(cell)
    assert np.isclose(mass.sum(), 1) and mass[observed] > 0
    return Law(observed, mass, len(groups), informative, sites)


def interaction(y: Law, other: Law) -> Law:
    """Hold the sum of the two overlaps fixed, eliminating a shared log odds coefficient."""
    total = y.observed + other.observed
    joint = np.zeros_like(y.mass)
    for k in range(len(joint)):
        if 0 <= total - k < len(other.mass):
            joint[k] = y.mass[k] * other.mass[total - k]
    assert joint[y.observed] > 0
    return Law(
        y.observed, joint / joint.sum(), y.cells + other.cells, y.informative + other.informative, y.sites + other.sites
    )
