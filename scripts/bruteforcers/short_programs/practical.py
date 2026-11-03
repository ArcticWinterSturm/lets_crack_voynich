"""
The practical test of the cracker, the only gate before the pool (RemoteFox 3 Nov 2026: "pokud to nefunguje tak to prostě
nefunguje. mě nezajímají akademické píčoviny ... musí to fungovat prakticky správně"). It replaces "the program must be
first": the cracker gets a planted text, knows neither program, key nor settings, and what it shows must have the text
readably in it. A twin that reads the same text is success, a twin with another text is not.

Question  Is the planted text readable in what the cascade (cascade.py) shows over the space?
Measure   plant.up_to_duplicates of every straightened program of the screen against the plant's true letters. READABLE
          below, fixed before the first run and printed at the head. Rank = the place of the first readable program on
          the screen; programs before it are the false programs a reader has to get through.
Null      none here (nothing is claimed about a text): gate.py and the reserve mode (the pieces dealt) hold the nulls.
Control   this is the control: plants without a state, with a walk, cutting, each on favourable and valid draws, clean and
          with scribe's slips, on the space of fixed quarters, the space of walks and `any` in its own table.
Merges    nothing beyond the 17 classes of the plain text (latin17); programs with one code book are one in the list.

Wave 2    (--wave 2) the e / i step by paragraph (ei_step.ParaProgram) over the cheap families: the fixed quarter, the walks
          +1 / -1 / +2 by letter, word, line and the driven walks, the fixed cuts by the thread (fixed quarter); each family
          with every program also under every variation of --search that changes its book. One screen over all of them by
          V beside each family's own. Before / after: the same plants and code with --search none and with the variations.
          Plants with a step (a paragraph written varied, another as copied) and without one.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/practical.py --workers 4 > results/2026-11-03_short_programs_walks/practical_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/practical.py --wave 2 --search none --results wave2_before_rows.jsonl --workers 3 > results/2026-11-03_ei_wave2/practical_before_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import argparse
import multiprocessing
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import control
from box import sources
from box.battery import models
from box.plaintext import latin17
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import ei_step as ei
from bruteforcers.short_programs import ei_wave
from bruteforcers.short_programs import cascade as cs
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import short_programs as lamac

READABLE_UP_TO_DUPLICATES = 0.85
READABLE_EXACT = 0.70
THRESHOLD = f"""\
READABLE: up to duplicates >= {READABLE_UP_TO_DUPLICATES} and exactly >= {READABLE_EXACT} of the letters written, words in order.
Fixed before the first run from readings of old plants set beside the truth, in Latin (first words of paragraph 1):
  1.00 / 0.93  truth to etple salii depecet popte cod alic ad e hocl   read  to etmpe salii demecet polte cod alic ad e hocl    readable
  1.00 / 0.78  truth ine coici ecees isticne csecu ricu eomn ie c uo   read  ise coici ecees inticse csecu ricu eoms ie c uo     readable
  0.92 / 0.76  truth u p p icia nsu a e ri a un e u na u e u a p a     read  u m d icia nsu m e ri d un d u nd u m u m a m       the edge
  0.74 / 0.63  truth umd c run ttran s rn doi n m ultoc i am mai s     read  usu n dan teden c un dui n s artac i es sti c       not readable
  0.69 / 0.48  truth i u ng it d i c e n hc i e nc i c u t u o r d     read  c u ni ci c i t e n fa d e nt i t u i u m a t       not readable
(chance, a random key on the true settings: 0.17 to 0.33 up to duplicates).
"""
PREDICTION = """\
Fixed quarter, whole items: favourable draws readable within the first few of the screen; valid draws as the unit test, some fail
  on the wheel's collisions; with slips the ceiling itself is under the threshold on many plants.
Walks: reads as well or better than fixed on what the text allows: a wrong walk cannot write the words at all, so false programs
  should be fewer; on bases with many gaps a walk loses more letters, and the draw decides.
