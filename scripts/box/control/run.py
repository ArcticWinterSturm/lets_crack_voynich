"""
One control run: the rule registered and printed first, then every row measured by the family's one measure
(candidates of the control, units of the manuscript, rows beside them, post hoc rows), then the checks, the power
and the verdict in one word.

Verdict  per manuscript unit: "holds" when the rule's condition holds; otherwise "no" when the test has the power
         of the rule (Power) at that unit, "weak" when it has not (or no power was declared); "undecided" when the
         statistic is NaN. Overall: "control failed" when a check fails (the units' words are printed beside, not
         taken); else the units' word when they agree, "undecided" when they do not.
Power    effect E = share x the reference candidate's median `effect`; at a unit with null sd s and the rule's
         threshold t (|t| of the condition, a z) the power is Phi(|E| / s - |t|); the effect seen at the rule's power
         is (|t| + Phi^-1(power)) x s, printed beside as a share of the reference's median.
Nulls    a measure brings its own null and z (the rows carry it), or the box makes one: measure(null_text(...)) over
         `draws` draws gives the null mean and sd of `value`, and the row gets "null mean", "null sd", "excess", "z".
"""

from __future__ import annotations

import sys
import math
import time
import random
import hashlib
import inspect
import datetime
import statistics
import dataclasses
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass
from collections.abc import Mapping
from collections.abc import Callable
from collections.abc import Iterable

from box import sources
from box.control import streams as derived
from box.control.rule import END
from box.control.rule import Rule
from box.control.plant import Book
from box.control.rule import BEGIN
from box.control.rule import Check
from box.control.plant import plants
from box.control.text import Written
from box.control import rule as rules
from box.control.rule import Condition
from box.control.plant import PlantSpec
from box.control.negatives import negative
from box.control.negatives import null_text
from box.control.negatives import STANDARD_NEGATIVES

VERSION = "0.1"
KINDS = ("candidate", "manuscript", "beside", "post hoc")
VERDICTS = ("holds", "no", "weak", "undecided", "control failed")
SIDE_SEED = 1_000_003
STREAMS = ("run", "row")

Measure = Callable[..., Mapping | object]


@dataclass
class Row:
    kind: str
    name: str
    text: str
    values: dict[str, object]


@dataclass
class UnitVerdict:
    unit: str
    word: str
    value: float
    power: float
    seen: float
    seen_share: float
    reason: str


@dataclass
class Verdict:
    word: str
    units: list[UnitVerdict]
    checks: list[tuple[str, bool, str]]
    failed: list[str] = field(default_factory=list)


