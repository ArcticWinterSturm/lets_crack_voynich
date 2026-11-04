"""
The practical test and the truth's reserve for the cuts driven by a state (state_cuts.py, wave 3 short_programs_statecut.py).
practical.py's test and threshold (READABLE, printed at the head, unchanged) and reserve.py's measure, on plants written with
a state cut; no claim about the manuscript.

practical  The cracker gets a plant, knows neither program, key nor settings, and searches every family of the wave (both
           kinds, every pair of state_cuts.RULES, every listed program). Cascade (cascade.py, stages 3 to 5 unchanged): first
           stage state_cuts.StateCoverage over every program (per paragraph the setting writing the most words with the
           fewest pieces, the phase respected inside a word), the leading KEPT by it read flat, the quick straightener on
           16, the full one on 2; the screen by V. Plants: two pairs without `sign` and one with it (RemoteFox's oil
           example, first:before:sign), favourable and valid draws, no slips. The plants' base is a chain onto ring 1,
           whose items are long, so A and B cut differently (on the gate's ring 4 most items are a sign or two and either
           rule alone reads a state plant: tests).
reserve    reserve.py's numbers (V and the sum over all paths under the true key minus under the key found; the gain over
           the pieces dealt) by readers of one plant: `state` the true program; `free` the same two cuts as free choices of
           a cell, no state (a book of cuts); `fixed` the cut A alone. On a plant of the fixed cut A alone: `fixed` (the
           truth) and the state programs first:A:sign and turns:A:sign (the freedom the wave adds).
coverage   the control numbers per family on f58r (run_coverage), no claim about a cipher.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/statecut_practical.py practical --workers 3 > results/2026-11-04_short_programs_statecuts/practical_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/statecut_practical.py reserve --workers 3 > results/2026-11-04_short_programs_statecuts/reserve_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/statecut_practical.py coverage > results/2026-11-04_short_programs_statecuts/coverage_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
import multiprocessing

import numpy as np

from box import control
from box import sources
from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import cascade as cs
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import practical as pr
from bruteforcers.short_programs import state_cuts as sx
from bruteforcers.short_programs import short_programs as lamac

KEPT = 60
BASE = "q1+find4+thread1"
PLANTS = (
    ("first before>unit", "first:before:unit"),
    ("turns wprev2/after", "turns:after:wprev2"),
    ("first before>sign", "first:before:sign"),
)
DRAWS = (("fav", "favourable", (1, 2)), ("val", "valid", (11, 12)))
RESERVE_PLANTS = (("first:before:unit", 1), ("turns:after:wprev2", 1), ("first:before:sign", 1), ("unit", 1))
PREDICTION = """\
State plants without sign: readable on the screen of all families at place 1 or near it on favourable draws; valid draws as
  the fixed cuts', some lost on collisions; the free reader (A and B without the state) reads them too, with a smaller reserve.
State plant with sign: the true program reads it, but programs with sign in another family read nearly anything, so false
  programs may come before it; its reserve smaller than without sign.