Cuts: the reading through thread cuts reads many more words for every program, so more false programs before the truth.
Any: not recognised (its numbers are inflated)."""
TEXT_STEP = 531
TEXT_ROOM = 6000
ERRORS = 0.04
FOREIGN = 0.1
SHOW = 50
LEADING_ROWS = 4
CUT_SEEDS = 3
FAVOURABLE_SEEDS = (1, 2, 3, 4, 5)
VALID_SEEDS = (11, 12, 13, 14, 15)
WAVE2_PREDICTION = """\
With a step: readable where the same plant without the step would be (the true program's book holds the copy and the
  variant), on the screen of all families at place 1 or near it; --search none reads the varied paragraphs badly or not at all.
Without a step: as --search none, the same first readable place or a twin of the true program with a variation that reads
  the same text above it; false programs with a variation may come before the truth where the draw is valid."""

_WORKER: dict = {}


@dataclass(frozen=True)
class Case:
    """One plant and the spaces it goes through."""

    label: str
    draw: str
    program: str
    seed: int
    slips: bool = False
    cut: str | None = None
    reader: str | None = None
    wave: int = 1
    search: tuple[str, ...] = ()

    @property
    def walk(self) -> st.Walk | None:
        return ei.program_named(self.program).walk


def main() -> None:
    args = parse_args()
    if args.summary:
        print_summary(list(load_done(args.results).values()))
        return
    box = control.Control(
        "short_programs_practical",
        control.Rule(holds="plants_not_readable <= 0", checks=(), power=None, show=(), prediction=PREDICTION),
        measure_label,
        seed=lamac.SEED,
        script=__file__,
    )
    print(box.header(sources.banner(sources.page(rd.PAGE))), flush=True)
    print(THRESHOLD, flush=True)
    search = () if args.search == "none" else tuple(args.search.split(","))
    if args.wave == 2:
        print(f"wave 2, variations searched: {', '.join(search) or 'none'}\n{WAVE2_PREDICTION}", flush=True)
        cases = cases_of_wave2(search)
    else:
        cases = cases_of_the_test(args.kinds.split(","), args.seeds)
    if args.only:
        cases = [
            c
            for c in cases
            if any(
                case_name(c).startswith(f"{label}|") and case_name(c).endswith(f"|{seed}")
                for label, seed in only_of(args.only)
            )
        ]
    spaces = "fixed, walks, cuts, all" if args.wave == 2 else "fixed, walks, any"
    print(f"plants: {len(cases)}; spaces: {spaces}", flush=True)
    done = load_done(args.results)
    todo = [c for c in cases if case_name(c) not in done]
    rows = list(done.values())
    with (
        multiprocessing.Pool(args.workers, init_worker, (args.wave,), maxtasksperchild=4) as pool,
        open(args.results, "a") as out,
    ):
        for row in pool.imap_unordered(run_case, todo):
            rows.append(row)
            out.write(json.dumps(row) + "\n")
            out.flush()
            print_case(row)
    print_summary(rows)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--kinds", default="fixed,walk,cut", help="which plants: fixed, walk, cut, slips of each by --slips")
    p.add_argument("--seeds", type=int, default=5, help="draws of each kind")
    p.add_argument(
        "--results", default="practical_rows.jsonl", help="one line per finished plant: a rerun goes on from it"
    )
    p.add_argument("--only", default="", help="plants by label:seed, comma separated (a control run)")
    p.add_argument("--summary", action="store_true", help="only the summary of the rows in --results (a run cut off)")
    p.add_argument("--wave", type=int, choices=(1, 2), default=1, help="2: the e / i step by paragraph (module)")
    p.add_argument(
        "--search",
        default=",".join(ei_wave.VARIATIONS),
        help="wave 2: the variations searched, comma separated, or none",
    )
    return p.parse_args()


def only_of(text: str) -> list[tuple[str, str]]:
    return [tuple(item.rsplit(":", 1)) for item in text.split(",")]


def measure_label(data, rng):
    return {"plants_not_readable": 0.0}


FIXED_PLANT = "q1+next2+thread4+item"
WALK_PLANTS = (
    "next.letter+find4+item",
    "prev.letter+opposite+next2+thread4+item",
    "opp.letter+find4+run",
    "next.word+opposite+next2+below+item",
    "p13.letter.word+find4+item",
)
WALK_THREAD = (
    "next.letter+thread4+item",
    "prev.word+thread4+item",
    "opp.letter+thread4+item",
    "p12.letter+thread4+item",
    "next.line+thread4+item",
)


def cases_of_the_test(kinds: list[str], seeds: int) -> list[Case]:
    """Every kind of plant on favourable and valid draws, clean and with slips, up to `seeds` draws each."""
    fav, val = FAVOURABLE_SEEDS[:seeds], VALID_SEEDS[:seeds]
    out: list[Case] = []
    for slips in (False, True):
        tag = "+slips" if slips else ""
        offset = 40 if slips else 0
        if "fixed" in kinds:
            out += [Case("fixed fav" + tag, "favourable", FIXED_PLANT, s + offset, slips) for s in fav]
            out += [Case("fixed val" + tag, "valid", FIXED_PLANT, s + offset, slips) for s in val]
        if "walk" in kinds:
            out += [
                Case("walk fav" + tag, "favourable", WALK_PLANTS[k % 5], s + offset, slips) for k, s in enumerate(fav)
            ]
            out += [Case("walk val" + tag, "valid", WALK_PLANTS[k % 5], s + offset, slips) for k, s in enumerate(val)]
            if not slips:
                out += [Case("walk thread4", "favourable", WALK_THREAD[k % 5], s, False) for k, s in enumerate(fav)]
        if "cut" in kinds:
            cuts = ("before", "after")
            short = fav[:CUT_SEEDS]
            out += [
                Case("cut fixed fav" + tag, "favourable", FIXED_PLANT, s + offset, slips, cuts[k % 2], cuts[k % 2])
                for k, s in enumerate(short)
            ]
            if not slips:
                out += [
                    Case("cut thread fav", "favourable", FIXED_PLANT, s, False, cuts[k % 2], "thread")
                    for k, s in enumerate(short)
                ]
    return out


WAVE2_STEP_PLANTS = {
    "opposite": (
        ("fixed fav", "favourable", "q1+opposite+opposite2+below+item", 1),
        ("fixed val", "valid", "q1+find4+thread1+item", 11),
        ("walk val", "valid", "next.word+find4+thread1+item", 11),
        ("cut fav", "favourable", "q1+opposite+opposite2+below+unit", 1),
    ),
    "i+1": (
        ("fixed fav", "favourable", "q1+opposite+find4+thread1+item", 1),
        ("fixed val", "valid", "q1+opposite+find4+thread1+item", 11),
        ("walk val", "valid", "next.letter+opposite+find4+thread1+item", 11),
        ("cut fav", "favourable", "q1+opposite+find4+thread1+unit", 1),
    ),
    "i-1": (
        ("fixed fav", "favourable", "q2+find4+above+opposite+item", 1),
        ("fixed val", "valid", "q2+find4+above+opposite+item", 11),
    ),
    "e+1": (("fixed val", "valid", "q2+find4+thread1+item", 11),),
}
WAVE2_PLAIN_PLANTS = (
    ("plain fixed fav", "favourable", FIXED_PLANT, 1),
    ("plain fixed val", "valid", FIXED_PLANT, 11),
    ("plain fixed fav", "favourable", "q1+opposite+find4+thread1+item", 1),
    ("plain fixed val", "valid", "q1+opposite+find4+thread1+item", 11),
    ("plain walk val", "valid", "next.letter+opposite+find4+thread1+item", 11),
    ("plain cut fav", "favourable", "q1+opposite+find4+thread1+unit", 1),
)


def cases_of_wave2(search: tuple[str, ...]) -> list[Case]:
    """
    Plants with a step by paragraph (opposite, i+1, i-1; e+1 on one) on a fixed quarter (favourable and valid), a walk
    and a fixed cut, and programs without one. The program of a plant is one where the variation changes many cells, the
    tables collide little and the draw exists (the gate's program changes 52 of 1 715 cells under i-1 and its opposite falls into the gaps of
    ring 4; under q1+opposite+next2+below+item even the true key reads 0.53 exactly on a valid draw).
    """
    out = [
        Case(f"ei {variation} {label}", draw, f"{program}{ei.PARA_MARK}{variation}@para", seed, wave=2, search=search)
        for variation, plants in WAVE2_STEP_PLANTS.items()
        for label, draw, program, seed in plants
    ]
    out += [
        Case(label, draw, program, seed, wave=2, search=search) for label, draw, program, seed in WAVE2_PLAIN_PLANTS
    ]
    return out


def case_name(case: Case) -> str:
    return f"{case.label}|{case.program}|{case.seed}"


def load_done(path: str) -> dict[str, dict]:
    if not Path(path).exists():
        return {}
    rows = [json.loads(line) for line in Path(path).read_text().splitlines() if line]
    return {row["name"]: row for row in rows}


def init_worker(wave: int = 1) -> None:
    lines = rd.manuscript_lines()
    ctx = sc.Context.of(rd.manuscript_sections(), lines=lines, all_cuts=True, ei=wave == 2)
    _WORKER.update(
        ctx=ctx,
        plain=pl.latin_letters(8000),
        units=pl.UnitsOfPage.of(ctx.sections),
        latin=models.latin(),
        fixed=[lamac.program_named(p["name"]) for p in lamac.wave_programs("quarter")],
        any=[lamac.program_named(p["name"]) for p in lamac.wave_programs("any")],
        bases=lamac.wave_bases(),
        lines=lines,
    )


def make_plant(case: Case) -> tuple[np.ndarray, pl.Plant]:
    """The plant of a case, the text from its own place of the held-out Latin; a step by paragraph varies one or two."""
    ctx = _WORKER["ctx"]
    program = ei.program_named(case.program)
    book = ctx.composer.cut_book(program, case.cut) if case.cut else ctx.book(program)
    text = _WORKER["plain"][(case.seed * TEXT_STEP) % TEXT_ROOM :]
    if isinstance(program, ei.ParaProgram):
        settings, permutation = ei.draw(book, text, case.seed, case.walk, case.draw == "favourable")
    else:
        choose = pl.favourable_draw if case.draw == "favourable" else pl.valid_draw
        settings, permutation = choose(book, text, case.seed, case.walk)
    foreign = FOREIGN if case.slips else 0.0
    return book, pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(ctx.sections, foreign),
        text,
        case.seed,
        ERRORS if case.slips else 0.0,
        foreign,
        _WORKER["units"],
        permutation,
        case.walk,
        _WORKER["lines"],
    )


def run_case(case: Case) -> dict:
    """One plant: the true program given (what the text allows), then blind over each space."""
    if case.wave == 2:
        return run_wave2(case)
    started = time.perf_counter()
    row: dict = {
        "name": case_name(case),
        "label": case.label,
        "program": case.program,
        "seed": case.seed,
        "cut": case.cut,
    }
    try:
        book, made = make_plant(case)
    except ValueError as e:
        return row | {"no_draw": str(e)}

    ctx = _WORKER["ctx"].with_page(made.sections, case.reader)
    program = lamac.program_named(case.program)
    row |= {
        "written": made.written,
        "left": round(made.left_out / max(1, made.left_out + made.written), 3),
        "pieces": [len(set(book[t].reshape(-1).tolist()) - {-1}) for t in made.settings],
        "ceiling": ceiling(ctx, program, made),
        "spaces": {},
    }
    bases = _WORKER["bases"] if not case.reader else [b for b in _WORKER["bases"] if not b.endswith("+sign")]
    walks = walks_of_the_test()
    row["spaces"]["fixed"] = space_row(cs.show_fixed(ctx, _WORKER["fixed"], case.seed), made, program, ctx)
    if case.reader in (None, "before", "after"):
        row["spaces"]["walks"] = space_row(
            cs.show_walks(ctx, bases, walks, case.seed, lamac.walk_program), made, program, ctx
        )
    else:
        row["spaces"]["walks"] = empty_space()
    row["spaces"]["any"] = any_row(ctx, made, case.seed) if case.reader is None else {"up": None, "exact": None}
    row["seconds"] = round(time.perf_counter() - started)
    return row


def run_wave2(case: Case) -> dict:
    """One plant over the families of wave 2, each with the variations searched, and one screen of them all by V."""
    started = time.perf_counter()
    row: dict = {"name": case_name(case), "label": case.label, "program": case.program, "seed": case.seed, "own": "all"}
    try:
        book, made = make_plant(case)
    except ValueError as e:
        return row | {"no_draw": str(e)}

    ctx = _WORKER["ctx"].with_page(made.sections)
    program = ei.program_named(case.program)
    lists = wave2_lists(case.search)
    row |= {
        "written": made.written,
        "left": round(made.left_out / max(1, made.left_out + made.written), 3),
        "settings": made.settings,
        "pieces": [len(set(book[t].reshape(-1).tolist()) - {-1}) for t in made.settings],
        "ceiling": ceiling(ctx, program, made),
        "sizes": {name: len(programs) for name, programs in lists.items()},
        "spaces": {},
    }
    results = {
        "fixed": cs.show_fixed(ctx, lists["fixed"], case.seed),
        "walks": cs.show_walks(ctx, lists["bases"], ei_wave.walks(), case.seed, ei_wave.walk_of_base),
        "cuts": cs.show_fixed(ctx, lists["cuts"], case.seed),
    }
    for name, result in results.items():
        row["spaces"][name] = space_row(result, made, program, ctx)
    merged = cs.Result(
        shown=sorted((s for r in results.values() for s in r.shown if s.value is not None), key=lambda s: -s.value),
        seconds={name: sum(r.seconds.values()) for name, r in results.items()},
    )
    row["spaces"]["all"] = space_row(merged, made, program, ctx)
    row["seconds"] = round(time.perf_counter() - started)
    return row


def wave2_lists(search: tuple[str, ...]) -> dict[str, list]:
    """The programs of wave 2 (ei_wave.lists) in this worker, built once."""
    key = ("wave2", search)
    if key not in _WORKER:
        _WORKER[key] = ei_wave.lists(_WORKER["ctx"], search)
    return _WORKER[key]


def base_name(program: st.Program | ei.ParaProgram) -> str:
    """A walk's base: the steps and output, with the e / i variation."""
    if isinstance(program, ei.ParaProgram):
        return f"{lamac.base_of(program.program)}{ei.PARA_MARK}{program.variation}@para"
    return lamac.base_of(program)


