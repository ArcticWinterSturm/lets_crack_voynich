"""
The practical test of test A (short_programs_f66rcol.py) before the pool: plants in the shape of f66r's lines, written with
a setting per line, read back by the very job's code.

Question  1. The round trip: is a text written line by line (a setting per line, one key) read back by the reading by
             lines (a section of VM2 per line)? 2. A plant whose setting of a line follows the column of f66r (the beak
             12|34 v r4 aimed at the place of the line's sign + k, the quarter free) must show the true program's
             agreement above the dealt columns. 3. A plant whose settings do not follow the column (the same family of
             settings at random) must show no program above the dealt columns beyond the family-wise null.
Measure   the job's record (short_programs_f66rcol.score_program): agreement, its p; plant.up_to_duplicates of the true
          program's reading against the plant's letters; the share of lines whose chosen table is the true one.
Null      the dealt columns of f66r_column, as in the job; the screen is the true program and SCREEN false programs of
          wave 1's list (one quarter, whole items, every n-th), so the family-wise null is over the same screen.
Control   this is the control. Plants clean and with the scribe's slips (box.control.plant.scribe, ERRORS, FOREIGN).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/f66rcol_practical.py --workers 2 --results rows.jsonl > practical_run.txt
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import functools
import multiprocessing
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import practical as pr
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import f66r_column as fc
from bruteforcers.short_programs import short_programs as lamac
from bruteforcers.short_programs import short_programs_f66rcol as job

LAYOUT = "12|34"
BEAK = ("v", 4)
SCREEN = 8
ERRORS = pr.ERRORS
FOREIGN = pr.FOREIGN
TEXT_STEP = pr.TEXT_STEP
TEXT_ROOM = pr.TEXT_ROOM
DRAW_TRIES = 200
# plant.LEFT_OUT_MAX (0.2) bounds three settings a page; 32 settings, one a line, cannot keep it on every line even
# drawn at random (best 0.27 to 0.37 a line over 200 draws): the bound is on the page's mean loss instead.
LOST_MAX = 0.25
P_FOUND = 0.001
FAMILY_P = 0.05
THRESHOLD = f"""\
PASS, fixed before the first run:
  round trip   the true program on a clean plant readable (practical.py: up to duplicates >= {pr.READABLE_UP_TO_DUPLICATES}, exactly
               >= {pr.READABLE_EXACT}).
  column       the true program's p <= {P_FOUND} on a plant whose settings follow the column (clean and with slips).
  independent  on a plant whose settings do not follow it, the lowest p of the screen is no lower than a dealt column's lowest
               p in more than {1 - FAMILY_P:.0%} of the dealt columns (family_p > {FAMILY_P}).
"""
PREDICTION = """\
Round trip: as on paragraphs where the draw allows (32 settings, more gaps to lose letters in; the straightener sees ~10 words a
  setting, so fewer lines with the true table than paragraphs). Column: the true program near the maximum of agreement (29 lines,
  minus the lines that read nothing or whose table several turns share); false programs whose tables follow ring 4 may agree too.
