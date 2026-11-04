"""
The programs of wave 3 of short_programs: the e / i step by a clock other than the paragraph (RemoteFox 4 Nov 2026: "udělal
bych to pozpátku, ale všechno"; the babble `qokeey qokey qokeed okedy` of f76r.3 and neighbouring words differing in the
count of e or i, I213, I219, I220, I224). The state is a register of the reading (ei_step.ClockProgram), never a free
choice: a paragraph's settings stay what they were, so the straightener's space of tables is not doubled as under `para`
(wave 2: 877 of 4 392 programs had a lower V with the step than without it).

Families  a kind x a clock x a period x a variation (VARIATIONS of ei_step, all five):
          fixed    the fixed quarter, whole items (wave 2's list, short_programs_w2.json): clocks letter, word, line
          cuts     the fixed cuts by the thread on one quarter (the same list): letter, word, line
          walks    the bases x the walks +1 / -1 / +2 by letter, word or line: the clock `quarter` (a pattern over the four
                   quarters), and letter, word, line as a register of its own beside the walk's (ei_step.ClockWalk)
          driven   the bases x the five driven walks: the clock `quarter` only (a driven walk's move by the piece is a table
                   per cell, a second register beside it is not built)
          Periods 2 to 4: letter every non-constant pattern that is no shorter one repeated (the counter starts at the
          word's start), word and line one per rotation (a free start per paragraph). `quarter`: every non-constant
          pattern of the four quarters whose book differs from the program's own and from the patterns before it
          (bundled, short_programs_w3ei.json).
Merges    the programs of wave 2's list only, so a variation that changes no cell the copy writes is not listed; the
          programs of a family by position, base-major, so a job takes every N-th.
"""

from __future__ import annotations

import json
import functools
import itertools
from dataclasses import dataclass

from box import job
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_wave

W2_FILE = "short_programs_w2.json"
W3_FILE = "short_programs_w3ei.json"
KINDS = ("fixed", "cuts", "walks", "driven")
CLOCKS = ("letter", "word", "line", "quarter")
PERIODS = ei.PERIODS
VARIATIONS = ei.VARIATIONS
KIND_TAGS = {"fixed": "fix", "cuts": "cut", "walks": "step", "driven": "drive"}
VARIATION_TAGS = {"opposite": "opp", "i+1": "ip1", "i-1": "im1", "e+1": "ep1", "e-1": "em1"}


@dataclass(frozen=True)
class Family:
    """A family of wave 3: kind, clock, period (None for `quarter`), variation."""

    kind: str
    clock: str
    period: int | None
    variation: str

    def __post_init__(self) -> None:
        if self.kind not in KINDS or self.clock not in CLOCKS or self.variation not in VARIATIONS:
            raise ValueError(f"no family {self}")
        if (self.clock == "quarter") != (self.period is None):
            raise ValueError(f"a period goes with the clocks letter, word, line only: {self}")
        if self.period is not None and self.period not in PERIODS:
            raise ValueError(f"the period is one of {PERIODS}, not {self.period}")
        walking = self.kind in ("walks", "driven")
        if self.clock == "quarter" and not walking:
            raise ValueError(f"the clock `quarter` needs a walk: {self}")
        if self.kind == "driven" and self.clock != "quarter":
            raise ValueError(f"a driven walk takes the clock `quarter` only: {self}")

    @property
    def clock_tag(self) -> str:
        return self.clock if self.period is None else f"{self.clock}{self.period}"

    @property
    def tag(self) -> str:
        """The family part of a job's name: w3eifix_word2_ip1, w3eistep_quarter_opp."""
        return f"w3ei{KIND_TAGS[self.kind]}_{self.clock_tag}_{VARIATION_TAGS[self.variation]}"

    @property
    def name(self) -> str:
        return f"{self.kind} {self.clock_tag} {self.variation}"


def families(
    kinds: tuple[str, ...] = KINDS,
    clocks: tuple[str, ...] = CLOCKS,
    periods: tuple[int, ...] = PERIODS,
    variations: tuple[str, ...] = VARIATIONS,
) -> list[Family]:
    """Every family of the wave within the given kinds, clocks, periods and variations."""
    out = []
    for kind, clock, variation in itertools.product(kinds, clocks, variations):
        for period in [None] if clock == "quarter" else periods:
            try:
                out.append(Family(kind, clock, period, variation))
            except ValueError:
                continue
    return out