def walks_of_the_test() -> list[st.Walk]:
    """
    The walks every plant is searched over: all of them with period up to 3 from a free start, resets to period 2. The whole
    space is far more (st.walks); the test's false programs are scaled up separately (the `false` mode).
    """
    full = st.walks(3)
    return [w for w in full if not (w.reset and w.phases > 2)]


def ceiling(ctx: sc.Context, program: st.Program, made: pl.Plant) -> dict:
    """The program given, the key not: what the straightener gets from this text at best; the true key beside it."""
    book = ctx.book(program)
    reader = ctx.reader(program)
    latin = _WORKER["latin"]
    tables = sg.Tables.of(ctx.universe, book, ctx.page, reader)
    key = pl.true_key(made)
    settings = [setting_kept(tables, k, book, t) for k, t in enumerate(made.settings)]
    true_read = tables.read(key, settings, latin, "language")
    true = pl.up_to_duplicates(key, true_read, made)
    got = sg.straighten(ctx.universe, book, ctx.page, 1, reader=reader)
    found = pl.up_to_duplicates(got.solution.mapping, got.read, made)
    tables.reread(key, latin)
    return {
        "true_up": round(true["up_to_duplicates"], 3),
        "true_exact": round(true["exact"], 3),
        "true_words": round(true_read.words_read, 3),
        "true_value": round(true_read.value, 1),
        "up": round(found["up_to_duplicates"], 3),
        "exact": round(found["exact"], 3),
        "of_read": round(found["up_to_duplicates_of_read"], 3),
        "share_read": round(found["share_read"], 3),
        "value": round(got.value, 1),
        "latin": " ".join(
            "-" if w is None else "".join(models.LATIN[got.solution.mapping[x]] for x in w)
            for w in got.reading.sections[0][:14]
        ),
        "truth": " ".join(plain_word(made, word) for word in made.truth[0][:14]),
    }