Independent: nothing above the null."""


@dataclass(frozen=True)
class Case:
    """A plant: its label, the program written with, the draw (column or independent), its seed, slips, its k."""

    label: str
    program: str
    draw: str
    seed: int
    slips: bool = False


CASES = (
    Case("fixed column", "q1+next2+thread4+item", "column", 1),
    Case("fixed column", "q1+next2+thread4+item", "column", 2),
    Case("walk column", "next.letter+find4+item", "column", 3),
    Case("cut column", "q1+next2+thread4+unit", "column", 4),
    Case("fixed column +slips", "q1+next2+thread4+item", "column", 41, True),
    Case("fixed independent", "q1+next2+thread4+item", "independent", 5),
    Case("walk independent", "next.letter+find4+item", "independent", 6),
)


def main() -> None:
    args = parse_args()
    print(THRESHOLD)
    print(PREDICTION, flush=True)
    cases = [c for c in CASES if not args.only or any(o in case_name(c) for o in args.only.split(","))]
    screen = screen_programs()
    tasks = [(case, name) for case in cases for name in [case.program, *screen]]
    done = load_done(args.results)
    todo = [t for t in tasks if task_key(*t) not in done]
    print(f"screen: {screen}", flush=True)
    print(f"tasks {len(tasks)}, done before {len(tasks) - len(todo)}", flush=True)
    if todo:
        with multiprocessing.Pool(args.workers, maxtasksperchild=8) as pool:
            for row in pool.imap_unordered(run_task, todo):
                done[row["key"]] = row
                print(task_line(row), flush=True)
                if args.results:
                    with open(args.results, "a") as out:
                        out.write(json.dumps(row) + "\n")
    print_summary(cases, screen, done)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--results", default=None, help="jsonl of finished tasks: resumed, appended")
    p.add_argument(
        "--only",
        default="",
        help="cases whose name holds one of these, comma separated",
    )
    return p.parse_args()


def case_name(case: Case) -> str:
    return f"{case.label} s{case.seed}"


def task_key(case: Case, program: str) -> str:
    return f"{case_name(case)}|{program}"


def screen_programs() -> list[str]:
    """SCREEN false programs of wave 1 (one quarter, whole items), spread over the list ordered by cost."""
    programs = [p["name"] for p in lamac.wave_programs("quarter")]
    step = len(programs) // SCREEN
    return programs[step // 2 :: step][:SCREEN]


def load_done(path: str | None) -> dict[str, dict]:
    if not path or not Path(path).exists():
        return {}
    return {row["key"]: row for row in map(json.loads, Path(path).read_text().splitlines())}


def run_task(task: tuple[Case, str]) -> dict:
    """One program read on one plant by the job's code; the true program also against the plant's letters."""
    case, name = task
    row: dict = {
        "key": task_key(case, name),
        "case": case_name(case),
        "program": name,
        "true": name == case.program,
    }
    try:
        book, made, k = make_plant(case)
    except ValueError as e:
        return row | {"no_draw": str(e)}

    program = lamac.program_named(name)
    ctx = context(lamac.has_fixed_cuts([program, lamac.program_named(case.program)])).with_page(made.sections)
    got = job.score_program(ctx, program, ctx.composer.codebook(program), fc.lines())
    row |= {
        "k": k,
        "left": round(made.left_out / max(1, made.left_out + made.written), 3),
        "dropped": got["dropped"],
        "agreement": got["agreement"],
        "places": got["places"],
        "seconds": round(sum(got["seconds"].values())),
    }
    if row["true"] and not got["dropped"]:
        row |= round_trip(ctx, program, book, made, got)
    return row


@functools.cache
def context(fixed_cuts: bool):
    return job.context(fixed_cuts)


@functools.cache
def plain() -> list[int]:
    return pl.latin_letters(TEXT_ROOM + 3000)


def make_plant(case: Case) -> tuple[np.ndarray, pl.Plant, int | None]:
    """
    The plant of a case over f66r's lines: settings of the beak family BEAK under LAYOUT, per line by the column or at
    random, a permutation that loses at most LOST_MAX of the page's letters to gaps (mean over the lines).

    Raises:
        ValueError: No such draw in PERMUTATION_TRIES permutations.
    """
    program = lamac.program_named(case.program)
    ctx = context(lamac.has_fixed_cuts([program]))
    book = ctx.composer.codebook(program)
    text = plain()[(case.seed * TEXT_STEP) % TEXT_ROOM :]
    rng = random.Random(case.seed)
    k = rng.randrange(fc.PLACES) if case.draw == "column" else None
    settings, permutation = draw(book, text, rng, program.walk, k)
    foreign = FOREIGN if case.slips else 0.0
    sections = fc.sections()
    made = pl.write(
        ctx.universe,
        book,
        settings,
        pl.lengths_of(sections, foreign),
        text,
        case.seed,
        ERRORS if case.slips else 0.0,
        foreign,
        pl.UnitsOfPage.of(sections),
        permutation,
        program.walk,
        fc.section_lines(),
    )
    return book, made, k


def draw(
    book: np.ndarray,
    text: list[int],
    rng: random.Random,
    walk: st.Walk | None,
    k: int | None,
) -> tuple[list[int], np.ndarray]:
    """
    Per line a setting of the family that writes something: k given, the one aimed at the line's sign + k in a quarter
    drawn (a line with no sign of the row: any); k None, any. Then the permutation as plant.favourable_draw lays it: the
    rarest Latin classes on the places the lines' settings lose most often, the rest at random. Settings and column are
    drawn the same way in both branches, so the independent plant is the column plant's null. The draw with the least
    loss of DRAW_TRIES (mean over the lines), at most LOST_MAX.

    Raises:
        ValueError: The best draw still loses more than LOST_MAX.
    """
    family = beak_family()
    alive = {place: s for place, s in family.items() if (book[s] >= 0).any()}
    shares = np.bincount(text[: pl.PAGE_LETTERS], minlength=pl.ALPHABET) / pl.PAGE_LETTERS
    classes = np.argsort(shares, kind="stable")
    damaged = {s: sorted(pl.damaged_places(book, s, walk)) for s in alive.values()}
    least = {place: least_damaged(damaged, alive, place) for place in range(fc.PLACES)}
    anywhere = sorted(s for options in least.values() for s in options)
    best: tuple[float, list[int], np.ndarray] | None = None
    for _ in range(DRAW_TRIES):
        settings = []
        for line in fc.lines():
            if k is None or line.place is None:
                settings.append(rng.choice(anywhere))
                continue
            here = least[(line.place + k) % fc.PLACES]
            if not here:
                break
            settings.append(rng.choice(here))
        if len(settings) != len(fc.lines()):
            continue
        permutation = laid_on_losses(damaged, settings, classes, rng)
        by_place = shares[np.argsort(permutation)]
        lost = float(np.mean([pl.lost_share(book, s, by_place, walk) for s in settings]))
        if best is None or lost < best[0]:
            best = (lost, settings, permutation)
    if best is None or best[0] > LOST_MAX:
        lost = None if best is None else round(best[0], 3)
        raise ValueError(f"no draw in {DRAW_TRIES} loses at most {LOST_MAX} of the page (best {lost})")
    return best[1], best[2]


def least_damaged(damaged: dict[int, list[int]], alive: dict[int, int], place: int) -> list[int]:
    """Of the four settings aimed at a place of the row (one a quarter), those that damage the fewest places."""
    here = [alive[q * fc.PLACES + place] for q in range(st.QUARTERS) if q * fc.PLACES + place in alive]
    if not here:
        return []
    fewest = min(len(damaged[s]) for s in here)
    return [s for s in here if len(damaged[s]) == fewest]


def laid_on_losses(
    damaged: dict[int, list[int]],
    settings: list[int],
    classes: np.ndarray,
    rng: random.Random,
) -> np.ndarray:
    """
    The permutation class -> place: classes from the rarest on the places from the most often lost or shared
    (plant.damaged_places per setting).
    """
    lost = np.zeros(pl.ALPHABET)
    for setting in settings:
        lost[damaged[setting]] += 1
    jitter = np.array([rng.random() for _ in range(pl.ALPHABET)])
    places = np.lexsort((jitter, -lost))
    permutation = np.zeros(pl.ALPHABET, dtype=np.int64)
    permutation[classes] = places
    return permutation


@functools.cache
def beak_family() -> dict[int, int]:
    """Place of ring 2 (0..67) -> the setting of LAYOUT whose beak BEAK aims at it."""
    return {
        s.target: index
        for index, s in enumerate(st.settings())
        if s.layout == LAYOUT and s.anchor is not None and (s.anchor.text, s.anchor.ring) == BEAK
    }


def round_trip(ctx, program: st.Program, book: np.ndarray, made: pl.Plant, got: dict) -> dict:
    """The true program's reading against the plant: letters back up to duplicates, lines on the true table."""
    reader = ctx.reader(program)
    read = sg.read_under(
        ctx.universe,
        book,
        ctx.page,
        np.asarray(got["mapping"]),
        got["text"]["settings"],
        sg.models.latin(),
        ctx.ties,
        reader,
    )
    back = pl.up_to_duplicates(np.asarray(got["mapping"]), read, made, book)
    chosen = got["text"]["settings"]
    same = sum(s >= 0 and bool((book[s] == book[t]).all()) for s, t in zip(chosen, made.settings))
    return {
        "up": round(back["up_to_duplicates"], 3),
        "exact": round(back["exact"], 3),
        "true_table": round(same / len(chosen), 3),
        "readable": back["up_to_duplicates"] >= pr.READABLE_UP_TO_DUPLICATES and back["exact"] >= pr.READABLE_EXACT,
    }


