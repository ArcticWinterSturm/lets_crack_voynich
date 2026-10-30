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

VERDICTS = ("platí", "ne", "slabé", "zčásti", "nerozhodnuto", "popis", "kontrola neprošla", "spadla")
CONTROL_VERDICTS = {
    "holds": "platí",
    "no": "ne",
    "weak": "slabé",
    "undecided": "nerozhodnuto",
    "control failed": "kontrola neprošla",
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
    against the null only); what says in Czech what the control was and what it gave.
    """

    passed: bool | None
    what: str
    numbers: tuple[Number, ...] = ()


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
        values["numbers"] = tuple(Number(**number) for number in values.get("numbers", ()))
        check = dict(values["check"])
        check.setdefault("passed", None)
        check["numbers"] = tuple(Number(**number) for number in check.get("numbers", ()))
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