def setting_kept(tables: sg.Tables, k: int, book: np.ndarray, setting: int) -> int:
    """The plant's setting as its table's representative among those read; read it when no stage has."""
    same = next((t for t in tables.flat[k] if (book[t] == book[setting]).all()), None)
    if same is None:
        tables.flat[k][setting] = tables.read_one(setting, tables.pages[k])
        return setting
    return same


def plain_word(made: pl.Plant, places: tuple[int, ...]) -> str:
    """A word of the plant's truth in Latin: the commonest letter of each class."""
    inverse = np.argsort(made.permutation)
    uni = models.latin().uni
    best: dict[int, int] = {}
    for k, letter in enumerate(models.LATIN):
        c = latin17.fold(letter)[0]
        if c not in best or uni[k] > uni[best[c]]:
            best[c] = k
    return "".join(models.LATIN[best[int(inverse[x])]] for x in places)


def empty_space() -> dict:
    """A space this kind of plant does not go through (README, what the cuts cost)."""
    return {
        "first_readable": None,
        "true_rank": None,
        "asked": {},
        "seconds": {},
        "screen": [],
        "best_up": 0.0,
        "lost_at": "not run",
    }


def lost_at(result: cs.Result, program: st.Program) -> str:
    """Where the true program left the cascade: its place at every stage it was ranked in."""
    base = base_name(program)
    places = []
    for stage, names in result.order.items():
        wanted = base if stage == "coverage" and result.asked.get("screen") else program.name
        places.append(f"{stage} {names.index(wanted) + 1 if wanted in names else 'out'}/{len(names)}")
    return ", ".join(places)


