"""
The search of one program over the paragraph settings, under every period language, on a text and its null.

Two stages (README.md, "Hledání"): (1) every setting of the paragraph read back under the pooled model (the mean of
the 75 languages, blind to which); (2) the TOP best keys of the setting (beak [and D2], program 0's rotation) under
every start of the alphabet (the start only renames the letters, the pooled model hardly tells it), read under the
pooled model again, and the letters each reads scored under every language: the log-likelihood ratio of language L
against the pooled model (letters_ratio), the best over the candidates. The raw score of a reading is the best path
of VM2's decode (core.decode: the value at the last word of a section), every reading of a word in its lattice
(readings.py).

The measure (lift) is the text's ratio minus the null's under the same program, variant and language: the null is
the paragraph's atoms dealt among its words (paragraph.null_page), searched with the same code. Why not the best path
under each language (the first build, probe of 1 Nov): a path's maximum over the hidden letters of the slips and the
freedom of reading rewards a sharp model on any text (the folded Vietnamese won every null), and the null has more
slips than a text the program reads, so the true program's Latin came out below its null.

What is kept per program, page (text / null) and variant: the best pooled score and its setting, the candidates, per
language the best ratio and which candidate it was, the letters each candidate read; for `reset` also the
line-by-line pooled score (the beak per line, as on f66r: the sum over lines of the best over B of the line).
"""

from __future__ import annotations

import time
import functools
from dataclasses import dataclass

import numpy as np

import wheel_vm as vm
from vm2 import asm
from vm2 import core
from vm2 import views
from vm2 import legacy
from box.wheel import readback
from box.wheel import geometry_vm
from box.score import search_result
from bruteforcers.f58r_blind import space
from bruteforcers.f58r_blind import readings
from bruteforcers.f58r_blind import languages as langs
from box.report.legacy import Progress as SilentProgress

TOP = 2
PAGES = ("text", "null")


@dataclass
class Context:
    """What a job shares: the world of the reading back, the languages, the text and its null as pages."""

    world: readback.World
    languages: langs.Languages
    pages: dict[str, readback.Page]
    top: int = TOP
    limit: int = 0

    @functools.cached_property
    def pooled(self) -> tuple[np.ndarray, np.ndarray]:
        return self.languages.pooled()


class Reader:
    """
    The readers of one views key on both pages, built once and dropped when the key changes (one old Machine and its
    lattice shape per page; layer 1's world for program 0).
    """

    def __init__(self, ctx: Context) -> None:
        self.ctx = ctx
        self.key: tuple | None = None
        self.sides: dict[str, Side] = {}

    def side(self, program: space.Program, page: str) -> Side:
        if program.views_key != self.key:
            self.key = program.views_key
            self.sides = {}
        if page not in self.sides:
            self.sides[page] = Side.of(self.ctx, program, self.ctx.pages[page])
        return self.sides[page]


@dataclass
class Side:
    """One page under one views key: the old Machine (legacy families) or layer 1's world (program 0), the spans."""

    page: readback.Page
    machine: vm.Machine | None
    world: core.World | None
    spans: readings.Spans

    @classmethod
    def of(cls, ctx: Context, program: space.Program, page: readback.Page) -> Side:
        if program.family == "program0":
            world, spans = program0_world(ctx.world, page, program.views_key[1])
            return cls(page, None, world, spans)
        if program.family == "human":
            unit, piece, shape_name = program.views_key
            names = vm.human_views(piece, shape_name)
        else:
            unit = program.views_key[0]
            names = vm.wave1_views()
        machine = vm.Machine(ctx.world, page, ctx.world.real, unit, names)
        return cls(page, machine, None, readings.spans_of(machine))


@dataclass
class Bound:
    """One program (and variant) compiled on one side: the VM, how a setting becomes the holes and sections."""

    vm: core.Machine
    side: Side
    variant: str
    image: np.ndarray | None
    holes: list[str]
    shape: readings.Shape

    def text(self, program: space.Program, setting: int) -> core.Text:
        page = self.side.page
        n_lines = len(page.lines)
        line_of_word = np.repeat(np.arange(n_lines), [len(line) for line in page.lines])
        seg = np.zeros(page.size, dtype=bool)
        if self.variant == "reset":
            seg[page.line_start] = True
        seg[0] = True
        if program.family == "program0":
            origin, rotation = divmod(setting, space.P0_ROTATIONS[program0_target(program)])
            value = {
                "ORIGIN": origin,
                "V": program0_view(self.side.world, program),
                "SIDE": space.program0_axes()[program.index][4],
                "T": rotation,
            }
            holes = np.tile(np.array([value[h] for h in self.holes], dtype=np.int32), (n_lines, 1))
            return core.Text(line_of_word, seg, holes)
        origin, b, d2 = legacy_setting(program, setting)
        page_in = np.array([origin, d2, 0, 0], dtype=np.int32)
        if self.variant == "flow":
            search = np.array([b, 0, 0, 0], dtype=np.int32)
            holes = legacy.resolve_holes(self.image, self.holes, n_lines, page_in, None, search, per_line=False)
        else:
            search = np.tile(np.array([b, 0, 0, 0], dtype=np.int32), n_lines)
            holes = legacy.resolve_holes(self.image, self.holes, n_lines, page_in, None, search, per_line=True)
        return core.Text(line_of_word, seg, holes)


