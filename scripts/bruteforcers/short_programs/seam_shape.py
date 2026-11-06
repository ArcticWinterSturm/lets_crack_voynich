"""
The shape of the seam fitted on the wheel (item 9 of the wheel thread's plan, brief 6 Nov 2026). Item 7 (I288): a step
driven by what was just written makes a seam of the book's strength, not its shape. RemoteFox 20 Oct: the seam table
is the wheel's table of transitions a program with a state has to repeat, "úkol je napasovat ji na kolo"; 5 Nov: "VM by
měla být genetický hodnotič". The step is a table (wheel_rules aim `table`): the unit a piece ends on -> the place of
the row (0..67) the beak is aimed at next, or KEEP (the turn stays); a gene per unit any piece ends on, the a family's
a, i, n and ch, sh, q, 171' alike (the wheel agent, 6 Nov).

bound     Can a step of any kind meet the hard conditions in the short programs of item 7 at all?
  Loss    per book (item 7's 19 221 distinct books) the least share of Latin letters any step and any key loses:
          a letter the program cannot write at the turn is lost, so over any walk of turns the loss is at least
          min over turns T of the mass of the 17 - n(T) rarest Latin classes, n(T) the letters T writes (a bound for
          every rule and every key at once). Beside it the book's coverage ceiling of item 7 (any turn for every piece).
  Table   for the best books by coverage the coverage of f58r under the step table found by search_table with the
          coverage itself as the fitness (an upper bound of what a fitted table could keep).
fit       The search for the table: wheel_rules.search_table over the entries of the units the program's pieces end
          on (values 0..67 and KEEP, from all KEEP = the program without a step), EVALS trial tables.
  Fitness no language, no key: PLANTS plants of f58r's shape written by the VM under the table (wheel_rules.write,
          core.forward; Latin in 17 classes, per plant a key, a plain slice and paragraph starts drawn from a fixed
          seed, the same draws for every table; 4 % slips; no filler; written paragraph by paragraph); their seam
          table (seam_autokey: neighbouring words inside a line, both longer than a glyph, the wheel's units with a run
          of the a family as one) against the target's: the Pearson correlation of log2 lift over the target's cells
          counted MIN_CELL times, weighted by the target's count, the plant's lift (count + 1) / (expected + 1). Hard
          conditions first, a table failing one scoring below every table that passes: coverage of the page's words
          (seam_autokey.PageWords under the table, family free per paragraph) >= --cover-min, the plants' letters lost
          <= --lost-max.
  Target  `book`: the seam of hands 1 to 3 (I145's population, his reading where there is one).
  Null    the same search with the same budget against the target's words dealt inside each line: its best fitness
          is the bar.
control   A table drawn (the control's seed) over the program's entries writes a target of TARGET_PLANTS plants and a
          page of f58r's shape (the stand-in for the manuscript in the coverage); the search from all KEEP must reach
          the true table's fitness (or a twin's: another table with the same fitness) and stand above the bar of the
          same search against the target dealt inside lines. Prediction (written before the run): the search finds a
          table with the true's fitness within 0.05, most entries the true's where a unit ends many words; the dealt
          target's best stays at least 0.3 below.

Merges    nothing beyond the wheel's units and the a family's run in the seam (as seam_autokey, I145).
Text      his reading where there is one (box.sources), f58r; the book hands 1 to 3; reading as the code before T139.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/seam_shape.py bound
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/seam_shape.py control --program q4+opposite+find4+thread1+sign
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/seam_shape.py fit --program q4+opposite+find4+thread1+sign
"""

from __future__ import annotations

import json
import random
import argparse
import functools
import collections
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box import report
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import seam_autokey as sa

PAGE = "f58r"
ITEM7_ROWS = (
    "results/2026-11-06_seam_autokey/coverage_part0.jsonl",
    "results/2026-11-06_seam_autokey/coverage_part1.jsonl",
)
LATIN_SAMPLE = 60000
BOUND_SHOWN = 8
BOUND_TABLES = 6
COVER_MIN = 0.90
LOST_MAX = 0.2
PLANTS = 6
TARGET_PLANTS = 60
PLANT_LETTERS = 2600
ERRORS = 0.04
FIT_SEED = 9100
TARGET_SEED = 9300
PAGE_SEED = 9500
TRUE_SEED = 9700
DEAL_SEED = 9900
EVALS = 1500
MIN_CELL = 5
PSEUDO = 1.0
FAILED = -10.0


