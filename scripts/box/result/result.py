"""
The contract of an analysis of the battery: run(sources) -> Result. A Result is what one analysis says, with its
numbers named and with their units, its null and its control (passed or not, with numbers), its verdict in a word,
its FAKTA codes, and where its text came from (the transcription and the alphabet profile) and when.

The sentences (sentence, Check.what, Number.label) are Czech: they go into analysis.md for RemoteFox as they are.
Everything else is English like the rest of the scripts.
"""

from __future__ import annotations

import math
import numbers
import statistics
import dataclasses
from dataclasses import dataclass

from box.result.margin import Bound
from box.result.margin import MARGIN

HOLDS = "holds"
NO = "no"
WEAK = "weak"
PARTLY = "partly"
UNDECIDED = "undecided"
DESCRIPTION = "description"
CHECK_FAILED = "check failed"
BORDERLINE = "borderline"
UNREPEATED = "borderline (not repeated)"
CRASHED = "crashed"
VERDICTS = (HOLDS, NO, WEAK, PARTLY, UNDECIDED, DESCRIPTION, CHECK_FAILED, BORDERLINE, UNREPEATED, CRASHED)
WITH_MARGIN = "with margin"
ON_THE_LINE = "on the line (failed)"
NO_DECIDING_NUMBER = "no deciding number"
STANDINGS = ("", WITH_MARGIN, BORDERLINE, UNREPEATED, ON_THE_LINE, NO_DECIDING_NUMBER)
REPEATS = 5
CONTROL_VERDICTS = {
    "holds": HOLDS,
    "no": NO,
    "weak": WEAK,
    "undecided": UNDECIDED,
    "control failed": CHECK_FAILED,
}
LEGACY = {
    "platí": HOLDS,
    "ne": NO,
    "slabé": WEAK,
    "zčásti": PARTLY,
    "nerozhodnuto": UNDECIDED,
    "popis": DESCRIPTION,
    "kontrola neprošla": CHECK_FAILED,
    "hraniční": BORDERLINE,
    "hraniční (neopakováno)": UNREPEATED,
    "spadla": CRASHED,
    "s rezervou": WITH_MARGIN,
    "na hranici, neprošla": ON_THE_LINE,
    "bez rozhodujícího čísla": NO_DECIDING_NUMBER,
}
COSTS = ("light", "heavy")


@dataclass(frozen=True, slots=True)
class Number:
    """One named number: name is the key the diff matches on (stable across runs), label its Czech words for analysis.md."""

    name: str
    value: float
    unit: str = ""
    label: str = ""

    def __post_init__(self) -> None:
        plain = int(self.value) if isinstance(self.value, numbers.Integral) and not isinstance(self.value, bool) else float(self.value)
        object.__setattr__(self, "value", plain)

    def said(self) -> str:
        """The number in Czech for analysis.md: label, value with a decimal comma, unit."""
        return f"{self.label or self.name} {czech(self.value)}{' ' + self.unit if self.unit else ''}"