def space_row(result: cs.Result, made: pl.Plant, true_program: st.Program, ctx: sc.Context) -> dict:
    """
    The screen of a space against the plant: the first readable place, the true program's place (or a program of its very
    code book, which the list holds under one name), the leading rows.
    """
    rows = []
    first_readable = None
    true_rank = None
    true_print = st.fingerprint(ctx.book(true_program))
    for rank, shown in enumerate(result.shown[:SHOW]):
        same_book = st.fingerprint(ctx.book(shown.program)) == true_print
        if true_rank is None and same_book and shown.program.walk == true_program.walk:
            true_rank = rank + 1
        if shown.got is None:
            rows.append({"program": shown.program.name, "stage": shown.stage})
            continue
        back = cs.readability(shown, made, pl)
        ok = back["up_to_duplicates"] >= READABLE_UP_TO_DUPLICATES and back["exact"] >= READABLE_EXACT
        if ok and first_readable is None:
            first_readable = rank + 1
        rows.append(
            {
                "program": shown.program.name,
                "stage": shown.stage,
                "value": round(shown.value, 1),
                "up": round(back["up_to_duplicates"], 3),
                "exact": round(back["exact"], 3),
                "words": round(shown.got.read.words_read, 3),
                "of_read": round(back["up_to_duplicates_of_read"], 3),
                "latin": cs.latin_of(shown) if ok or rank < 2 else "",
            }
        )
    return {
        "first_readable": first_readable,
        "true_rank": true_rank,
        "asked": result.asked,
        "seconds": {k: round(v, 1) for k, v in result.seconds.items()},
        "screen": rows[: max(LEADING_ROWS, first_readable or 0)],
        "best_up": max((r.get("up", 0.0) for r in rows), default=0.0),
        "lost_at": lost_at(result, true_program),
    }


