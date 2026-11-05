"""
The rules of the wheel's state (wheel_rules.py) measured by the flat reading of VM2: does a rule let a short program read
more of a page than the same program with a turn fixed per paragraph, more than it does on the page's words shuffled?

Question  For a short program and a rule (wheel_rules.Rules), the gain = the flat value (bits, reading.FlatModel: every
          letter -log2 17, a slipped word SLIP_COST) of the best reading under the rule's best parameters, less the
          value of the same program with every rule off. Parameters searched (`search`): turn = every clock x step
          (exhaustive); q = every prefix, the aim under qokar against the prefix alone; col:aim = no parameter (f66r).
          Tables by wheel_rules.search_table (iterated local search, --evals tables at most): ops = the
          operation of each numbered sign (6^5); key:<kind> = the autokey's moves (quarter turns 0, 17, 34, 51;
          start all 0 = the rule off); col:step = a step per sign the column holds (68 each, start all 0).
Null      the same search, same budget, same code, over: `atoms` the page's units dealt among its words
          (reading.dealt_words, per paragraph; a search that finds a gain in noise finds it there too), and `words` the
          whole words shuffled inside their paragraph (every word as writable as before, the chain of the state across
          words broken: the null of a rule that carries a state; added after the first look at the manuscript, where
          `atoms` alone left words less writable and so less to gain). Column rules also over the column dealt among
          the lines (f66r_column's null).
Control   (registered before any measurement) plants written by the SAME VM2 program in mode `write` (core.forward), in
          the manuscript's shape (f58r; f66r for the column), Latin held out (plant.latin_letters), scribe's slips
          ERRORS and foreign units FOREIGN (box.control.plant.scribe): a plant with the rule (drawn parameters), the
          same plant's units dealt (`atoms`), its words shuffled (`words`), a plant written with every rule off. The
          rule's plant must gain more than all three by MARGIN.
Merges    nothing beyond the short programs' reading (vm2.lattices.chains_of: sh and ch signs of the wheel, a bench
          gallows in its readings); under a q rule the word's q prefix is cut off before the reading (that is the rule).
Text      his reading where there is one (box.sources, f58r and f66r), unsure "defined".

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/wheel_rules_probe.py control --kinds turn,q --evals 200
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/wheel_rules_probe.py page --programs q1+below+bench2+item --kinds turn,q,ops
"""

from __future__ import annotations

import json
import time
import random
import argparse
from pathlib import Path

import numpy as np

from box import report
from box import control
from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import f66r_column as fc

KINDS = ("turn", "q", "ops", "key:letter", "key:piece", "key:disc4", "col:aim", "col:step")
QUARTER_MOVES = (0, 17, 34, 51)
ERRORS = 0.04
FOREIGN = 0.0
SEED = 4114
PLANT_PROGRAM = "q1+below+bench2+item"
DRAW_TRIES = 60
LOST_MAX = 0.3
MARGIN = 50.0
PREDICTION = """\
Plants written with a rule: the rule's search gains hundreds of bits over the rule off (the turn fixed per paragraph
  reads 40 to 80 % of the words of such a plant, the rule 100 % before slips); the search on the same plant's words
  dealt and on a plant written without the rule gains far less (a few dozen bits at most: freedom fitting noise).
  Autokey: the moves found need not equal the drawn ones (keys a page never meets are free; some moves are twins), but
  their value must reach the drawn table's within a few percent. A plant passes when its gain exceeds both the dealt
  plant's and the plant without the rule's by more than MARGIN = 50 bits.
Manuscript (f58r, f66r for the column): no rule above its null expected; programs of up to two steps hardly read f58r
  (wave 1, I268), so a rule cannot add much to readings that are mostly slips; anything above the null is a candidate,
  not a result."""
RULE = control.Rule(
    holds="margin > 50",
    checks=(),
    power=None,
    show=("gain", "null_gain", "negative_gain", "words_on", "words_off"),
    prediction=PREDICTION,
)


