"""
Cuts driven by a state (RemoteFox 3 Nov 2026: "opiš dva nebo tři znaky pod nití, v podstatě odřízni nití doprava nebo
doleva", "oil a tak je v rukopisu fakt málo", next to each other almost whole words and short pieces; 4 Nov: "udělal bych
to pozpátku, ale všechno"). A program copies the item under the thread by one of two fixed cuts, A or B, and a state
says which:

  first   the first piece of every word by A, the rest of the word by B (the state goes back to A at a word's start).
          Written `<input>+<steps>+first:A:B`.
  turns   A and B take turns letter by letter, the phase running on across words, any phase at a paragraph's start (a
          word not read hides how many letters it had, so the phase is chosen again after it, as the walks by letter).
          Unordered: the free start holds both orders. Written `<input>+<steps>+turns:A:B`.

Rules     RULES: the whole item, the sign under the thread, the seven by the thread (steps.BY_THREAD) and the windows of two
          or three signs across the thread (wnext2, wprev2, waround3). `sign` alone composes almost any word sign by sign,
          so every number is given with and without it.
Book      the program's settings x 17 letters x 4 slots: slot 0 the book of A, slot 1 the book of B (the input on one
          quarter, so one piece a cell), slots 2 and 3 empty; a setting where A or B writes nothing (gap rule `letter`) is
          no setting. The phase is a register of the reading beside the setting, the way a walk over the quarters is
          (reading.compiled_walk; `first` is the walk with the move steps.TAIL, `turns` is p12.letter over the two slots),
          so the reading, the plant and the straightener take it as a walk of two phases.
Input     one quarter (q1 .. q4); `any` is not listed (its numbers are inflated, README of the short programs).
Merges    programs whose books of A and of B are both the same are one (the cheapest name, chains() order); a pair whose
          books of A and B are equal is the fixed cut itself and is not listed.
"""

from __future__ import annotations

import sys
import json
import time
import itertools
import dataclasses
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc

RULES = ("item", "sign") + st.BY_THREAD + tuple(f"w{w}" for w in st.WINDOWS)
KINDS = ("first", "turns")
QUARTER_INPUTS = ("q1", "q2", "q3", "q4")
LIST_FILE = "short_programs_w3cut.json"
SIGN = "sign"
INF = 1 << 14
KIND_WORDS = {"first": "první kus slova podle A, zbytek podle B", "turns": "A a B se střídají po písmeni"}


def phase_walk(kind: str) -> st.Walk:
    """The state of a kind as a walk over the book's slots: A is slot 0, B slot 1."""
    if kind == "first":
        return st.Walk("cut.first", (0, 1), "letter", reset="word", drive=st.TAIL)
    if kind == "turns":
        return st.Walk("cut.turns", (0, 1), "letter")
    raise ValueError(f"kind is one of {KINDS}, not {kind!r}")


def pairs(kind: str, rules: tuple[str, ...] = RULES) -> list[tuple[str, str]]:
    """The (A, B) of a kind: ordered for `first`, unordered (RULES order) for `turns`."""
    if kind == "first":
        return [(a, b) for a in rules for b in rules if a != b]
    return list(itertools.combinations(rules, 2))


def family_key(kind: str, a: str, b: str) -> str:
    return f"{kind}:{a}:{b}"