def any_row(ctx: sc.Context, made: pl.Plant, seed: int) -> dict:
    """`any` in its own table: by words written; its pairs-only key; whether its best reads the text."""
    coverage = rd.Coverage(ctx.universe, ctx.page)
    bounds = [
        (float(coverage.per_setting(ctx.composer.codebook(p)).max(0).sum()), k) for k, p in enumerate(_WORKER["any"])
    ]
    leading = [_WORKER["any"][k] for _, k in sorted(bounds, key=lambda r: -r[0])[:3]]
    best: dict = {"up": 0.0, "exact": 0.0, "program": None}
    for program in leading:
        book = ctx.composer.codebook(program)
        got = sg.straighten(ctx.universe, book, ctx.page, seed, **sg.QUICK)
        if got is None:
            continue
        back = pl.up_to_duplicates(got.solution.mapping, got.read, made)
        if back["up_to_duplicates"] > best["up"]:
            best = {"up": round(back["up_to_duplicates"], 3), "exact": round(back["exact"], 3), "program": program.name}
    return best


def print_case(row: dict) -> None:
    head = f"{row['label']:18s} {row['seed']:3d} {row['program']:30s}"
    if row.get("no_draw"):
        print(f"{head} no draw: {row['no_draw']}", flush=True)
        return
    c = row["ceiling"]
    names = [name for name in ("fixed", "walks", "cuts", "all") if name in row["spaces"]]
    spaces = " | ".join(
        f"{name}: first readable {row['spaces'][name]['first_readable']}, true at {row['spaces'][name]['true_rank']}"
        for name in names
    )
    other = f" | any {row['spaces']['any']['up']}/{row['spaces']['any']['exact']}" if "any" in row["spaces"] else ""
    print(
        f"{head} left {row['left']:.3f} pieces {row['pieces']} written {row['written']} | true key {c['true_up']:.3f}/{c['true_exact']:.3f} "
        f"program given {c['up']:.3f}/{c['exact']:.3f} (of the words read {c['of_read']:.3f}, read {c['share_read']:.2f}) | {spaces}{other} | {row['seconds']} s",
        flush=True,
    )
    print(f"    truth {c['truth']}\n    read  {c['latin']}", flush=True)
    for name in names:
        for k, r in enumerate(row["spaces"][name]["screen"][:LEADING_ROWS]):
            if "value" in r:
                print(
                    f"      {name} #{k + 1} {r['program']:34s} V {r['value']:9.1f} back {r['up']:.3f}/{r['exact']:.3f} words {r['words']:.2f}",
                    flush=True,
                )
        asked = row["spaces"][name]["asked"]
        print(
            f"      {name} asked {asked} seconds {row['spaces'][name]['seconds']}; true program: {row['spaces'][name]['lost_at']}",
            flush=True,
        )