def main() -> None:
    args = parse_args()
    wheel = st.Wheel(fixed_cuts=True)
    composer = st.Composer(wheel)
    universe = rd.Universe.of(wheel)
    page = sa.PageWords.of(universe, PAGE)
    if args.command == "bound":
        bound_report(composer, universe, page, args.tables, args.evals)
        return
    program = program_of(args.program)
    bound = wr.bind(composer, universe, program, sa.GAP)
    family = args.family if args.family is not None else best_family(bound)
    plain = [int(x) for x in pl.latin_letters(PLANT_LETTERS * (TARGET_PLANTS + PLANTS + 2))]
    conditions = Conditions(args.cover_min, args.lost_max)
    if args.command == "control":
        control(universe, bound, family, page, plain, conditions, args.evals, args.seed)
    elif args.command == "fit":
        fit_book(universe, bound, family, page, plain, conditions, args.evals)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    sub = p.add_subparsers(dest="command", required=True)
    bnd = sub.add_parser("bound")
    bnd.add_argument(
        "--tables",
        type=int,
        default=BOUND_TABLES,
        help="books searched for the coverage under a table",
    )
    bnd.add_argument("--evals", type=int, default=EVALS)
    for name in ("control", "fit"):
        q = sub.add_parser(name)
        q.add_argument("--program", required=True)
        q.add_argument(
            "--family",
            type=int,
            default=None,
            help="the plants' family (default the one writing most)",
        )
        q.add_argument("--evals", type=int, default=EVALS)
        q.add_argument(
            "--cover-min",
            type=float,
            default=COVER_MIN,
            help="0 switches the condition off",
        )
        q.add_argument(
            "--lost-max",
            type=float,
            default=LOST_MAX,
            help="1 switches the condition off",
        )
        q.add_argument("--seed", type=int, default=TRUE_SEED, help="the control's true table")
    return p.parse_args()


