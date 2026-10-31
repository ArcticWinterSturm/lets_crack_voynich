"""
The margin of a control: how far its deciding number stands from its threshold, in units of the number's own spread
under a new draw (sigma). A control stands with a margin when every deciding number is at least MARGIN sigma on its
side (passed), or one of them at least MARGIN sigma on the wrong side (failed); otherwise it is near its threshold
and the battery repeats it in independent draws (result.borderline).

Sigma, one rule for every analysis (no thresholds tuned per analysis):
    a z (a key named z, |z|, rz, z_graph, edge z ...)   1 per value: a z is already in units of its null's sd
                                                        (going into a median: the larger of 1 and their sd)
    a number whose spread the analysis knows            that sigma (a null mean of N draws: 1 / sqrt(N) of the
                                                        null's sd; a count of items, columns or registrations:
                                                        1; a difference of two medians: median_sigma of both
                                                        in quadrature; a number with no draw in it: 0)
    any other number                                    the sd of its values over the texts (or hands) it is
                                                        measured on; one value: a fixed fraction of the
                                                        threshold, |threshold| / 8 (so that MARGIN sigma is a
                                                        quarter of the threshold)
    summary "median" of n values                        sqrt(pi / 2) x sigma / sqrt(n), the spread of a median
    summary "at least t" / "at most t" / "every"        the value that decides, with the sigma of one value:
    (a share of the values satisfying the condition;    the outcome changes when m values cross the condition,
    every = at least 1)                                 the bound is the m-th nearest of them (every: the worst);
                                                        m beyond the values: it cannot change (sigma 0)
    a share known only as a number (k of n)             share_sigma, the binomial sd at p = (k + 1) / (n + 2)
A sigma of 0 (every value the same, or a number with no draw in it) cannot move under a new draw: the distance is
infinite on its side.

Groups: a control of several registrations (each with its own checks, the verdict taking the ones that passed) gives
every registration's bounds a group of its own. A group passes when all its bounds hold; it stands with a margin as
above; the control is near its threshold when any group is (its passing or failing would change the verdict).
"""

from __future__ import annotations

import re
import math
import operator
import statistics
from dataclasses import dataclass
from collections.abc import Iterable

from box.control.rule import Condition