class Control:
    """
    A control run. name: the family or script; rule: the Rule; measure: the family's measure, called as
    measure(data, rng) on every row (data is whatever the family hands to it: a Written, tokens ...); seed: the
    seed of `rng`, the stream the family and the box draw from in the order they are called; spec: the PlantSpec
    of the plants (None: no plant); script: the file of the family (its sha256 goes into the registration);
    alphabet: the alphabet the family reads in (box.sources.fingerprint of it goes into the registration, so a
    new canon or reading is a new registration and a checkpoint of the old one is not resumed).
    side_rng is a second stream for post hoc rows, so that they never move the numbers of the registered ones.
    streams: "run" (one stream `rng` through the rows in the order they are measured) or "row" (every row and the
    null of every row draw from their own stream, box.control.streams of the seed, the row's kind, name and text,
    so a row's numbers do not depend on the rows before it or their order; the family takes its own draws, plants
    and the like, from stream(*parts)). "row" goes into the registration; "run" leaves it as it was.
    """

    def __init__(self, name: str, rule: Rule, measure: Measure, seed: int, spec: PlantSpec | None = None, script: str | Path | None = None, alphabet: sources.Alphabet = sources.CANON, streams: str = "run") -> None:
        if streams not in STREAMS:
            raise ValueError(f"streams {streams!r} is not one of {', '.join(STREAMS)}")

        self.name = name
        self.streams = streams
        self._rule = rule
        self.measure = measure
        self.seed = seed
        self.rng = random.Random(derived.salted_seed(seed))
        self.side_rng = random.Random(derived.salted_seed(seed + SIDE_SEED))
        self.rows: list[Row] = []
        self.registration = {
            "box.control": VERSION,
            "name": name,
            "rule": rule.as_dict(),
            "measure": f"{measure.__module__}.{measure.__qualname__}",
            "measure sha256": source_sha(measure),
            "script": Path(script).name if script else None,
            "script sha256": file_sha(Path(script)) if script else None,
            "seed": seed,
            "plant": spec.as_dict() if spec else None,
            "sources": sources.fingerprint(alphabet),
        }
        if streams != "run":
            self.registration["streams"] = streams
        if derived.SALT:
            self.registration["salt"] = derived.SALT
        self.sha = rules.registration_sha(self.registration)
        self.registered_at: str | None = None
        self.started = time.time()

    @property
    def rule(self) -> Rule:
        return self._rule

    def header(self, *provenance: str) -> str:
        """
        The first lines of the printout: provenance (sources.banner lines), the registration with its sha256 and
        the time in UTC. Nothing is measured before it is given, and it is given once.

        Raises:
            ValueError: A second header after rows were measured.
        """
        if self.rows:
            raise ValueError("the header was given and rows were measured: a new rule is a new run")

        self.registered_at = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        lines = [*provenance, f"CONTROL box.control {VERSION}: {self.name}", f"registered {self.registered_at} before any measurement; rule sha256 {self.sha}", BEGIN, rules.canonical(self.registration), END]
        lines += ["prediction (written before the run):", *("  " + x for x in self.rule.prediction.splitlines())]
        lines += ["changes of the tool after an earlier look (known before this run):", *("  " + x for x in self.rule.changes.splitlines())]
        return "\n".join(lines)

    def candidate(self, name: str, text: str, data, measure: Measure | None = None) -> Row:
        """A row of the control: candidate `name` (plant, negative, null, reference) on text `text`."""
        return self.add("candidate", name, text, data, measure, self.row_rng("candidate", name, text))

    def manuscript(self, unit: str, data, measure: Measure | None = None, verdict: bool = True) -> Row:
        """A unit of the manuscript (a hand, a page set); verdict=False: a row beside (rs_hook, another variable), no verdict."""
        kind = "manuscript" if verdict else "beside"
        return self.add(kind, unit, unit, data, measure, self.row_rng(kind, unit, unit))

    def post_hoc(self, name: str, text: str, data, measure: Measure | None = None) -> Row:
        """A row added after a look: printed as post hoc, never in a check or the verdict, drawn from side_rng."""
        return self.add("post hoc", name, text, data, measure, self.side_rng if self.streams == "run" else self.stream("post hoc", name, text))

    def stream(self, *parts: object) -> random.Random:
        """A stream of its own for the family's draws (a plant of a hand ...): box.control.streams of the seed and the parts."""
        return derived.rng(self.seed, *parts)

    def row_rng(self, kind: str, name: str, text: str) -> random.Random:
        return self.rng if self.streams == "run" else self.stream(kind, name, text)

    def add(self, kind: str, name: str, text: str, data, measure: Measure | None, rng: random.Random) -> Row:
        """
        Raises:
            ValueError: A row before the header was given.
        """
        if self.registered_at is None:
            raise ValueError("register the rule first: print(run.header()) before measuring anything")

        values = as_values((measure or self.measure)(data, rng))
        row = Row(kind, name, text, values)
        self.rows.append(row)
        return row

    def null(self, row: Row, texts: Iterable, value: str, measure: Measure | None = None) -> Row:
        """The box's null for a row: `value` of the measure over the null texts; the row gets null mean, null sd, excess, z."""
        if self.streams == "row":
            rng = self.stream("null", row.kind, row.name, row.text, value)
        else:
            rng = self.side_rng if row.kind == "post hoc" else self.rng
        xs = [float(as_values((measure or self.measure)(data, rng))[value]) for data in texts]
        mean = statistics.fmean(xs)
        sd = statistics.stdev(xs) if len(xs) > 1 else math.nan
        x = float(row.values[value])
        row.values.update({"null mean": mean, "null sd": sd, "excess": x - mean, "z": (x - mean) / sd if sd else math.nan, "null draws": len(xs)})
        return row

    def verdict(self) -> Verdict:
        """
        The checks, the power and the word.

        Raises:
            ValueError: A rule whose registration is not the one in the header.
        """
        if rules.registration_sha(dict(self.registration, rule=self.rule.as_dict())) != self.sha:
            raise ValueError("the rule changed after it was registered: the verdict takes only the rule of the header")

        checks = []
        for check in self.rule.checks:
            rows = [row.values for row in self.rows if row.kind in ("candidate", "manuscript", "beside") and check.covers(row.name)]
            ok, said = check.judge(rows)
            checks.append((check.name, ok, said))
        failed = [name for name, ok, _ in checks if not ok]
        units = [self.unit_verdict(row) for row in self.rows if row.kind == "manuscript"]
        words = {u.word for u in units}
        if failed:
            word = "control failed"
        elif len(words) == 1:
            word = words.pop()
        else:
            word = "undecided"
        return Verdict(word, units, checks, failed)

    def unit_verdict(self, row: Row) -> UnitVerdict:
        condition = Condition(self.rule.holds)
        x = condition.value(row.values)
        power, seen, share = self.power_at(row)
        if math.isnan(x):
            return UnitVerdict(row.name, "undecided", x, power, seen, share, "the statistic is NaN")
        if condition.holds(x):
            return UnitVerdict(row.name, "holds", x, power, seen, share, f"{self.rule.holds}")
        if self.rule.power is None:
            return UnitVerdict(row.name, "weak", x, power, seen, share, "no power declared, so no 'no'")
        if math.isnan(power) or power < self.rule.power.power:
            return UnitVerdict(row.name, "weak", x, power, seen, share, f"power {power:.2f} under {self.rule.power.power}")
        return UnitVerdict(row.name, "no", x, power, seen, share, f"not {self.rule.holds}, power {power:.2f}")

    def power_at(self, row: Row) -> tuple[float, float, float]:
        """Power at the rule's effect, the effect seen at the rule's power, and that effect as a share of the reference's median."""
        p = self.rule.power
        if p is None:
            return math.nan, math.nan, math.nan

        reference = [float(r.values[p.effect]) for r in self.rows if r.kind == "candidate" and r.name == p.reference and not math.isnan(float(r.values[p.effect]))]
        sd = float(row.values.get(p.sd, math.nan))
        if not reference or not sd or math.isnan(sd):
            return math.nan, math.nan, math.nan

        median = statistics.median(reference)
        t = abs(Condition(self.rule.holds).threshold)
        power = normal_cdf(abs(p.share * median) / sd - t)
        seen = (t + normal_quantile(p.power)) * sd
        return power, seen, seen / abs(median) if median else math.nan

    def report(self, verdict: Verdict | None = None) -> str:
        """The table (candidates as median [min max] over their texts, every manuscript row), checks, power, verdict."""
        verdict = verdict or self.verdict()
        keys = self.rule.show
        out = ["", "=" * 110, f"CONTROL TABLE ({self.name}): candidates as median [min max] over their texts; manuscript rows as measured", f"  {'row':28}{'texts':>6}" + "".join(f"{k:>27}" for k in keys)]
        for kind in ("candidate", "manuscript", "beside", "post hoc"):
            names = list(dict.fromkeys(row.name for row in self.rows if row.kind == kind))
            for name in names:
                rows = [row.values for row in self.rows if row.kind == kind and row.name == name]
                label = f"{name}{' (post hoc)' if kind == 'post hoc' else ' (beside)' if kind == 'beside' else ''}"
                out.append(f"  {label:28}{len(rows):>6}" + "".join(f"{cell([r.get(k, math.nan) for r in rows]):>27}" for k in keys))
        out += ["", "CHECKS (fixed in the registration)"]
        check_of = {c.name: c for c in self.rule.checks}
        for name, ok, said in verdict.checks:
            c = check_of[name]
            out.append(f"  {name:10} {c.condition} over {c.candidates if isinstance(c.candidates, str) else ', '.join(c.candidates)} ({c.summary}): {said}  -> {'pass' if ok else 'FAIL'}")
        if self.rule.power:
            p = self.rule.power
            out += ["", f"POWER: the effect to see = {p.share} x the median {p.effect} of '{p.reference}', at power {p.power}, against each unit's null sd ({p.sd})"]
        out += ["", f"VERDICT (rule: {self.rule.holds} per unit)"]
        for u in verdict.units:
            out.append(f"  {u.unit:20} value {u.value:+.4g}  power {u.power:.2f}, effect seen at power {u.seen:.4g} = {u.seen_share:.2f} of the reference  -> {u.word} ({u.reason})")
        tail = f" (checks failed: {', '.join(verdict.failed)}; the units' words are not a verdict)" if verdict.failed else ""
        out.append(f"  VERDICT: {verdict.word}{tail}")
        out.append(f"  rule sha256 {self.sha}, registered {self.registered_at}; {len(self.rows)} rows, {time.time() - self.started:.0f} s")
        return "\n".join(out)