def legacy_setting(program: space.Program, setting: int) -> tuple[int, int, int]:
    """setting -> (ORIGIN, B, D2): ORIGIN slowest, D2 fastest (1|2|3|4 only)."""
    nd2 = program.settings // (space.NPLACE * space.NPOS)
    origin, rest = divmod(setting, space.NPOS * nd2)
    b, d2 = divmod(rest, nd2)
    return origin, b, d2


def describe_setting(program: space.Program, setting: int) -> str:
    if program.family == "program0":
        origin, rotation = divmod(setting, space.P0_ROTATIONS[program0_target(program)])
        return f"start {origin} rotation {rotation}"
    origin, b, d2 = legacy_setting(program, setting)
    return f"start {origin} beak {b}" + (f" D2 {d2}" if program.settings > space.NPLACE * space.NPOS else "")


def program_text(program: space.Program, variant: str = "reset") -> str:
    if program.family == "human":
        text = vm.human_program(space.human_axes(program))
    elif program.family == "wave1":
        text = space.wave1_text(program.index)
    else:
        raise ValueError("program 0 is built on its world (program0_text)")
    return space.flow_text(text) if variant == "flow" else text


def variants(program: space.Program) -> tuple[str, ...]:
    return ("reset", "flow") if program.moves else ("reset",)


def bind(program: space.Program, side: Side, variant: str) -> Bound:
    if program.family == "program0":
        text = space.program0_text(program.index, len(side.world.names))
        compiled = asm.compile_program(asm.parse(text))
        return Bound(
            core.Machine(compiled, side.world),
            side,
            variant,
            None,
            list(compiled.holes),
            readings.plain_shape(side.spans),
        )
    run = legacy.Run(side.machine, program_text(program, variant))
    shape = readings.shape(side.spans, side.machine, run.image)
    return Bound(run.vm, side, variant, run.image, list(run.compiled.holes), shape)


def score(bound: Bound, program: space.Program, setting: int, lattice: core.Lattice) -> tuple[float, np.ndarray]:
    """The paragraph's raw score of one setting and, for `reset`, the score of every line (its section)."""
    got = core.decode(bound.vm, lattice, bound.text(program, setting))
    page = bound.side.page
    ends = np.array([*page.line_start[1:], page.size]) - 1
    if bound.variant == "reset":
        lines = got.top[ends]
        return float(lines.sum()), lines
    return float(got.top[-1]), np.zeros(0)


def search_program(ctx: Context, reader: Reader, program: space.Program, progress=None) -> dict:
    """Both stages on both pages: the record of one program (module docstring)."""
    started = time.time()
    out = {"program": program.name, "label": program.label, "cost": program.cost, "variants": {}}
    for variant in variants(program):
        entry = {}
        for page in PAGES:
            side = reader.side(program, page)
            bound = bind(program, side, variant)
            entry[page] = search_side(ctx, bound, program)
            if progress is not None:
                progress()
        out["variants"][variant] = entry
    out["seconds"] = round(time.time() - started, 1)
    return out


def search_side(ctx: Context, bound: Bound, program: space.Program) -> dict:
    """
    Stage 1: every setting under the pooled model. Stage 2: the KEYS best keys (beak [and D2], or program 0's
    rotation; the setting without its start) under all 17 starts, read under the pooled model; the letters each
    reads (the words it explains, a slip breaks the chain) scored under every language: per language the best
    log-likelihood ratio against the pooled model over the candidates (bits) and which candidate it was.
    """
    uni, bi = ctx.pooled
    pooled = bound.shape.under(uni, bi)
    n = min(program.settings, ctx.limit) if ctx.limit else program.settings
    para = np.zeros(n)
    lines = None
    for s in range(n):
        para[s], per_line = score(bound, program, s, pooled)
        if bound.variant == "reset":
            if lines is None:
                lines = np.zeros((n, len(per_line)))
            lines[s] = per_line
    candidates = starts_of(para, program, ctx.top)
    llr = np.zeros((len(candidates), len(ctx.languages.names)))
    explained = []
    for j, s in enumerate(candidates):
        got = core.decode(bound.vm, pooled, bound.text(program, s))
        llr[j], count = letters_ratio(got.letters, ctx)
        explained.append(count)
    arg = llr.argmax(0)
    best = int(np.argmax(para))
    out = {
        "pooled": round(float(para[best]), 3),
        "setting": best,
        "top": candidates,
        "lang": [round(float(x), 3) for x in llr.max(0)],
        "arg": [int(x) for x in arg],
        "letters": explained,
    }
    if lines is not None:
        whole = n == program.settings
        value = line_variant(program, lines) if whole else lines.sum(1).max()
        out["line_pooled"] = round(float(value), 3)
    return out