MARGIN = 2.0
FRACTION = 8.0
OPS = {"<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge}
OPPOSITE = {"<": ">=", "<=": ">", ">": "<=", ">=": "<"}
RULE = re.compile(r"^\s*(<=|>=|<|>)\s*([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)\s*$")
SHARE = re.compile(r"^(at least|at most) (0?\.\d+|1(?:\.0*)?|0)$")
Z_KEY = re.compile(r"(^|[ _|])r?z($|[ _|'])")
MEDIAN_SPREAD = math.sqrt(math.pi / 2)


@dataclass(frozen=True, slots=True)
class Bound:
    """
    One deciding number of a control against its threshold: the control passes on it when `value op threshold`
    holds. name is the key the diff matches on, label its Czech words for analysis.md, sigma its spread under a
    new draw (module docstring), summary how it was read off its values, n how many values, group the registration
    it belongs to (module docstring; "" for a control of one).
    """

    name: str
    value: float
    op: str
    threshold: float
    sigma: float
    label: str = ""
    summary: str = "median"
    n: int = 1
    group: str = ""

    def __post_init__(self) -> None:
        if self.op not in OPS:
            raise ValueError(f"bound {self.name}: op {self.op!r} is not one of {', '.join(OPS)}")
        object.__setattr__(self, "value", float(self.value))
        object.__setattr__(self, "threshold", float(self.threshold))
        object.__setattr__(self, "sigma", float(self.sigma))

    def holds(self) -> bool:
        return not math.isnan(self.value) and OPS[self.op](self.value, self.threshold)

    def distance(self) -> float:
        """Signed distance from the threshold in sigma, positive on the passing side; NaN value: -inf."""
        if math.isnan(self.value):
            return -math.inf
        side = self.value - self.threshold if self.op in (">", ">=") else self.threshold - self.value
        if self.sigma == 0:
            return math.inf if self.holds() else -math.inf
        if side == 0:
            return 0.0
        return side / self.sigma


def bound(name: str, values: float | Iterable[float], rule: str, *, label: str = "", summary: str = "median", z: bool = False, sigma: float | None = None, group: str = "", absolute: bool = False) -> Bound:
    """
    The Bound of one deciding number: values (one number, or one per text or hand), rule "<op> <threshold>"
    applied to the summary of the values (median, every, at least t, at most t). z: the values are z (sigma 1 each);
    sigma: the spread of one value when the analysis knows it (it then wins over the rules); absolute: the rule
    reads the absolute value of the median (|median z| < 2).

    Raises:
        ValueError: A rule or summary out of form, or one value of no known spread against a threshold of 0.
    """
    found = RULE.match(rule)
    if found is None:
        raise ValueError(f"bound {name}: rule {rule!r} is not '<op> <number>'")
    op, threshold = found.group(1), float(found.group(2))
    xs = [float(values)] if isinstance(values, (int, float)) else [float(x) for x in values]
    if not xs:
        raise ValueError(f"bound {name}: no values")

    share = SHARE.match(summary)
    if share is None and summary not in ("median", "every"):
        raise ValueError(f"bound {name}: summary {summary!r}: median, every, 'at least X' or 'at most X'")

    finite = [x for x in xs if not math.isnan(x)]
    if share is None and summary == "median":
        one = spread_of_one(name, finite, threshold, z, sigma, median=True)
        median = statistics.median(finite) if finite else math.nan
        median = abs(median) if absolute else median
        spread = one if len(finite) <= 1 else MEDIAN_SPREAD * one / math.sqrt(len(finite))
        return Bound(name, median, op, threshold, spread, label, summary, len(finite), group)

    side, wanted = share.groups() if share is not None else ("at least", "1")
    one = spread_of_one(name, finite, threshold, z, sigma, median=False)
    return deciding_value(name, xs, op, threshold, one, side, float(wanted), label, summary, group)


def spread_of_one(name: str, values: list[float], threshold: float, z: bool, sigma: float | None, median: bool) -> float:
    """
    The sigma of one value (module docstring); median: the values go into a median (a z then takes the larger of 1
    and their sd: plants drawn anew spread more than their null).

    Raises:
        ValueError: One value, no sigma given, not a z and a threshold of 0 (no fraction of it to fall back on).
    """
    if sigma is not None:
        return sigma
    sd = statistics.stdev(values) if len(values) >= 2 else None
    if z:
        return max(1.0, sd) if median and sd is not None else 1.0
    if sd is not None:
        return sd
    if threshold == 0:
        raise ValueError(f"bound {name}: one value against a threshold of 0 needs its sigma")
    return abs(threshold) / FRACTION


def deciding_value(name: str, xs: list[float], op: str, threshold: float, sigma: float, side: str, wanted: float, label: str, summary: str, group: str) -> Bound:
    """
    The bound of a share "at least / at most `wanted` of the values satisfy `op threshold`" (every = at least 1): the
    outcome changes when m values cross the condition, and the bound is the m-th nearest of them, its op the
    condition's when the outcome needs it satisfied, the opposite when it needs it not. NaN values cannot cross.
    """
    n = len(xs)
    satisfying = sorted((x for x in xs if not math.isnan(x) and OPS[op](x, threshold)), key=lambda x: abs(x - threshold))
    others = sorted((x for x in xs if not math.isnan(x) and not OPS[op](x, threshold)), key=lambda x: abs(x - threshold))
    k = len(satisfying)
    if side == "at least":
        need = math.ceil(wanted * n - 1e-9)
        passed = k >= need
        pool, bound_op, m = (satisfying, op, k - need + 1) if passed else (others, op, need - k)
    else:
        allowed = math.floor(wanted * n + 1e-9)
        passed = k <= allowed
        pool, bound_op, m = (others, OPPOSITE[op], allowed - k + 1) if passed else (satisfying, OPPOSITE[op], k - allowed)

    if m <= len(pool):
        return Bound(name, pool[m - 1], bound_op, threshold, sigma, label, summary, n, group)
    unmovable = (math.inf if bound_op in (">", ">=") else -math.inf) if passed else math.nan
    return Bound(name, unmovable, bound_op, threshold, 0.0, label, summary, n, group)


def median_sigma(values: Iterable[float]) -> float:
    """The spread of the median of values over texts: sqrt(pi / 2) x their sd / sqrt(n) (NaN under two values)."""
    finite = [float(x) for x in values if not math.isnan(float(x))]
    if len(finite) < 2:
        return math.nan
    return MEDIAN_SPREAD * statistics.stdev(finite) / math.sqrt(len(finite))


def share_sigma(share: float, n: int) -> float:
    """The binomial sd of a share of n, at p = (k + 1) / (n + 2) so that 0 of n and n of n still have a spread."""
    p = (share * n + 1) / (n + 2)
    return math.sqrt(p * (1 - p) / n)


def control_bounds(run, registration: str = "", grouped: bool = False) -> tuple[Bound, ...]:
    """
    The Bounds of every check of a box.control run, as its verdict reads them (the rows of the candidates the check
    covers; a key named like a z counts as a z). registration: its name, for a result of several runs (it goes
    before the check's name); grouped: the registration is a group of its own (module docstring), for a result whose
    verdict takes the registrations that passed; without it the control is all checks of all its runs together.
    """
    out = []
    for check in run.rule.checks:
        condition = Condition(check.condition)
        rows = [row.values for row in run.rows if row.kind in ("candidate", "manuscript", "beside") and check.covers(row.name)]
        values = [condition.value(row) for row in rows]
        rule = f"{condition.op} {condition.threshold}"
        said = f"{check.name}: {check.condition} ({check.summary})"
        name = f"{registration}: {check.name}" if registration else check.name
        group = registration if grouped else ""
        out.append(bound(name, values or [math.nan], rule, label=f"{registration}: {said}" if registration else said, summary=check.summary, z=Z_KEY.search(condition.key) is not None, group=group))
    return tuple(out)