@dataclass(frozen=True, slots=True)
class Check:
    """
    The control of the analysis. passed is None when the analysis has none (a description: its numbers stand
    against the null only); what says in Czech what the control was and what it gave. bounds: the deciding numbers
    against their thresholds (box.result.margin; with one group passed exactly when every one holds, with several
    the analysis says how the groups make passed); the analysis gives them.
    The battery fills the rest: repeats and repeat_margins (passed and the margin in each of the REPEATS draws of
    other salts, when the control was near its threshold) and standing (STANDINGS, the borderline rule).
    """

    passed: bool | None
    what: str
    numbers: tuple[Number, ...] = ()
    bounds: tuple[Bound, ...] = ()
    repeats: tuple[bool, ...] = ()
    repeat_margins: tuple[float, ...] = ()
    standing: str = ""

    def __post_init__(self) -> None:
        if self.standing not in STANDINGS:
            raise ValueError(f"standing {self.standing!r} is not one of {STANDINGS}")
        if len(self.groups()) == 1 and self.passed is not None and all(b.holds() for b in self.bounds) != self.passed:
            said = ", ".join(f"{b.name} {b.value:.4g} {b.op} {b.threshold:g}" for b in self.bounds)
            raise ValueError(f"the check says passed={self.passed} but its bounds say otherwise: {said}")

    def groups(self) -> dict[str, list[Bound]]:
        out: dict[str, list[Bound]] = {}
        for found in self.bounds:
            out.setdefault(found.group, []).append(found)
        return out

    def margin(self) -> float:
        """
        The margin of the group nearest to its threshold, in sigma (NaN without bounds): a group's margin is its
        nearest bound's signed distance (positive: the group passes).
        """
        margins = [min(b.distance() for b in group) for group in self.groups().values()]
        return min(margins, key=abs, default=math.nan)

    def nearest(self) -> Bound:
        """
        The bound that stands on the margin.

        Raises:
            ValueError: A check without bounds.
        """
        if not self.bounds:
            raise ValueError("a check without bounds has no nearest bound")
        group = min(self.groups().values(), key=lambda bounds: abs(min(b.distance() for b in bounds)))
        return min(group, key=lambda b: b.distance())

    def near(self) -> bool:
        """Whether the control is near its threshold: it has bounds and its margin is under MARGIN either way."""
        return bool(self.bounds) and abs(self.margin()) < MARGIN


@dataclass(frozen=True, slots=True)
class Result:
    """
    What one analysis says. name is the script's stem, title its Czech name in analysis.md. The analysis fills
    everything up to banner; the battery (stamped) fills script, transcription, alphabet, alphabet_sha, started,
    seconds and log.
    """

    name: str
    title: str
    question: str
    sentence: str
    numbers: tuple[Number, ...]
    null: str
    check: Check
    verdict: str
    facts: tuple[str, ...] = ()
    reads: str = ""
    banner: str = ""
    script: str = ""
    transcription: str = ""
    alphabet: str = ""
    alphabet_sha: str = ""
    started: str = ""
    seconds: float = 0.0
    log: str = ""
    analysis_verdict: str = ""

    def __post_init__(self) -> None:
        if self.verdict not in VERDICTS:
            raise ValueError(f"{self.name}: verdict {self.verdict!r} is not one of {', '.join(VERDICTS)}")
        names = [number.name for number in self.numbers]
        if len(names) != len(set(names)):
            raise ValueError(f"{self.name}: two numbers of one name in {names}")

    def number(self, name: str) -> Number:
        """
        Raises:
            KeyError: No number of that name.
        """
        for number in self.numbers:
            if number.name == name:
                return number
        raise KeyError(f"{self.name}: no number {name!r}")

    def as_dict(self) -> dict[str, object]:
        return dataclasses.asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> Result:
        values = dict(data)
        for key in ("verdict", "analysis_verdict"):
            values[key] = LEGACY.get(values.get(key, ""), values.get(key, ""))
        values["numbers"] = tuple(Number(**number) for number in values.get("numbers", ()))
        check = dict(values["check"])
        check.setdefault("passed", None)
        check.pop("margin", None)
        check["standing"] = LEGACY.get(check.get("standing", ""), check.get("standing", ""))
        check["numbers"] = tuple(Number(**number) for number in check.get("numbers", ()))
        check["bounds"] = tuple(Bound(**found) for found in check.get("bounds", ()))
        check["repeats"] = tuple(check.get("repeats", ()))
        check["repeat_margins"] = tuple(check.get("repeat_margins", ()))
        values["check"] = Check(**check)
        values["facts"] = tuple(values.get("facts", ()))
        return cls(**values)


def alphabet_aware(module) -> bool:
    """
    Whether the alphabet profile reaches the analysis: its ALPHABET_AWARE, True when it does not say.

    Raises:
        ValueError: ALPHABET_AWARE that is not a bool.
    """
    aware = getattr(module, "ALPHABET_AWARE", True)
    if not isinstance(aware, bool):
        raise ValueError(f"{module.__name__}: ALPHABET_AWARE {aware!r} is not a bool")
    return aware