A fixed-cut plant read by first:A:sign / turns:A:sign: the truth's reserve shrinks against the fixed reader's."""

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    print(sources.banner(sources.page(rd.PAGE)), flush=True)
    if args.command == "reserve":
        run_reserve(args.workers)
        return
    if args.command == "coverage":
        run_coverage()
        return
    if args.summary:
        pr.print_summary(list(pr.load_done(args.results).values()))
        return
    box = control.Control(
        "short_programs_statecut_practical",
        control.Rule(holds="plants_not_readable <= 0", checks=(), power=None, show=(), prediction=PREDICTION),
        pr.measure_label,
        seed=lamac.SEED,
        script=__file__,
    )
    print(box.header(), flush=True)
    print(pr.THRESHOLD, flush=True)
    cases = cases_of_the_test()
    if args.only:
        cases = [c for c in cases if any(pr.case_name(c).startswith(f"{x}|") for x in args.only.split(","))]
    print(f"plants: {len(cases)}; space: every family of the wave ({sum(len(v) for v in sx.bundled()['families'].values())} programs)", flush=True)
    done = pr.load_done(args.results)
    todo = [c for c in cases if pr.case_name(c) not in done]
    rows = [r for r in done.values() if r["name"] in {pr.case_name(c) for c in cases}]
    with multiprocessing.Pool(args.workers, init_worker, maxtasksperchild=4) as pool, open(args.results, "a") as out:
        for row in pool.imap_unordered(run_case, todo):
            rows.append(row)
            out.write(json.dumps(row) + "\n")
            out.flush()
            pr.print_case(row)
    pr.print_summary(rows)
    print_family_summary(rows)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("practical", "reserve", "coverage"))
    p.add_argument("--workers", type=int, default=3)
    p.add_argument("--results", default="statecut_practical_rows.jsonl", help="one line per finished plant; a rerun goes on")
    p.add_argument("--only", default="", help="plants by label, comma separated (a control run)")
    p.add_argument("--summary", action="store_true", help="only the summary of the rows in --results")
    return p.parse_args()


def cases_of_the_test() -> list[pr.Case]:
    return [
        pr.Case(f"{label} {tag}", draw, f"{BASE}+{family}", seed)
        for label, family in PLANTS
        for tag, draw, seeds in DRAWS
        for seed in seeds
    ]


def init_worker() -> None:
    ctx = sx.context()
    latin = models.latin()
    pr._WORKER.update(latin=latin)
    _WORKER.update(
        ctx=ctx,
        plain=pl.latin_letters(8000),
        latin=latin,
        lines=ctx.lines,
        screen=ScreenBooks.of(ctx.composer),
    )


class ScreenBooks:
    """
    What the first stage needs of every listed program without its page: per base and rule the distinct tables of the
    settings (piece ids per letter) and per setting its table (-1 none). Built once per worker; the page changes per plant.
    """

    def __init__(self, data: dict, tables: dict[tuple[int, str], tuple[np.ndarray, np.ndarray]]) -> None:
        self.data = data
        self.tables = tables

    @classmethod
    def of(cls, composer: st.Composer) -> ScreenBooks:
        data = sx.bundled()
        used = sorted({i for members in data["families"].values() for i in members})
        by_steps: dict[tuple[str, ...], list[int]] = {}
        for i in used:
            inp, *steps = data["bases"][i].split("+")
            by_steps.setdefault(tuple(steps), []).append(i)
        tables = {}
        for steps, indices in by_steps.items():
            books = sx.rule_books(composer, steps, tuple(data["rules"]))
            for i in indices:
                q = sx.QUARTER_INPUTS.index(data["bases"][i].split("+")[0])
                for rule, book in books.items():
                    one = book[:, :, q]
                    live = (one >= 0).any(1)
                    distinct, inverse = np.unique(one[live], axis=0, return_inverse=True)
                    at = np.full(len(one), -1, dtype=np.int32)
                    at[live] = inverse.reshape(-1)
                    tables[(i, rule)] = (at, distinct.astype(np.int32))
        return cls(data, tables)

    def screen(self, cover: sx.StateCoverage) -> list[tuple[int, int, str, int]]:
        """(words, pieces, family, base index) of every listed program."""
        out = []
        for family, members in self.data["families"].items():
            if not members:
                continue
            kind = family.split(":")[0]
            rows_a, rows_b, owner = self.pairs_of(family)
            if not owner:
                continue
            words, pieces = cover.per_section(has_of(rows_a, cover.size), has_of(rows_b, cover.size), kind)
            owner_arr = np.array(owner)
            for i in members:
                mine = np.flatnonzero(owner_arr == i)
                if not len(mine):
                    continue
                w = p = 0
                for k in range(words.shape[1]):
                    best = mine[np.lexsort((pieces[mine, k], -words[mine, k]))[0]]
                    w += int(words[best, k])
                    p += int(pieces[best, k])
                out.append((w, p, family, i))
        return out


    def pairs_of(self, family: str) -> tuple[list[np.ndarray], list[np.ndarray], list[int]]:
        """The distinct (table of A, table of B) of every program of a family under every setting, and their base."""
        kind, a, b = family.split(":")
        rows_a, rows_b, owner = [], [], []
        for i in self.data["families"][family]:
            at_a, tab_a = self.tables[(i, a)]
            at_b, tab_b = self.tables[(i, b)]
            both = (at_a >= 0) & (at_b >= 0)
            for x, y in set(zip(at_a[both].tolist(), at_b[both].tolist())):
                rows_a.append(tab_a[x])
                rows_b.append(tab_b[y])
                owner.append(i)
        return rows_a, rows_b, owner


TEST_WORDS = ("oil", "okain", "qokain", "qokaiin", "daiin", "chol", "shol")
PAIRS_WITH_OIL = ("okain", "qokain", "qokaiin")


def run_coverage() -> None:
    """
    The control numbers of the wave (cut_families.py's, with the phase of state_cuts.StateCoverage): per family the
    programs, the share of f58r's words some program writes under some setting (cut_families.py's "fixed quarter"
    column, the check: before > sign 0.968, unit > sign 0.981), the share the best program writes with one setting a
    paragraph, the programs writing at least 0.9 of them, the test words some program writes, and whether one program under one setting writes oil together
    with okain / qokain / qokaiin. `turns` is a bound (any start in every word).
    """
    from vm2 import lattices

    ctx = sx.context()
    screen = ScreenBooks.of(ctx.composer)
    cover = sx.StateCoverage(ctx.universe, ctx.page)
    test_page = rd.page_of(ctx.universe, [[lattices.chains_of_spellings((w,), bench_units=True) for w in TEST_WORDS]])
    test = sx.StateCoverage(ctx.universe, test_page)
    tokens = len(cover.word_type)
    print(f"f58r: {tokens} tokens; families with sign apart (sign composes a word sign by sign)")
    print(
        "kind | A | B | sign | programs | words some program writes under some setting | the best program, one setting a "
        "paragraph | programs >= 0.9 | test words | one setting writes oil with"
    )
    for family, members in screen.data["families"].items():
        if not members:
            continue
        kind, a, b = family.split(":")
        rows_a, rows_b, owner = screen.pairs_of(family)
        if not owner:
            print(f"{kind:5s} | {a:10s} | {b:10s} | {'sign' if sx.has_sign(family) else '':4s} | {len(members):4d} | no setting where both write", flush=True)
            continue
        has_a, has_b = has_of(rows_a, cover.size), has_of(rows_b, cover.size)
        fewest = cover.fewest(has_a, has_b, kind)[:, cover.word_type] < sx.INF
        union = float(fewest.any(0).mean())
        words, _ = cover.per_section(has_a, has_b, kind)
        owner_arr = np.array(owner)
        best = [
            sum(int(words[owner_arr == i][:, k].max()) for k in range(words.shape[1])) / tokens
            for i in members
            if (owner_arr == i).any()
        ]
        written = test.fewest(has_a, has_b, kind)[:, test.word_type] < sx.INF
        oil = TEST_WORDS.index("oil")
        marks = " ".join(("+" if written[:, k].any() else "-") + w for k, w in enumerate(TEST_WORDS))
        with_oil = [w for w in PAIRS_WITH_OIL if (written[:, oil] & written[:, TEST_WORDS.index(w)]).any()]
        print(
            f"{kind:5s} | {a:10s} | {b:10s} | {'sign' if sx.has_sign(family) else '':4s} | {len(members):4d} | {union:.3f} | {max(best):.3f} | "
            f"{sum(x >= 0.9 for x in best):4d} | {marks} | {' '.join(with_oil) or 'none'}",
            flush=True,
        )


def has_of(rows: list[np.ndarray], size: int) -> np.ndarray:
    table = np.array(rows)
    has = np.zeros((len(table), size), dtype=bool)
    r, letter = np.nonzero(table >= 0)
    has[r, table[r, letter]] = True
    return has


def show_all(ctx: sx.Context, seed: int) -> cs.Result:
    """The cascade over every family of the wave: the state coverage first, then cascade.straightened."""
    out = cs.Result()
    started = time.perf_counter()
    cover = sx.StateCoverage(ctx.universe, ctx.page)
    screened = _WORKER["screen"].screen(cover)
    screened.sort(key=lambda row: (-row[0], row[1]))
    bases = _WORKER["screen"].data["bases"]
    named = [sx.program_named(f"{bases[i]}+{family}") for _, _, family, i in screened]
    out.seconds["coverage"] = time.perf_counter() - started
    out.asked["coverage"] = len(named)
    out.order["coverage"] = [p.name for p in named]
    return cs.straightened(ctx, named[:KEPT], rd.Coverage(ctx.universe, ctx.page), seed, out)


def listed_name(name: str) -> str:
    """The plant's program as the list holds it: a base whose books of A and B are the same (the cheapest name)."""
    program = sx.program_named(name)
    data = _WORKER["screen"].data
    ctx = _WORKER["ctx"]
    want = st.fingerprint(ctx.book(program))
    for i in data["families"][program.output]:
        inp, *steps = data["bases"][i].split("+")
        other = sx.StateCutProgram(inp, tuple(steps), program.a, program.b, program.kind)
        if st.fingerprint(ctx.book(other)) == want:
            return other.name
    raise ValueError(f"{name}: not in {sx.LIST_FILE}")