def standard(run: Control, spec: PlantSpec, generate: Callable, hands: dict, book: Book, negatives: Iterable[str] = STANDARD_NEGATIVES, nulls: Iterable[str] = ("words",), prepare: Callable | None = None, value: str | None = None, null_draws: int = 0, null_kind: str = "words", target: bool = False, units: Iterable[str] | None = None) -> None:
    """
    The usual order for a new family: every plant (generate(plant, rng) -> Written), every negative in the plant's
    frame, every null of the plant, then every manuscript unit. prepare(text) turns a Written into what the measure
    takes (default: the Written itself). With `value` and `null_draws` the box adds its own null (null_kind) to
    every row. The candidates are "plant", the negatives by name and "null <kind>" (standard_checks names them so).

    target=True: the measure compares a text with a target, measure((text, target), rng). Every candidate is then
    measured in the plant's frame (target: the plant's own text, a second draw of the same machine and scribe;
    I205) and every negative and null also in the manuscript's frame (target: the hand of the plant's shape), as
    "<name> [plant frame]" and "<name> [manuscript frame]". The manuscript's own rows (the family's machine against
    each hand) are the family's to add then: what the machine writes from which text is its question.
    """
    prepare = prepare or (lambda text: text)
    kinds = list(nulls)
    for plant in plants(spec, book, hands, run.rng):
        written = generate(plant, run.rng)
        texts = {"plant": written}
        texts.update({name: negative(name, plant, book, spec, run.rng) for name in negatives})
        texts.update({f"null {kind}": null_text(written, kind, run.rng) for kind in kinds})
        if target:
            own = prepare(generate(plant, run.rng))
            shape = prepare(hands[spec.shape])
            for name, text in texts.items():
                data = prepare(text)
                run.candidate(f"{name} [plant frame]", plant.name, (data, own))
                if name != "plant":
                    run.candidate(f"{name} [manuscript frame]", plant.name, (data, shape))
        else:
            for name, text in texts.items():
                with_null(run, run.candidate(name, plant.name, prepare(text)), text, prepare, value, null_draws, null_kind)
        print(f"  {plant.name}  [{time.time() - run.started:.0f} s]", file=sys.stderr, flush=True)
    if target:
        return

    for unit in units or hands:
        with_null(run, run.manuscript(unit, prepare(hands[unit])), hands[unit], prepare, value, null_draws, null_kind)