def from_control(word: str) -> str:
    """The verdict of box.control (holds, no, weak, undecided, control failed) in the words of the documents."""
    return CONTROL_VERDICTS[word]


def czech(value: float) -> str:
    """A number as the documents write it: an int with thin spaces, a float with a decimal comma (3 to 0 places)."""
    if isinstance(value, bool):
        return "ano" if value else "ne"
    if isinstance(value, int) or (isinstance(value, float) and value.is_integer() and abs(value) >= 1000):
        return f"{int(value):,}".replace(",", " ")
    if math.isnan(value):
        return "–"
    size = abs(value)
    places = 3 if size < 1 else 2 if size < 10 else 1 if size < 100 else 0
    return f"{value:.{places}f}".replace(".", ",").replace("-", "−")


def stamped(
    result: Result, script: str, transcription: str, profile: dict[str, str], started: str, seconds: float, log: str
) -> Result:
    """The Result with what the battery knows of the run: the script, the text it was given, when and how long."""
    return dataclasses.replace(
        result,
        script=script,
        transcription=transcription,
        alphabet=profile["name"],
        alphabet_sha=profile["sha"],
        started=started,
        seconds=seconds,
        log=log,
    )


def control_passed(verdict) -> bool | None:
    """Whether the checks of a box.control Verdict passed; None when the rule has no check."""
    return None if not verdict.checks else not verdict.failed


def row_value(run, name: str, key: str) -> float:
    """
    The median of `key` over the rows of a box.control run named `name` (a candidate has a row per text).

    Raises:
        KeyError: No row of that name.
    """
    values = [float(row.values[key]) for row in run.rows if row.name == name]
    if not values:
        raise KeyError(f"{run.name}: no row {name!r}")
    return statistics.median(values)


def borderline(found: Result, repeats: list[Result] | None) -> Result:
    """
    The battery's rule for a control near its threshold (RemoteFox 30 Oct 2026: a control holds only when it passes
    with a margin or in the majority of several independent draws; a borderline result is marked so, not as a fact).
    With a margin (or no control, or a crash) the verdict stays. Near the threshold: repeats are the same analysis in
    the draws of salts 1 to REPEATS; passed in their majority -> "borderline", else "check failed"; repeats None
    (a heavy analysis, not repeated) -> "borderline (not repeated)". analysis_verdict keeps the analysis's own word.

    Raises:
        ValueError: Repeats whose deciding numbers are all the original's (the salt reached no draw of the control).
    """
    kept = dataclasses.replace(found, analysis_verdict=found.verdict)
    check = found.check
    if found.verdict == CRASHED or check.passed is None:
        return kept
    if not check.bounds:
        return dataclasses.replace(kept, check=dataclasses.replace(check, standing=NO_DECIDING_NUMBER))
    if not check.near():
        return dataclasses.replace(kept, check=dataclasses.replace(check, standing=WITH_MARGIN))
    if repeats is None:
        return dataclasses.replace(kept, verdict=UNREPEATED, check=dataclasses.replace(check, standing=UNREPEATED))

    values = [tuple(b.value for b in again.check.bounds) for again in repeats]
    if all(v == tuple(b.value for b in check.bounds) for v in values):
        raise ValueError(f"{found.name}: the {len(repeats)} draws of other salts gave the very numbers of the control: the salt reached none of its draws")
    passes = tuple(bool(again.check.passed) for again in repeats)
    majority = sum(passes) * 2 > len(passes)
    standing = BORDERLINE if majority else ON_THE_LINE
    repeated = dataclasses.replace(check, repeats=passes, repeat_margins=tuple(again.check.margin() for again in repeats), standing=standing)
    return dataclasses.replace(kept, verdict=BORDERLINE if majority else CHECK_FAILED, check=repeated)
