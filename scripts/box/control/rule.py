"""
The verdict rule written before the run (skill voynich, the rules of measuring: the prediction written down before
the measurement). A Rule is data: the condition on the manuscript, the checks the controls must pass, the power it
must have, the prediction; it is frozen, it goes into the header of the printout with its sha256 and the time
before anything is measured, and the verdict refuses a rule whose hash is not the one in the header. What is added
after a look is a post hoc row, never a check.

Condition   "<key> <op> <number>" over one measured row: `z >= 3`, `rho < -0.1`, `|null mean| <= 0.01` (|key|
            the absolute value); op one of < <= > >=. A NaN never satisfies a condition.
Summary     how a check reads the rows of its candidates (one row per text): "median" (the condition on the median
            of the key), "every" (on every row), "at least 0.9" / "at most 0.1" (the share of rows satisfying it).
Candidates  a name, a tuple of names, or "*" (every row that is not post hoc, the manuscript's included).
"""

from __future__ import annotations

import re
import json
import math
import hashlib
import operator
import statistics
from dataclasses import field
from dataclasses import asdict
from dataclasses import dataclass
from collections.abc import Mapping

OPS = {"<": operator.lt, "<=": operator.le, ">": operator.gt, ">=": operator.ge}
CONDITION = re.compile(r"^\s*(\|?)([^|<>=]+?)\|?\s*(<=|>=|<|>)\s*([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)\s*$")
SHARE = re.compile(r"^(at least|at most) (0?\.\d+|1(?:\.0*)?|0)$")
BEGIN = "BEGIN REGISTRATION"
END = "END REGISTRATION"
SHA_LINE = re.compile(r"rule sha256 ([0-9a-f]{64})")


@dataclass(frozen=True)
class Condition:
    """
    Raises:
        ValueError: A text that is not "<key> <op> <number>".
    """

    text: str
    key: str = field(init=False, compare=False)
    absolute: bool = field(init=False, compare=False)
    op: str = field(init=False, compare=False)
    threshold: float = field(init=False, compare=False)

    def __post_init__(self) -> None:
        found = CONDITION.match(self.text)
        if found is None:
            raise ValueError(f"condition {self.text!r}: '<key> <op> <number>', op one of < <= > >=")
        object.__setattr__(self, "absolute", found.group(1) == "|")
        object.__setattr__(self, "key", found.group(2).strip())
        object.__setattr__(self, "op", found.group(3))
        object.__setattr__(self, "threshold", float(found.group(4)))

    def value(self, row: Mapping) -> float:
        """
        Raises:
            KeyError: A row without the key.
        """
        x = float(row[self.key])
        return abs(x) if self.absolute else x

    def holds(self, x: float) -> bool:
        return not math.isnan(x) and OPS[self.op](x, self.threshold)

    def worst(self, xs: list[float]) -> float:
        """The value of the rows nearest to failing (NaN first): the largest for < and <=, the smallest for > and >=."""
        if any(math.isnan(x) for x in xs):
            return math.nan
        return max(xs) if self.op in ("<", "<=") else min(xs)


@dataclass(frozen=True)
class Check:
    """A control the run must pass before the manuscript means anything: the condition over the rows of candidates."""

    name: str
    candidates: str | tuple[str, ...]
    condition: str
    summary: str = "median"

    def __post_init__(self) -> None:
        Condition(self.condition)
        if self.summary not in ("median", "every") and SHARE.match(self.summary) is None:
            raise ValueError(f"check {self.name}: summary {self.summary!r}: median, every, 'at least X' or 'at most X'")

    def covers(self, candidate: str) -> bool:
        if self.candidates == "*":
            return True
        return candidate in ((self.candidates,) if isinstance(self.candidates, str) else self.candidates)

    def judge(self, rows: list[Mapping]) -> tuple[bool, str]:
        """Passed, and the value it stood on in words (median 13.97; worst of 25 -9.46; 23 of 25)."""
        condition = Condition(self.condition)
        if not rows:
            return False, "no rows"

        xs = [condition.value(row) for row in rows]
        if self.summary == "median":
            finite = [x for x in xs if not math.isnan(x)]
            m = statistics.median(finite) if finite else math.nan
            return condition.holds(m), f"median {m:+.4g} of {len(finite)}"
        if self.summary == "every":
            worst = condition.worst(xs)
            return all(condition.holds(x) for x in xs), f"worst {worst:+.4g} of {len(xs)}"
        side, share = SHARE.match(self.summary).groups()
        n = sum(condition.holds(x) for x in xs)
        ok = n >= float(share) * len(xs) if side == "at least" else n <= float(share) * len(xs)
        return ok, f"{n} of {len(xs)} satisfy it"


@dataclass(frozen=True)
class Power:
    """
    The effect the test must be able to see: `share` of the reference candidate's median `effect` (the excess over
    its null), at `power` against the manuscript unit's own null sd (`sd`). A "no" with less power is "weak".
    """

    effect: str
    sd: str
    reference: str
    share: float = 0.25
    power: float = 0.8


@dataclass(frozen=True)
class Rule:
    """
    holds: the condition a manuscript unit must satisfy for "holds"; checks: the controls; power: the effect it
    must see (None: no "no" can be given, only "weak"); show: the keys the table prints; prediction: what is
    expected, in words, written before; changes: changes of the tool made after an earlier look (known before this
    run, so part of what is fixed).
    """

    holds: str
    checks: tuple[Check, ...]
    power: Power | None
    show: tuple[str, ...]
    prediction: str
    changes: str = "none"

    def __post_init__(self) -> None:
        Condition(self.holds)
        names = [check.name for check in self.checks]
        if len(set(names)) != len(names):
            raise ValueError(f"checks named twice: {names}")

    def as_dict(self) -> dict:
        return asdict(self)


def registration_sha(registration: Mapping) -> str:
    return hashlib.sha256(canonical(registration).encode("utf-8")).hexdigest()


def canonical(registration: Mapping) -> str:
    return json.dumps(registration, sort_keys=True, ensure_ascii=False, indent=1)


def verify_header(printout: str) -> str:
    """
    The sha256 of the registration in a printout's header, checked against the registration printed under it.

    Raises:
        ValueError: No header, or a registration whose hash is not the one printed (edited after the run).
    """
    found = SHA_LINE.search(printout)
    if found is None or BEGIN not in printout or END not in printout:
        raise ValueError("no box.control header in the printout")

    body = printout.split(BEGIN, 1)[1].split(END, 1)[0]
    sha = registration_sha(json.loads(body))
    if sha != found.group(1):
        raise ValueError(f"the registration does not match its hash: printed {found.group(1)[:12]}, computed {sha[:12]}")
    return sha