def make_plant(case: pr.Case) -> tuple[np.ndarray, pl.Plant]:
    ctx = _WORKER["ctx"]
    program = sx.program_named(case.program)
    book = ctx.book(program)
    text = _WORKER["plain"][(case.seed * pr.TEXT_STEP) % pr.TEXT_ROOM :]
    choose = pl.favourable_draw if case.draw == "favourable" else pl.valid_draw
    settings, permutation = choose(book, text, case.seed, program.walk)
    made = pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections),
        text,
        case.seed,
        permutation=permutation,
        walk=program.walk,
        lines=_WORKER["lines"],
    )
    return book, made


def run_case(case: pr.Case) -> dict:
    started = time.perf_counter()
    row: dict = {"name": pr.case_name(case), "label": case.label, "program": case.program, "seed": case.seed, "own": "statecuts"}
    try:
        book, made = make_plant(case)
    except ValueError as e:
        return row | {"no_draw": str(e)}
    ctx = _WORKER["ctx"].with_page(made.sections)
    program = sx.program_named(listed_name(case.program))
    alone = {rule: words_alone(ctx, program, rule, made.settings) for rule in (program.a, program.b)}
    row |= {
        "listed_as": program.name,
        "written": made.written,
        "left": round(made.left_out / max(1, made.left_out + made.written), 3),
        "settings": made.settings,
        "pieces": [len(set(book[t].reshape(-1).tolist()) - {-1}) for t in made.settings],
        "words_by_one_rule": alone,
        "ceiling": pr.ceiling(ctx, program, made),
        "spaces": {},
    }
    row["spaces"]["statecuts"] = pr.space_row(show_all(ctx, case.seed), made, program, ctx)
    row["seconds"] = round(time.perf_counter() - started)
    return row