@dataclass(frozen=True)
class StateCutProgram:
    """Input on one quarter, the steps, and the two cuts the state switches between."""

    input: str
    steps: tuple[str, ...]
    a: str
    b: str
    kind: str

    def __post_init__(self) -> None:
        if self.kind not in KINDS or self.a not in RULES or self.b not in RULES or self.a == self.b:
            raise ValueError(f"no cut driven by a state: {self.kind}:{self.a}:{self.b}")
        if self.input not in QUARTER_INPUTS:
            raise ValueError(f"a cut driven by a state is listed on one quarter, not {self.input!r}")

    @property
    def output(self) -> str:
        return family_key(self.kind, self.a, self.b)

    @property
    def name(self) -> str:
        return "+".join((self.input,) + self.steps + (self.output,))

    @property
    def walk(self) -> st.Walk:
        return phase_walk(self.kind)

    @property
    def choices(self) -> int:
        return 1

    @property
    def cost(self) -> int:
        """The steps, the dearer cut, a point for the register of the phase."""
        return st.input_cost(self.input) + sum(st.COST[s] for s in self.steps) + max(cost_of(self.a), cost_of(self.b)) + 1

    @property
    def base(self) -> str:
        return "+".join((self.input,) + self.steps)

    def part(self, rule: str) -> st.Program:
        return st.Program(self.input, self.steps, rule)

    def describe(self) -> str:
        head = st.Program(self.input, self.steps, "item").describe().rsplit(" → ", 1)[0]
        words = {"item": "celá položka", "sign": "znak pod nití"}
        a, b = (words.get(r, st.CUT_WORDS.get(r, r)) for r in (self.a, self.b))
        tail = f"první kus slova: {a}; zbytek: {b}" if self.kind == "first" else f"střídavě po písmeni: {a} / {b}"
        return f"{head} → {tail}"


def cost_of(rule: str) -> int:
    return st.COST[rule]


def program_named(name: str) -> StateCutProgram | st.Program:
    """A program of the list (`q1+next2+thread4+first:before:sign`), or a plain one of the earlier waves."""
    parts = name.split("+")
    if ":" not in parts[-1]:
        return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])
    kind, a, b = parts[-1].split(":")
    return StateCutProgram(parts[0], tuple(parts[1:-1]), a, b, kind)