def standard_checks(holds: str, negatives: Iterable[str] = STANDARD_NEGATIVES, nulls: Iterable[str] = ("words",), plant: float = 0.9, others: float = 0.1, target: bool = False) -> tuple[Check, ...]:
    """
    The checks of standard(): the plant satisfies the rule's condition in at least `plant` of its texts, every
    negative and null in at most `others` (with target in both frames, the plant in its own).
    """
    rows = [*negatives, *(f"null {kind}" for kind in nulls)]
    if not target:
        return (Check("plant", "plant", holds, f"at least {plant}"), *(Check(name, name, holds, f"at most {others}") for name in rows))

    out = [Check("plant", "plant [plant frame]", holds, f"at least {plant}")]
    for name in rows:
        out += [Check(f"{name} [plant frame]", f"{name} [plant frame]", holds, f"at most {others}"), Check(f"{name} [manuscript frame]", f"{name} [manuscript frame]", holds, f"at most {others}")]
    return tuple(out)


def with_null(run: Control, row: Row, text: Written, prepare: Callable, value: str | None, draws: int, kind: str) -> None:
    if value and draws:
        run.null(row, (prepare(null_text(text, kind, run.rng)) for _ in range(draws)), value)


def as_values(result) -> dict[str, object]:
    if dataclasses.is_dataclass(result):
        return dataclasses.asdict(result)
    return dict(result)


def cell(xs: list) -> str:
    finite = [float(x) for x in xs if isinstance(x, (int, float)) and math.isfinite(float(x))]
    if not finite:
        return "-"
    if len(xs) == 1:
        return fmt(finite[0])
    return f"{fmt(statistics.median(finite))} [{fmt(min(finite))} {fmt(max(finite))}]"


def fmt(x: float) -> str:
    return f"{x:.0f}" if abs(x) >= 100 else f"{x:.4f}" if abs(x) < 1 else f"{x:.3f}"


def normal_cdf(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def normal_quantile(p: float) -> float:
    return statistics.NormalDist().inv_cdf(p)


def source_sha(function) -> str:
    try:
        source = inspect.getsource(function)
    except (OSError, TypeError):
        return "no source"
    return hashlib.sha256(source.encode("utf-8")).hexdigest()


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