def program_of(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def best_family(bound: wr.Bound) -> int:
    """The family whose turns write the most letters (summed over the 68 turns)."""
    return max(wr.FAMILIES, key=lambda f: int((bound.books[f] >= 0).any(2).sum()))


def bound_report(
    composer: st.Composer,
    universe: rd.Universe,
    page: sa.PageWords,
    tables: int,
    evals: int,
) -> None:
    """Command bound (module)."""
    freq = np.bincount([int(x) for x in pl.latin_letters(LATIN_SAMPLE)], minlength=pl.ALPHABET) / LATIN_SAMPLE
    rarest = np.concatenate([[0.0], np.cumsum(np.sort(freq))])
    print(
        json.dumps({"latin_classes": np.round(np.sort(freq)[::-1], 3).tolist()}),
        flush=True,
    )
    rows = item7_books()
    progress = report.Progress(report.job_name(), total=len(rows) + tables, unit="book")
    books = []
    for row in rows:
        progress.advance(1, row["program"])
        bound = wr.bind(composer, universe, program_of(row["program"]), sa.GAP)
        most = max(int((bound.books[f] >= 0).any(2).sum(1).max()) for f in wr.FAMILIES)
        ceiling = min(row["scores"][p]["ceiling"] for p in ("f58r", "f66r"))
        bare = max(row["scores"][p]["bare"] for p in ("f58r",))
        books.append(
            {
                "program": row["program"],
                "loss_bound": float(rarest[pl.ALPHABET - most]),
                "most": most,
                "ceiling": ceiling,
                "bare_f58r": bare,
            }
        )
    for cover in (0.81, 0.85, COVER_MIN, 0.95):
        mine = [b for b in books if b["ceiling"] >= cover]
        print(
            json.dumps(
                {
                    "ceiling_at_least": cover,
                    "books": len(mine),
                    "loss_bound_min": round(min((b["loss_bound"] for b in mine), default=1.0), 3),
                    "loss_bound_ok": sum(b["loss_bound"] <= LOST_MAX for b in mine),
                }
            ),
            flush=True,
        )
    low = [b for b in books if b["loss_bound"] <= LOST_MAX]
    print(
        json.dumps(
            {
                "loss_bound_ok_books": len(low),
                "their_best_ceiling": max((b["ceiling"] for b in low), default=None),
            }
        )
    )
    for b in sorted(books, key=lambda b: (-b["ceiling"], b["loss_bound"]))[:BOUND_SHOWN]:
        print("  " + json.dumps(b | {"loss_bound": round(b["loss_bound"], 3)}), flush=True)
    best = sorted((b for b in books if b["ceiling"] >= COVER_MIN), key=lambda b: -b["bare_f58r"])[:tables]
    for b in best:
        progress.advance(1, b["program"])
        bound = wr.bind(composer, universe, program_of(b["program"]), sa.GAP)
        entries = table_entries(universe, bound)
        books_ = [bound.books]
        score = functools.partial(coverage_of, universe, page, books_)
        table, value, ascents = wr.search_table(
            score, keep_table(universe), wr.KEEP + 1, evals, random.Random(1), entries
        )
        print(
            json.dumps(
                {
                    "program": b["program"],
                    "bare": round(coverage_of(universe, page, books_, keep_table(universe)), 3),
                    "table": round(value, 3),
                    "ceiling": b["ceiling"],
                    "ascents": ascents,
                    "entries": named(universe, table, entries),
                }
            ),
            flush=True,
        )
    progress.finish()


def item7_books() -> list[dict]:
    """Item 7's rows, one per distinct book."""
    rows: dict[str, dict] = {}
    for path in ITEM7_ROWS:
        with open(path) as rows_file:
            for line in rows_file:
                row = json.loads(line)
                rows.setdefault(row["mark"], row)
    return list(rows.values())


def table_entries(universe: rd.Universe, bound: wr.Bound) -> tuple[int, ...]:
    """The table's entries the program can reach: the units its pieces end on."""
    keys = wr.table_keys(tuple(universe.pieces))
    used = {universe.pieces[x][-1] for b in bound.books for x in np.unique(b).tolist() if x >= 0}
    return tuple(k for k, key in enumerate(keys) if key in used)


def keep_table(universe: rd.Universe) -> tuple[int, ...]:
    return (wr.KEEP,) * len(wr.table_keys(tuple(universe.pieces)))


def named(universe: rd.Universe, table: tuple[int, ...], entries: tuple[int, ...]) -> dict[str, int]:
    keys = wr.table_keys(tuple(universe.pieces))
    return {keys[e]: table[e] for e in entries}


def coverage_of(
    universe: rd.Universe,
    page: sa.PageWords,
    books: list[list[np.ndarray]],
    table: tuple[int, ...],
) -> float:
    """The share of the page's words the program writes under the table, family free per paragraph."""
    return float(page.coverage(universe, books, (wr.AIM_TABLE,), table=table)[wr.AIM_TABLE][0])


@dataclass(frozen=True)
class Conditions:
    cover_min: float
    lost_max: float


@dataclass
class Draw:
    """A plant's fixed draws: its plain letters under its key, its paragraph starts, its seed."""

    letters: list[int]
    starts: list[int]
    seed: int


@dataclass
class Plants:
    """Plants of a page's shape written by the VM under a table, the draws fixed (common to every table)."""

    universe: rd.Universe
    bound: wr.Bound
    family: int
    page: sa.PageWords
    draws: list[Draw]
    shape: list[list[int]] = field(init=False)
    units: pl.UnitsOfPage = field(init=False)

    def __post_init__(self) -> None:
        self.shape = [[max(1, len(w[0])) for w in s] for s in self.page.sections]
        self.units = pl.UnitsOfPage.of(self.page.sections)

    @classmethod
    def drawn(
        cls,
        universe,
        bound,
        family,
        page,
        plain: list[int],
        count: int,
        seed: int,
        at: int,
    ) -> Plants:
        """count draws: plain slices from `at` (PLANT_LETTERS each), a key and starts per draw from `seed`."""
        rng = random.Random(seed)
        alive = np.flatnonzero(bound.alive(family))
        draws = []
        for k in range(count):
            perm = np.random.default_rng(rng.randrange(1 << 30)).permutation(pl.ALPHABET)
            chunk = plain[(at + k) * PLANT_LETTERS : (at + k + 1) * PLANT_LETTERS]
            starts = [int(rng.choice(alive)) for _ in page.sections]
            draws.append(Draw([int(perm[x]) for x in chunk], starts, rng.randrange(1 << 30)))
        return cls(universe, bound, family, page, draws)

    def write(self, table: tuple[int, ...]) -> tuple[list[list[tuple[str, ...]]], float, list[list | None]]:
        """
        The plants' lines as words of seam units, the share of letters lost, per plant its sections (None where a
        paragraph took no letter: every letter it would take counts as lost, its lines are left out).
        """
        rules = wr.Rules(aim=wr.AIM_TABLE, aim_table=table)
        lines: list = []
        lost = written = 0
        plants = []
        for draw in self.draws:
            rng = random.Random(draw.seed)
            plain = draw.letters
            sections: list = []
            for k, (shape, line) in enumerate(zip(self.shape, self.page.lines)):
                try:
                    made = wr.write(
                        self.universe,
                        self.bound,
                        self.family,
                        rules,
                        [shape],
                        [line],
                        plain,
                        [draw.starts[k]],
                        rng,
                        errors=ERRORS,
                        units=self.units,
                    )
                except wr.DeadTurn:
                    lost += len(shape)
                    sections = None
                    continue
                lost += made.left_out
                written += made.written
                plain = plain[made.written + made.left_out :]
                lines += section_lines(made.sections[0], line)
                if sections is not None:
                    sections.append(made.sections[0])
            plants.append(sections)
        return lines, lost / max(1, lost + written), plants


def section_lines(section: list, lines: list[int]) -> list[list[tuple[str, ...]]]:
    """A written paragraph's lines as words of seam units (as seam_autokey.page_lines)."""
    out: dict[int, list] = {}
    for word, line in zip(section, lines):
        out.setdefault(line, []).append(sa.seam_units(word[0]))
    return list(out.values())


@dataclass
class Fitness:
    """The fitness of a table against a target seam (module): hard conditions, then the shape of the seam."""

    universe: rd.Universe
    plants: Plants
    page: sa.PageWords
    target: collections.Counter
    conditions: Conditions
    cache: dict = field(default_factory=dict)

    def __call__(self, table: tuple[int, ...]) -> float:
        return self.details(table)["fitness"]

    def details(self, table: tuple[int, ...]) -> dict:
        if table in self.cache:
            return self.cache[table]
        books = [self.plants.bound.books]
        cover = coverage_of(self.universe, self.page, books, table) if self.conditions.cover_min > 0 else None
        out = {"coverage": cover}
        if cover is not None and cover < self.conditions.cover_min:
            out |= {"fitness": FAILED + cover, "failed": "coverage"}
        else:
            lines, lost, _ = self.plants.write(table)
            counts = collections.Counter(sa.seam_pairs(lines))
            shape = weighted_shape(counts, self.target)
            out |= {
                "lost": round(lost, 3),
                "pairs": sum(counts.values()),
                "shape": shape,
            }
            if lost > self.conditions.lost_max:
                out |= {"fitness": FAILED / 2 - lost, "failed": "lost"}
            else:
                out["fitness"] = shape
        self.cache[table] = out
        return out


def weighted_shape(counts: collections.Counter, target: collections.Counter) -> float:
    """
    The correlation of log2 lift, plant against target, over the target's cells counted MIN_CELL times, weighted by
    the target's count; the plant's lift smoothed ((count + PSEUDO) / (expected + PSEUDO)).
    """
    ref = sa.lifts(target)
    cells = [cell for cell, (_, n) in ref.items() if n >= MIN_CELL]
    total = sum(counts.values())
    if not cells or not total:
        return -1.0
    rows, cols = collections.Counter(), collections.Counter()
    for (a, b), c in counts.items():
        rows[a] += c
        cols[b] += c
    x = np.log2([ref[c][0] for c in cells])
    expected = np.array([rows[a] * cols[b] / total for a, b in cells])
    y = np.log2((np.array([counts.get(c, 0) for c in cells]) + PSEUDO) / (expected + PSEUDO))
    w = np.array([ref[c][1] for c in cells], dtype=float)
    w /= w.sum()
    dx, dy = x - (w * x).sum(), y - (w * y).sum()
    var = (w * dx * dx).sum() * (w * dy * dy).sum()
    return float((w * dx * dy).sum() / np.sqrt(var)) if var > 0 else 0.0


def dealt(lines: list[list[tuple[str, ...]]], seed: int) -> collections.Counter:
    """The seam of the lines with their words dealt inside each line (one deal)."""
    rng = random.Random(seed)
    out = []
    for line in lines:
        line = list(line)
        rng.shuffle(line)
        out.append(line)
    return collections.Counter(sa.seam_pairs(out))


def search(
    fitness: Fitness, entries: tuple[int, ...], evals: int, seed: int, label: str
) -> tuple[tuple[int, ...], dict]:
    progress = report.Progress(report.job_name(), total=evals, unit="table")
    calls = 0

    def score(table: tuple[int, ...]) -> float:
        nonlocal calls
        calls += 1
        if calls % 25 == 0:
            progress.advance(25, label)
        return fitness(table)

    start = keep_table(fitness.universe)
    table, _, ascents = wr.search_table(score, start, wr.KEEP + 1, evals, random.Random(seed), entries)
    progress.finish()
    return table, fitness.details(table) | {"ascents": ascents}


def control(
    universe: rd.Universe,
    bound: wr.Bound,
    family: int,
    page: sa.PageWords,
    plain: list[int],
    conditions: Conditions,
    evals: int,
    seed: int,
) -> None:
    """Command control (module)."""
    entries = table_entries(universe, bound)
    rng = random.Random(seed)
    truth = list(keep_table(universe))
    for e in entries:
        truth[e] = rng.randrange(wr.KEEP + 1)
    truth = tuple(truth)
    target_plants = Plants.drawn(universe, bound, family, page, plain, TARGET_PLANTS, TARGET_SEED, 0)
    target_lines, target_lost, _ = target_plants.write(truth)
    target = collections.Counter(sa.seam_pairs(target_lines))
    stand_page = stand_in_page(universe, bound, family, page, plain, truth)
    fit_plants = Plants.drawn(universe, bound, family, page, plain, PLANTS, FIT_SEED, TARGET_PLANTS + 1)
    print(
        json.dumps(
            {
                "program": bound.program,
                "family": family,
                "entries": len(entries),
                "evals": evals,
                "conditions": conditions.__dict__,
                "target_pairs": sum(target.values()),
                "target_lost": round(target_lost, 3),
                "truth": named(universe, truth, entries),
            }
        ),
        flush=True,
    )
    print(
        "Prediction: " + __doc__.split("Prediction (written before the run): ")[1].split("\n\n")[0],
        flush=True,
    )
    for label, goal in (("planted", target), ("dealt", dealt(target_lines, DEAL_SEED))):
        fitness = Fitness(universe, fit_plants, stand_page, goal, conditions)
        true_score = fitness.details(truth)
        found, got = search(fitness, entries, evals, seed + 1, label)
        same = sum(found[e] == truth[e] for e in entries)
        print(
            json.dumps(
                {
                    "target": label,
                    "truth_fitness": true_score,
                    "found": got,
                    "entries_as_truth": same,
                    "found_table": named(universe, found, entries),
                }
            ),
            flush=True,
        )


def stand_in_page(
    universe: rd.Universe,
    bound: wr.Bound,
    family: int,
    page: sa.PageWords,
    plain: list[int],
    truth: tuple[int, ...],
) -> sa.PageWords:
    """A plant of the page's shape written by the true table, every paragraph written (the manuscript's stand-in)."""
    for k in range(PLANTS):
        stand_in = Plants.drawn(universe, bound, family, page, plain, 1, PAGE_SEED + k, TARGET_PLANTS)
        sections = stand_in.write(truth)[2][0]
        if sections is not None:
            return sa.PageWords.of_sections(universe, page.name, sections, page.lines)
    raise ValueError("the true table leaves a paragraph without a letter in every stand-in draw")


def fit_book(
    universe: rd.Universe,
    bound: wr.Bound,
    family: int,
    page: sa.PageWords,
    plain: list[int],
    conditions: Conditions,
    evals: int,
) -> None:
    """Command fit (module): the book's seam and its dealt null."""
    entries = table_entries(universe, bound)
    lines = sa.book_lines()
    fit_plants = Plants.drawn(universe, bound, family, page, plain, PLANTS, FIT_SEED, TARGET_PLANTS + 1)
    print(
        json.dumps(
            {
                "program": bound.program,
                "family": family,
                "entries": len(entries),
                "evals": evals,
                "conditions": conditions.__dict__,
            }
        ),
        flush=True,
    )
    for label, goal in (
        ("book", collections.Counter(sa.seam_pairs(lines))),
        ("dealt", dealt(lines, DEAL_SEED)),
    ):
        fitness = Fitness(universe, fit_plants, page, goal, conditions)
        found, got = search(fitness, entries, evals, FIT_SEED, label)
        print(
            json.dumps(
                {
                    "target": label,
                    "bare": fitness.details(keep_table(universe)),
                    "found": got,
                    "found_table": named(universe, found, entries),
                }
            ),
            flush=True,
        )


if __name__ == "__main__":
    main()