def family_named(tag: str) -> Family:
    """The family of a job's tag (Family.tag)."""
    kind_tag, clock_tag, variation_tag = tag.removeprefix("w3ei").split("_")
    kind = next(k for k, v in KIND_TAGS.items() if v == kind_tag)
    variation = next(k for k, v in VARIATION_TAGS.items() if v == variation_tag)
    clock = clock_tag.rstrip("0123456789")
    period = int(clock_tag[len(clock) :]) if clock != "quarter" else None
    return Family(kind, clock, period, variation)


def patterns(clock: str, period: int) -> list[tuple[int, ...]]:
    """The patterns of a clock with a counter: letter from the word's start, word and line up to rotation."""
    return ei.binary_patterns(period, clock != "letter")


def quarter_patterns() -> list[tuple[int, ...]]:
    return [p for p in itertools.product((0, 1), repeat=st.QUARTERS) if len(set(p)) > 1]


@functools.cache
def wave2() -> dict:
    return json.loads(job.bundle_file(W2_FILE).read_text())


@functools.cache
def bundled() -> dict:
    return json.loads(job.bundle_file(W3_FILE).read_text())


def base_of(name: str) -> str:
    """The program of a name of wave 2's list without its step by paragraph."""
    return name.partition(ei.PARA_MARK)[0]


def kind_walks(kind: str) -> list[st.Walk]:
    return [w for w in ei_wave.walks() if (w.drive is not None) == (kind == "driven")]


def walk_bases(variation: str) -> list[str]:
    return [base_of(n) for n in wave2()["bases"][variation]]


def quarter_pairs(variation: str) -> list[tuple[str, str]]:
    """(base, pattern) of the clock `quarter` in the bundled order."""
    kept = bundled()["quarter"][variation]
    return [(base, pattern) for base, found in zip(walk_bases(variation), kept) for pattern in found]


def size(family: Family) -> int:
    if family.kind in ("fixed", "cuts"):
        return len(wave2()[family.kind][family.variation]) * len(patterns(family.clock, family.period))
    walks = len(kind_walks(family.kind))
    if family.clock == "quarter":
        return len(quarter_pairs(family.variation)) * walks
    return len(walk_bases(family.variation)) * walks * len(patterns(family.clock, family.period))


def step_of(family: Family, pattern: tuple[int, ...] | str) -> ei.EiStep:
    pattern = tuple(int(x) for x in pattern)
    return ei.EiStep(family.variation, family.clock, pattern)


def programs(family: Family, indices: range) -> list[ei.ClockProgram]:
    """The programs of a family by position: base-major, then (walks) the walk, then the pattern."""
    if family.kind in ("fixed", "cuts"):
        names = wave2()[family.kind][family.variation]
        found = patterns(family.clock, family.period)
        return [
            ei.ClockProgram(ei.program_named(base_of(names[k // len(found)])), step_of(family, found[k % len(found)]))
            for k in indices
        ]
    walks = kind_walks(family.kind)
    if family.clock == "quarter":
        pairs = quarter_pairs(family.variation)
        return [
            ei.ClockProgram(
                ei.program_named(f"{walks[k % len(walks)].name}+{pairs[k // len(walks)][0]}"),
                step_of(family, pairs[k // len(walks)][1]),
            )
            for k in indices
        ]
    bases = walk_bases(family.variation)
    found = patterns(family.clock, family.period)
    per_base = len(walks) * len(found)
    out = []
    for k in indices:
        base, rest = divmod(k, per_base)
        walk, pattern = divmod(rest, len(found))
        out.append(
            ei.ClockProgram(ei.program_named(f"{walks[walk].name}+{bases[base]}"), step_of(family, found[pattern]))
        )
    return out


def family_of_program(program: ei.ClockProgram) -> Family:
    """The family a program of the wave belongs to."""
    base = program.program
    if base.walk is None:
        kind = "cuts" if base.output in st.FIXED_CUTS else "fixed"
    else:
        kind = "driven" if base.walk.drive is not None else "walks"
    period = None if program.step.clock == "quarter" else program.step.period
    return Family(kind, program.step.clock, period, program.variation)


def kept_quarter_patterns(ctx, base: str, variation: str) -> list[str]:
    """
    The patterns of the clock `quarter` over a walk's base whose book differs from the base's own and from every pattern
    before it (the book of a walk's base is the same under every walk).
    """
    program = ei.program_named(f"next.letter+{base}")
    own = ctx.book(program)
    seen = {st.fingerprint(own)}
    kept = []
    for pattern in quarter_patterns():
        book = ctx.book(ei.ClockProgram(program, ei.EiStep(variation, "quarter", pattern)))
        mark = st.fingerprint(book)
        if mark not in seen:
            seen.add(mark)
            kept.append("".join(map(str, pattern)))
    return kept