def program_of(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


class World:
    """The wheel, its pieces and the composer, built once per process."""

    def __init__(self) -> None:
        self.wheel = st.Wheel()
        self.composer = st.Composer(self.wheel)
        self.universe = rd.Universe.of(self.wheel)

    def bound(self, name: str) -> wr.Bound:
        return wr.bind(self.composer, self.universe, program_of(name))


def page_of(page: str) -> tuple[list, list, list[int] | None]:
    """Sections (paragraphs), lines and, for f66r, the column code of every line."""
    sections = rd.manuscript_sections(page)
    lines = rd.manuscript_lines(page)
    columns = [wr.column_code(line.sign, line.place) for line in fc.lines()] if page == fc.PAGE else None
    return sections, lines, columns


def search(
    world: World,
    sections: list,
    lines: list,
    columns: list[int] | None,
    bound: wr.Bound,
    kind: str,
    evals: int,
    rng: random.Random,
) -> dict:
    """The kind's best parameters (module) and the gain over its baseline on these words."""
    if kind == "q":
        best = None
        for prefix in wr.Q_PREFIXES:
            ctx = wr.Context.of(world.universe, sections, lines, columns, prefix)
            base = wr.value(ctx, bound, wr.Rules(q_prefix=prefix))
            got = wr.value(ctx, bound, wr.Rules(q_prefix=prefix, q_aim=True))
            row = {"rules": wr.Rules(q_prefix=prefix, q_aim=True).name, "value": got, "base": base, "evals": 2}
            if best is None or got - base > best["value"] - best["base"]:
                best = row
        return best | {"gain": best["value"] - best["base"]}
    ctx = wr.Context.of(world.universe, sections, lines, columns)
    base = wr.value(ctx, bound, wr.Rules())
    if kind == "turn":
        trials = [wr.Rules(turn=clock, turn_step=step) for clock in wr.TURNS for step in range(1, wr.FAMILY)]
        scored = [(wr.value(ctx, bound, r), r) for r in trials]
        got, rules = max(scored, key=lambda x: x[0])
        return {"rules": rules.name, "value": got, "base": base, "gain": got - base, "evals": len(scored)}
    if kind == "col:aim":
        got = wr.value(ctx, bound, wr.Rules(column="aim"))
        return {"rules": "col:aim", "value": got, "base": base, "gain": got - base, "evals": 1}
    entries = None
    if kind == "ops":
        make = lambda table: wr.Rules(sign_ops=table) if any(table) else wr.Rules()
        size, values = len(wr.numbered_texts()), len(wr.OPS)
    elif kind == "col:step":
        make = lambda table: wr.Rules(column="step", column_steps=table)
        size, values = wr.QUARTER, wr.FAMILY
        place, _ = wr.column_tables()
        entries = tuple(sorted({place[c] for c in columns if c not in (0, wr.NO_SIGN)}))
    elif kind.startswith("key:"):
        key = kind.split(":")[1]
        size, values = len(bound.key_names(key)), len(QUARTER_MOVES)
        make = lambda table: (
            wr.Rules(autokey=key, moves=tuple(QUARTER_MOVES[x] for x in table)) if any(table) else wr.Rules()
        )
    else:
        raise ValueError(f"kind is one of {KINDS}, not {kind!r}")
    cache: dict = {}

    def score(table: tuple[int, ...]) -> float:
        if table not in cache:
            cache[table] = wr.value(ctx, bound, make(table))
        return cache[table]

    table, got, sweeps = wr.search_table(score, (0,) * size, values, evals, rng, entries)
    return {"rules": make(table).name, "value": got, "base": base, "gain": got - base, "evals": len(cache), "sweeps": sweeps}


def words_read(world: World, sections, lines, columns, bound: wr.Bound, rules: wr.Rules) -> float:
    ctx = wr.Context.of(world.universe, sections, lines, columns, rules.q_prefix)
    return wr.read(ctx, bound, rules).words_read


def dealt(sections: list, rng: random.Random) -> list:
    return [rd.dealt_words(section, rng) for section in sections]


def shuffled(sections: list, rng: random.Random) -> list:
    """The null `words`: whole words shuffled inside their paragraph (writable as before, the chain of state broken)."""
    out = []
    for section in sections:
        words = list(section)
        rng.shuffle(words)
        out.append(words)
    return out


def true_rules(kind: str, bound: wr.Bound, rng: random.Random) -> wr.Rules:
    """A plant's rule: drawn parameters of the kind (module)."""
    if kind == "turn":
        return wr.Rules(turn=rng.choice(wr.TURNS), turn_step=rng.choice((17, 34, 51)))
    if kind == "q":
        return wr.Rules(q_prefix=rng.choice(wr.Q_PREFIXES), q_aim=True)
    if kind == "ops":
        return wr.Rules(sign_ops=tuple(rng.randrange(1, len(wr.OPS)) for _ in wr.numbered_texts()))
    if kind == "col:aim":
        return wr.Rules(column="aim")
    if kind == "col:step":
        return wr.Rules(column="step", column_steps=tuple(rng.randrange(wr.FAMILY) for _ in range(wr.QUARTER)))
    key = kind.split(":")[1]
    return wr.Rules(autokey=key, moves=tuple(rng.choice(QUARTER_MOVES) for _ in bound.key_names(key)))


def plant(world: World, kind: str, bound: wr.Bound, family: int, seed: int, rules_on: bool) -> tuple[list, list, list | None, wr.Rules, dict]:
    """A plant in the shape of the kind's page written under the drawn rule (rules_on) or every rule off."""
    page = fc.PAGE if kind.startswith("col:") else rd.PAGE
    sections, lines, columns = page_of(page)
    rng = random.Random(seed)
    perm = np.random.default_rng(seed).permutation(pl.ALPHABET)
    plain = [int(perm[x]) for x in pl.latin_letters(pl.PAGE_LETTERS * 3)]
    alive = np.flatnonzero(bound.alive(family))
    units = pl.UnitsOfPage.of(sections)
    for _ in range(DRAW_TRIES):
        rules = true_rules(kind, bound, rng) if rules_on else wr.Rules()
        prefix = rules.q_prefix if rules_on else ("qok" if kind == "q" else None)
        _, _, cut = wr.strip_q(sections, prefix)
        shape = [[max(1, len(w[0]) - len(c)) for w, c in zip(s, cs)] for s, cs in zip(sections, cut)]
        starts = [int(rng.choice(alive)) for _ in sections]
        try:
            made = wr.write(
                world.universe, bound, family, rules, shape, lines, plain, starts, rng, columns, cut, ERRORS, FOREIGN, units
            )
        except wr.DeadTurn:
            continue
        lost = made.left_out / max(1, made.left_out + made.written)
        if lost <= LOST_MAX:
            return made.sections, lines, columns, rules, {"lost": round(lost, 3), "letters": made.written}
    raise ValueError(f"no plant of {kind} under {bound.program} family {family} in {DRAW_TRIES} draws")


def control_case(world: World, kind: str, seed: int, evals: int, family: int) -> dict:
    bound = world.bound(PLANT_PROGRAM)
    rng = random.Random(seed)
    sections, lines, columns, rules, info = plant(world, kind, bound, family, seed, True)
    on = search(world, sections, lines, columns, bound, kind, evals, rng)
    true_value = None
    if kind != "q":
        ctx = wr.Context.of(world.universe, sections, lines, columns)
        true_value = wr.value(ctx, bound, rules)
    atoms = search(world, dealt(sections, rng), lines, columns, bound, kind, evals, rng)
    words = search(world, shuffled(sections, rng), lines, columns, bound, kind, evals, rng)
    neg_sections, *_ = plant(world, kind, bound, family, seed + 1000, False)
    negative = search(world, neg_sections, lines, columns, bound, kind, evals, rng)
    row = {
        "kind": kind,
        "seed": seed,
        "program": PLANT_PROGRAM,
        "family": family,
        "true": rules.name,
        **info,
        "found": on["rules"],
        "gain": round(on["gain"], 1),
        "true_gain": None if true_value is None else round(true_value - on["base"], 1),
        "null_gain": round(atoms["gain"], 1),
        "words_null_gain": round(words["gain"], 1),
        "negative_gain": round(negative["gain"], 1),
        "words_off": round(words_read(world, sections, lines, columns, bound, wr.Rules()), 3),
        "words_on": round(words_read(world, sections, lines, columns, bound, wr.rules_named(on["rules"])), 3),
        "evals": on["evals"],
        "sweeps": on.get("sweeps"),
    }
    row["passed"] = bool(row["gain"] > max(row["null_gain"], row["words_null_gain"], row["negative_gain"]) + MARGIN)
    return row



def page_case(world: World, page: str, program: str, kind: str, evals: int, seed: int, nulls: int) -> dict:
    sections, lines, columns = page_of(page)
    bound = world.bound(program)
    rng = random.Random(seed)
    real = search(world, sections, lines, columns, bound, kind, evals, rng)
    null = [search(world, dealt(sections, rng), lines, columns, bound, kind, evals, rng)["gain"] for _ in range(nulls)]
    words_null = [search(world, shuffled(sections, rng), lines, columns, bound, kind, evals, rng)["gain"] for _ in range(nulls)]
    column_null = []
    if kind.startswith("col:") and columns is not None:
        for _ in range(nulls):
            dealt_columns = list(columns)
            rng.shuffle(dealt_columns)
            column_null.append(search(world, sections, lines, dealt_columns, bound, kind, evals, rng)["gain"])
    rules = wr.rules_named(real["rules"])
    return {
        "page": page,
        "program": program,
        "kind": kind,
        "found": real["rules"],
        "gain": round(real["gain"], 1),
        "null_gain": [round(x, 1) for x in null],
        "words_null_gain": [round(x, 1) for x in words_null],
        "column_null_gain": [round(x, 1) for x in column_null],
        "words_off": round(words_read(world, sections, lines, columns, bound, wr.Rules()), 3),
        "words_on": round(words_read(world, sections, lines, columns, bound, rules), 3),
        "evals": real["evals"],
        "seed": seed,
    }


def main() -> None:
    args = parse_args()
    world = World()
    kinds = args.kinds.split(",")
    for kind in kinds:
        if kind not in KINDS:
            raise SystemExit(f"kind is one of {KINDS}, not {kind!r}")
    box = control.Control("wheel_rules", RULE, search, seed=SEED, script=__file__)
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    out = open(args.results, "a") if args.results else None
    if args.mode == "control":
        cases = [(k, s) for k in kinds for s in range(1, args.seeds + 1)]
        progress = report.Progress(report.job_name(), total=len(cases), part="control", unit="plants")
        for kind, seed in cases:
            started = time.time()
            row = control_case(world, kind, SEED + seed, args.evals, args.family)
            row["seconds"] = round(time.time() - started, 1)
            emit(row, out)
            progress.advance(1, what=kind)
        progress.finish()
        return
    cases = [(p, k) for p in args.programs.split(",") for k in kinds]
    progress = report.Progress(report.job_name(), total=len(cases), part="page", unit="searches")
    for program, kind in cases:
        page = fc.PAGE if kind.startswith("col:") else args.page
        started = time.time()
        row = page_case(world, page, program, kind, args.evals, args.seed, args.nulls)
        row["seconds"] = round(time.time() - started, 1)
        emit(row, out)
        progress.advance(1, what=f"{program} {kind}")
    progress.finish()


def emit(row: dict, out) -> None:
    print(json.dumps(row, ensure_ascii=False), flush=True)
    if out is not None:
        out.write(json.dumps(row, ensure_ascii=False) + "\n")
        out.flush()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("mode", choices=("control", "page"))
    p.add_argument("--kinds", default=",".join(KINDS))
    p.add_argument("--evals", type=int, default=300, help="tables evaluated per search (turn: all 134)")
    p.add_argument("--seeds", type=int, default=2, help="control: plants per kind")
    p.add_argument("--family", type=int, default=1, help="control: the family the plant is written in")
    p.add_argument("--programs", default=PLANT_PROGRAM)
    p.add_argument("--page", default=rd.PAGE)
    p.add_argument("--nulls", type=int, default=2, help="page: dealt texts searched as the null")
    p.add_argument("--seed", type=int, default=SEED, help="page: the seed of the search and of the deals")
    p.add_argument("--results", default="", help="also one JSON line per case into this file")
    return p.parse_args()


if __name__ == "__main__":
    main()