def print_summary(rows: list[dict]) -> None:
    """
    Per kind of plant, on the space the plant belongs to. `screen`: what this test's cascade showed (a full reading on only
    FULL programs). `full`: the true program read in full like the real wave reads everything: readable or not, and how many
    of the shown programs have more bits than it (those shown were read less hard, so this is an estimate).
    """
    print(
        f"\nsummary, readable = up to duplicates >= {READABLE_UP_TO_DUPLICATES} and exactly >= {READABLE_EXACT}; own space of the plant:"
    )
    kinds: dict[str, list[dict]] = {}
    for row in rows:
        kinds.setdefault(row["label"], []).append(row)
    for label, group in sorted(kinds.items()):
        drawn = [r for r in group if not r.get("no_draw")]
        name = group[0].get("own") or ("walks" if label.startswith("walk") else "fixed")
        places = [r["spaces"][name]["first_readable"] for r in drawn]
        hits = sorted(p for p in places if p is not None)
        full = [full_reading(r, name) for r in drawn]
        readable = sorted(place for ok, place, _ in full if ok)
        mean_read = np.mean([r["ceiling"]["of_read"] for r in drawn]) if drawn else 0.0
        share = np.mean([r["ceiling"]["share_read"] for r in drawn]) if drawn else 0.0
        print(
            f"  {label:18s} screen {len(hits)}/{len(drawn)} places {hits} | full reading readable {len(readable)}/{len(drawn)} places {readable} | "
            f"true key readable {sum(c for _, _, c in full)}/{len(drawn)} | of words read {mean_read:.3f}, words' letters read {share:.2f} | no draw {len(group) - len(drawn)}",
            flush=True,
        )
        if name == "all":
            families = ", ".join(
                f"{family} {sorted(p for p in (r['spaces'][family]['first_readable'] for r in drawn) if p is not None)}"
                for family in ("fixed", "walks", "cuts")
            )
            print(f"  {'':18s} first readable per family: {families}", flush=True)


def full_reading(row: dict, space: str) -> tuple[bool, int, bool]:
    """Whether the true program read in full is readable, its place by bits among what is stored, the true key's readability."""
    c = row["ceiling"]
    ok = c["up"] >= READABLE_UP_TO_DUPLICATES and c["exact"] >= READABLE_EXACT
    place = 1 + sum(r.get("value", -1e12) > c["value"] + 0.5 for r in row["spaces"][space]["screen"])
    true_ok = c["true_up"] >= READABLE_UP_TO_DUPLICATES and c["true_exact"] >= READABLE_EXACT
    return ok, place, true_ok


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