def starts_of(para: np.ndarray, program: space.Program, keys: int) -> list[int]:
    """The `keys` best keys (best over the starts, distinct scores) under every start: the candidates of stage 2."""
    per = program.settings // space.NPLACE
    if len(para) < program.settings:
        return distinct_top(para, keys)
    by_key = para.reshape(space.NPLACE, per).max(0)
    return [origin * per + key for key in distinct_top(by_key, keys) for origin in range(space.NPLACE)]


def letters_ratio(letters: list, ctx: Context) -> tuple[np.ndarray, int]:
    """
    log2 P_L(letters) / P_pooled(letters) for every language L over the explained words' letters in order (a slip
    or a section start begins a new chain with the unigram), and how many letters.
    """
    uni, bi = ctx.pooled
    first = np.zeros(space.NPLACE)
    pairs = np.zeros((space.NPLACE, space.NPLACE))
    previous = None
    for word in letters:
        if word is None:
            previous = None
            continue
        for x in word:
            if previous is None:
                first[x] += 1
            else:
                pairs[previous, x] += 1
            previous = x
    L = ctx.languages
    value = (L.log_unigram - uni) @ first + ((L.log_bigram - bi) * pairs).sum((1, 2))
    return value, int(first.sum() + pairs.sum())


def gain(entry: dict) -> float:
    """A variant's raw gain under the pooled model: the text's best minus the null's (bits; mostly the pieces' fit)."""
    return entry["text"]["pooled"] - entry["null"]["pooled"]


def lift(entry: dict) -> np.ndarray:
    """
    The language's gain over the null: the best log-likelihood ratio of language L against the pooled model on the
    letters read from the text, minus the same on the null (bits). The fit of the units to the wheel's pieces is not
    in it; letters that are no language give about 0 under every model, the sharpest one included (a ratio of a
    fixed string, not a best path under L, which a sharp model wins on any text through the slips' free letters).
    """
    return np.array(entry["text"]["lang"]) - np.array(entry["null"]["lang"])


def distinct_top(values: np.ndarray, top: int) -> list[int]:
    """The `top` best settings with different scores (settings that read alike, a beak the program never reads, once)."""
    out, seen = [], set()
    for s in np.argsort(-values, kind="stable").tolist():
        if values[s] not in seen:
            seen.add(values[s])
            out.append(int(s))
            if len(out) == top:
                break
    return out


def line_variant(program: space.Program, lines: np.ndarray) -> float:
    """The beak per line (B searched for every line on its own) under the best start (and D2): legacy families only."""
    if program.family == "program0":
        return float(lines.sum(1).max())
    nd2 = program.settings // (space.NPLACE * space.NPOS)
    shaped = lines.reshape(space.NPLACE, space.NPOS, nd2, -1)
    return float(shaped.max(1).sum(-1).max())


def program0_target(program: space.Program) -> tuple[str, int]:
    layout, ring = space.program0_axes()[program.index][:2]
    return layout, ring


def program0_view(world: core.World, program: space.Program) -> int:
    _, ring, piece, run, _, _ = space.program0_axes()[program.index]
    return world.names.index(f"r{ring}.{piece}{run}")


@functools.cache
def layer1_tables(layout: str) -> geometry_vm.Tables:
    return geometry_vm.build_tables(layout)


def program0_world(world: readback.World, page: readback.Page, layout: str) -> tuple[core.World, readings.Spans]:
    """
    Layer 1's world for program 0 with its pieces in the units of the text: every piece's wheel signs read through
    the canon (box.sources.CANON.units: `sh` a bench, `ch` = `e e`), a cell's column = its piece's readings.
    """
    base, _ = views.geometry_world(layer1_tables(layout))
    reader = readback.Reader(world, search_result.TOL, SilentProgress(None, 0))
    return readings.layer1_world(base, page, world, reader)