def task_line(row: dict) -> str:
    if "no_draw" in row:
        return f"{row['case']:28s} {row['program']:40s} NO DRAW {row['no_draw']}"
    if row["dropped"]:
        return f"{row['case']:28s} {row['program']:40s} DROPPED {row['dropped']} {row['seconds']}s"
    a = row["agreement"]
    text = f"{row['case']:28s} {row['program']:40s} read {a['read']:2d} agree {a['best']:2d} k {a['k']:2d} (plant k {row['k']}) p {a['p']:.4f}"
    if row["true"]:
        text += f" | up {row['up']} exact {row['exact']} true table {row['true_table']}"
    return text + f" {row['seconds']}s"


def print_summary(cases: list[Case], screen: list[str], done: dict[str, dict]) -> None:
    lines = fc.lines()
    print()
    print(
        "case | true program: readable, p, agreement k (plant k) | screen: lowest p of a false program | family_p | PASS"
    )
    for case in cases:
        rows = [done.get(task_key(case, name)) for name in [case.program, *screen]]
        if any(r is None for r in rows):
            print(f"{case_name(case)}: unfinished")
            continue
        true = rows[0]
        if "no_draw" in true:
            print(f"{case_name(case)}: no draw ({true['no_draw']})")
            continue
        read = [r for r in rows if not r.get("dropped") and "no_draw" not in r]
        measured = [fc.measure(r["places"], lines) for r in read]
        lowest = min(a.p for a in measured)
        null_lowest = np.stack([fc.null_p_values(a.null_best) for a in measured]).min(0)
        family_p = float((null_lowest <= lowest).mean())
        false = [a.p for r, a in zip(read, measured) if not r["true"]]
        p_true = true["agreement"]["p"] if true.get("agreement") else None
        if case.draw == "column":
            passed = p_true is not None and p_true <= P_FOUND
        else:
            passed = family_p > FAMILY_P
        if not case.slips:
            passed = passed and bool(true.get("readable"))
        a = true.get("agreement") or {}
        print(
            f"{case_name(case):28s} | {true.get('readable')} up {true.get('up')} exact {true.get('exact')} true table"
            f" {true.get('true_table')}, p {p_true} agree {a.get('best')} k {a.get('k')} ({true['k']}) |"
            f" {min(false) if false else None} | {family_p:.3f} | {'PASS' if passed else 'FAIL'}"
        )


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