def joined(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """The book of a state from the books of A and B ([settings, 17, 1] each): [settings, 17, 4]."""
    if a.shape[2] != 1 or b.shape[2] != 1:
        raise ValueError(f"A and B must write one piece a cell, not {a.shape[2]} and {b.shape[2]}")
    out = np.full((a.shape[0], st.NP, st.QUARTERS), -1, dtype=np.int64)
    out[:, :, 0] = a[:, :, 0]
    out[:, :, 1] = b[:, :, 0]
    out[~(a >= 0).any((1, 2)) | ~(b >= 0).any((1, 2))] = -1
    return out


@dataclass
class Context(sc.Context):
    """scoring.Context that also builds the books of the state cuts (the floor and the jobs build the same)."""

    def book(self, program) -> np.ndarray:
        if isinstance(program, StateCutProgram):
            return joined(self.composer.codebook(program.part(program.a)), self.composer.codebook(program.part(program.b)))
        return super().book(program)

    def with_page(self, sections: list, cuts: str | None = None) -> Context:
        base = super().with_page(sections, cuts)
        return Context(**{f.name: getattr(base, f.name) for f in dataclasses.fields(base)})


def context(sections: list | None = None, lines: list | None = None, unsure: str = "defined") -> Context:
    """The wave's context: f58r (his reading), the wheel with the tables of the fixed cuts."""
    sections = sections if sections is not None else rd.manuscript_sections(rd.PAGE, unsure)
    lines = lines if lines is not None else rd.manuscript_lines(rd.PAGE, unsure)
    return Context.of(sections, wheel=st.Wheel(fixed_cuts=True), lines=lines)


def chains() -> list[tuple[str, ...]]:
    """Every chain of 1 to 3 steps of the lists (bench2 only last, rule P-A), the cheapest first."""
    out = []
    for n in range(1, st.MAX_STEPS + 1):
        for steps in itertools.product(st.STEPS, repeat=n):
            if "bench2" in steps[:-1] or not st.goes_through_another_ring(steps):
                continue
            out.append(steps)
    return out


def rule_books(composer: st.Composer, steps: tuple[str, ...], rules: tuple[str, ...] = RULES) -> dict[str, np.ndarray]:
    """
    Per rule the books of the four quarters at once, [settings, 17, 4]: what composer.codebook gives for q1 .. q4 under
    the gap rule `letter` (tests check it), from one position of the input `any`.
    """
    wheel = composer.wheel
    pos = composer.position("any", steps)
    out = {}
    for rule in rules:
        if rule in st.FIXED_CUTS:
            book = composer.cut_book_at(pos, st.Program("any", steps, "item"), rule, "letter")
            book = book.reshape(len(wheel.settings), st.NP, st.QUARTERS, -1)[..., 0]
        else:
            book = st.finish(wheel, pos, rule).reshape(len(wheel.settings), st.NP, st.QUARTERS)
        alive = (book >= 0).sum(1) >= st.MIN_LETTERS
        out[rule] = np.where(alive[:, None, :], book, -1)
    return out


def write_list(rules: tuple[str, ...] = RULES) -> dict:
    """
    Every program of both kinds over every chain and quarter, the books of A and B different, each pair of books once:
    scripts/short_programs_w3cut.json (bases = input and steps; per family the indices of its bases).
    """
    wheel = st.Wheel(fixed_cuts=True)
    composer = st.Composer(wheel)
    bases: list[str] = []
    base_at: dict[str, int] = {}
    families = {family_key(kind, a, b): [] for kind in KINDS for a, b in pairs(kind, rules)}
    seen: set[tuple] = set()
    counts = {"no setting": 0, "same books": 0, "same pair": 0, "identity": 0}
    all_chains = chains()
    started = time.perf_counter()
    for k, steps in enumerate(all_chains):
        books = rule_books(composer, steps, rules)
        for q, inp in enumerate(QUARTER_INPUTS):
            prints, plain = {}, {}
            for rule in rules:
                book = books[rule][:, :, q : q + 1]
                if (book >= 0).any():
                    prints[rule] = st.fingerprint(np.ascontiguousarray(book))
                    plain[rule] = st.identity(wheel, book)
            for kind in KINDS:
                for a, b in pairs(kind, rules):
                    if a not in prints or b not in prints:
                        counts["no setting"] += 1
                        continue
                    if prints[a] == prints[b]:
                        counts["same books"] += 1
                        continue
                    if plain[a] and plain[b]:
                        counts["identity"] += 1
                        continue
                    key = (kind, prints[a], prints[b]) if kind == "first" else (kind, *sorted((prints[a], prints[b])))
                    if key in seen:
                        counts["same pair"] += 1
                        continue
                    seen.add(key)
                    base = "+".join((inp,) + steps)
                    if base not in base_at:
                        base_at[base] = len(bases)
                        bases.append(base)
                    families[family_key(kind, a, b)].append(base_at[base])
        if k % 500 == 0:
            print(f"# chains {k}/{len(all_chains)} {time.perf_counter() - started:.0f} s, bases {len(bases)}", file=sys.stderr, flush=True)
    return {
        "gap": "letter",
        "angle_rings": st.angle_rings.fingerprint(),
        "rules": list(rules),
        "counts": counts,
        "bases": bases,
        "families": families,
    }


def save_list(data: dict) -> Path:
    path = Path(__file__).resolve().parents[2] / LIST_FILE
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    return path


_BUNDLED: dict = {}


def bundled() -> dict:
    if "data" not in _BUNDLED:
        _BUNDLED["data"] = json.loads(job.bundle_file(LIST_FILE).read_text())
    return _BUNDLED["data"]


def family_programs(key: str, data: dict | None = None) -> list[StateCutProgram]:
    """The programs of a family (kind:A:B) as listed."""
    data = data or bundled()
    kind, a, b = key.split(":")
    out = []
    for index in data["families"][key]:
        inp, *steps = data["bases"][index].split("+")
        out.append(StateCutProgram(inp, tuple(steps), a, b, kind))
    return out


def has_sign(key: str) -> bool:
    return SIGN in key.split(":")[1:]


class StateCoverage:
    """
    Which words of a page the books of state cuts can write and with how few pieces, setting by setting, the phase
    respected inside a word: `first` the first piece by A and the rest by B; `turns` the pieces taking turns from either
    start (a bound: the reading carries the phase across words). Milliseconds for a family: the cascade's first stage.
    """

    def __init__(self, universe: rd.Universe, page: rd.Page) -> None:
        cover = rd.Coverage(universe, page)
        self.size = cover.size
        self.types = cover.types
        self.word_type = cover.word_type
        self.bounds = cover.bounds

    def fewest(self, has_a: np.ndarray, has_b: np.ndarray, kind: str) -> np.ndarray:
        """[rows, types]: the fewest pieces that write each type (INF where none does)."""
        rows = has_a.shape[0]
        out = np.full((rows, len(self.types)), INF, dtype=np.int32)
        for ty, (end, spans) in enumerate(self.types):
            if kind == "first":
                best = np.full((rows, end + 1), INF, dtype=np.int32)
                best[:, 0] = 0
                for x, y, piece in spans:
                    has = has_a[:, piece] if x == 0 else has_b[:, piece]
                    best[:, y] = np.minimum(best[:, y], np.where(has, best[:, x] + 1, INF))
                out[:, ty] = best[:, end]
                continue
            next_a = np.full((rows, end + 1), INF, dtype=np.int32)
            next_b = np.full((rows, end + 1), INF, dtype=np.int32)
            next_a[:, 0] = next_b[:, 0] = 0
            for x, y, piece in spans:
                next_b[:, y] = np.minimum(next_b[:, y], np.where(has_a[:, piece], next_a[:, x] + 1, INF))
                next_a[:, y] = np.minimum(next_a[:, y], np.where(has_b[:, piece], next_b[:, x] + 1, INF))
            out[:, ty] = np.minimum(next_a[:, end], next_b[:, end])
        return np.minimum(out, INF)

    def per_section(self, has_a: np.ndarray, has_b: np.ndarray, kind: str) -> tuple[np.ndarray, np.ndarray]:
        """[rows, sections]: words written and the pieces they take."""
        fewest = self.fewest(has_a, has_b, kind)[:, self.word_type]
        written = fewest < INF
        pieces = np.where(written, fewest, 0)
        spans = list(zip(self.bounds, self.bounds[1:]))
        return (
            np.stack([written[:, a:b].sum(1) for a, b in spans], axis=1),
            np.stack([pieces[:, a:b].sum(1) for a, b in spans], axis=1),
        )


def piece_sets(book: np.ndarray, size: int) -> tuple[np.ndarray, np.ndarray]:
    """has_a, has_b [distinct settings, size] of a book of a state, its settings that write anything, once per table."""
    live = np.flatnonzero((book >= 0).any((1, 2)))
    tables = np.unique(book[live][:, :, :2].reshape(len(live), -1), axis=0).reshape(-1, st.NP, 2)
    has = np.zeros((2, len(tables), size), dtype=bool)
    for slot in (0, 1):
        r, letter = np.nonzero(tables[:, :, slot] >= 0)
        has[slot, r, tables[r, letter, slot]] = True
    return has[0], has[1]


def score_of_screen(cover: StateCoverage, book: np.ndarray, kind: str) -> tuple[int, int]:
    """Per paragraph the setting that writes the most words with the fewest pieces; summed: (words, pieces)."""
    has_a, has_b = piece_sets(book, cover.size)
    if not len(has_a):
        return 0, 0
    words, pieces = cover.per_section(has_a, has_b, kind)
    words_total = pieces_total = 0
    for k in range(words.shape[1]):
        best = int(np.lexsort((pieces[:, k], -words[:, k]))[0])
        words_total += int(words[best, k])
        pieces_total += int(pieces[best, k])
    return words_total, pieces_total