def words_alone(ctx: sx.Context, program: sx.StateCutProgram, rule: str, settings: list[int]) -> float:
    """The share of the plant's words one of its two cuts writes by itself under the true settings (what the state adds)."""
    book = ctx.composer.codebook(program.part(rule))
    read = total = 0
    for k, (page, setting) in enumerate(zip(ctx.paragraph_pages(), settings)):
        got = rd.read(ctx.universe, book[setting : setting + 1], page)
        read += sum(w is not None for w in got.reading.sections[0])
        total += len(ctx.page.words[k])
    return round(read / max(1, total), 3)


def print_family_summary(rows: list[dict]) -> None:
    """Which families stood before the first readable program, per plant (the false programs a reader gets through)."""
    print("\nper plant: the families of the screen before the first readable program, the share of words one cut writes alone")
    for row in sorted(rows, key=lambda r: r["name"]):
        if row.get("no_draw"):
            print(f"  {row['label']:24s} {row['seed']:3d} no draw: {row['no_draw']}")
            continue
        space = row["spaces"]["statecuts"]
        first = space["first_readable"] or len(space["screen"]) + 1
        before = [r["program"].split("+")[-1] for r in space["screen"][: first - 1]]
        print(
            f"  {row['label']:24s} {row['seed']:3d} first readable {space['first_readable']} true at {space['true_rank']} | "
            f"one cut alone {row['words_by_one_rule']} | before it: {', '.join(before) or '-'} | {space['lost_at']}",
            flush=True,
        )
        for k, r in enumerate(space["screen"][: max(pr.LEADING_ROWS, first)]):
            if "value" in r:
                print(
                    f"      #{k + 1} {r['program']:44s} V {r['value']:9.1f} back {r['up']:.3f}/{r['exact']:.3f} words {r['words']:.2f} {r['latin']}",
                    flush=True,
                )


def init_reserve_worker() -> None:
    ctx = sx.context()
    _WORKER.update(ctx=ctx, plain=pl.latin_letters(8000), latin=models.latin(), lines=ctx.lines)


def run_reserve(workers: int) -> None:
    print(PREDICTION, flush=True)
    jobs = []
    for family, seed in RESERVE_PLANTS:
        if ":" in family:
            kind, a, b = family.split(":")
            readers = ["state", "free", f"fixed {a}"]
        else:
            readers = [f"fixed {family}", f"first:{family}:sign", f"turns:{family}:sign"]
        jobs += [(family, seed, reader) for reader in readers]
    print(
        "plant | seed | reader | true key back (up to dup/exact), words, V, sum | found back, words, V, sum | reserve V, sum | gain over dealt | seconds",
        flush=True,
    )
    with multiprocessing.Pool(workers, init_reserve_worker) as pool:
        for row in pool.imap(reserve_of, jobs):
            print(row, flush=True)


def reader_book(ctx: sx.Context, written: sx.StateCutProgram | st.Program, reader: str) -> tuple[np.ndarray, rd.Reader]:
    """The book and reader of a reader's name over the plant's base (BASE)."""
    inp, *steps = BASE.split("+")
    if reader == "state":
        return ctx.book(written), ctx.reader(written)
    if reader == "free":
        a = ctx.composer.codebook(written.part(written.a))
        b = ctx.composer.codebook(written.part(written.b))
        book = np.concatenate([a, b], axis=2)
        book[~(a >= 0).any((1, 2)) | ~(b >= 0).any((1, 2))] = -1
        return book, rd.Reader(cuts=True)
    if reader.startswith("fixed "):
        program = st.Program(inp, tuple(steps), reader.split()[1])
        return ctx.book(program), ctx.reader(program)
    program = sx.program_named(f"{BASE}+{reader}")
    return ctx.book(program), ctx.reader(program)


def reserve_of(job: tuple) -> str:
    family, seed, reader = job
    ctx = _WORKER["ctx"]
    latin = _WORKER["latin"]
    written = sx.program_named(f"{BASE}+{family}")
    write_book = ctx.book(written)
    text = _WORKER["plain"][(seed * pr.TEXT_STEP) % pr.TEXT_ROOM :]
    walk = written.walk
    try:
        settings, permutation = pl.favourable_draw(write_book, text, seed, walk)
    except ValueError as e:
        return f"{family} | {seed} | {reader} | no draw: {e}"
    made = pl.write(
        ctx.universe,
        write_book,
        settings,
        pl.lengths_of(ctx.sections),
        text,
        seed,
        permutation=permutation,
        walk=walk,
        lines=_WORKER["lines"],
    )
    plant = ctx.with_page(made.sections)
    book, rd_reader = reader_book(plant, written, reader)
    tables = sg.Tables.of(plant.universe, book, plant.page, rd_reader)
    key = pl.true_key(made)
    chosen = []
    for k, s in enumerate(settings):
        if not (book[s] >= 0).any():
            return f"{family} | {seed} | {reader} | the reader has no setting {s}"
        same = next((t for t in tables.flat[k] if (book[t] == book[s]).all()), None)
        if same is None:
            tables.flat[k][s] = tables.read_one(s, tables.pages[k])
            same = s
        chosen.append(same)
    true_read = tables.read(key, chosen, latin, "language")
    true_back = pl.up_to_duplicates(key, true_read, made)
    true_sum = sg.path_sum(tables, key, chosen, latin)
    started = time.perf_counter()
    got = sg.straighten(plant.universe, book, plant.page, seed, reader=rd_reader)
    seconds = time.perf_counter() - started
    found_back = pl.up_to_duplicates(got.solution.mapping, got.read, made)
    found_sum = sg.path_sum(tables, got.solution.mapping, got.settings, latin)
    dealt = rd.page_of(
        plant.universe, rd.dealt_pieces(plant.sections, got.read.pieces, random.Random(seed)), lines=_WORKER["lines"]
    )
    null = sg.straighten(plant.universe, book, dealt, seed + 1, reader=rd_reader, **sg.QUICK)
    gain = got.value - null.value
    return (
        f"{family:20s} | {seed} | {reader:22s} | {true_back['up_to_duplicates']:.3f}/{true_back['exact']:.3f}, {true_read.words_read:.2f}, V {true_read.value:8.1f} sum {true_sum:8.1f} | "
        f"{found_back['up_to_duplicates']:.3f}/{found_back['exact']:.3f}, {got.read.words_read:.2f}, V {got.value:8.1f} sum {found_sum:8.1f} | "
        f"{true_read.value - got.value:+7.1f} {true_sum - found_sum:+7.1f} | {gain:+7.1f} | {seconds:.0f}"
    )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
