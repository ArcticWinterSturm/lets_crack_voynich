"""
Is the bare E of 0.60 to 0.62 that the members with no turn read off the manuscript a reading, or what the search
and the solver make of any text of that shape? Judged by two nulls that see a cipher word by word.

Question  The families untwist_sweep and untwist_tongues judge a member by the battery against the null `words` (the
          words of a line in another order). That null is blind to a cipher with no state, where a word of the
          plain text is a word of the cipher (data/results/2026-11-24_battery_limits). The members with no turn
          (`cut:... none`) are exactly such ciphers and hold the highest bare E of the manuscript in both families
          (0.59 to 0.62; planted Latin that comes back 0.74). Reading, or a trap of short symbols?
Path      a text is lines of words of symbols (a cut of reader_sweep: a word is a first and a second symbol, some
          words two of each). untwist.searched (Latin, triples, the family's STARTS starts) lays every symbol on a
          row of 17; the rows of the text go to the battery's solver (decrypt.solve, one key, the whole text one
          section) and to its tests C, d2, E. The same path for the text and for every null draw: the null is
          drawn on the symbols, before the search, so a draw is fitted to Latin as hard as the text is.
Nulls     box.battery.decrypt, both DRAWS times: `inside` (Reading.shuffled_inside: the symbols of every word in a
          new order) and `chain` (Reading.drawn_by_pairs: every symbol drawn by the one before it, inside a word
          and over a space apart; the words' lengths kept).
Measure   bare C (Latin bits a letter after the solver), d2, E_covered, E_bits, and `long`: the share of letters
          inside Latin forms of LONG letters and more (E counts forms of 3; short forms are what a text of any
          kind is split into). z of each against either null (decrypt.z_against). Read = C and E both z >=
          LEAST_Z against both nulls (round_trip.planted_holds, the lower of the two nulls).
Texts     manuscript  a member's text as the family read it (untwist_sweep.written)
          planted     the family's planted Latin of the member (untwist.planted: held-out Latin on the row in a
                      secret order, in the shape of the manuscript, running across the words; no filler, no
                      scribe's errors)
          wordwise    held-out Latin word by word with no state: a word of the cipher is a Latin word, a letter
                      one of its homophones (as many symbols as the member has), lines as long as the member's
          noise       the member's symbols in a random order over the whole text
          chain       a draw of `chain` from the member's text, taken as a text
Predicted (written before the run) planted and wordwise: read over both nulls. noise: not read. chain: not read
          over `chain` (it is a draw of it); it may stand over `inside` (its pairs have an order inside a word),
          which is why read asks for both nulls. manuscript (the agent's guess): over `inside`, not over `chain`.
Limits    `limits`: the texts of meze_battery_limits.py (prose, noise, hungarian, syll200) on its substitution
          path (no search: a plain word is a word of places) through decrypt.measure with either new null.
Spread    `spread`: the highest members with no turn of the checkpoints of both families and three at the median,
          their kept rows through the solver with SOLVER_SEEDS seeds: how far the bare E moves by the solver alone.
Fitted    `fitted`: the other order, for the noise: searched first, then decrypt.measure with the nulls drawn on
          the places the search found. (The agent expected noise to stand over such nulls; it does not.)
Units     `--set units` (data/results/2026-11-24_wordwise_units): the same path with a word cut into the units of
          the canon, as many symbols a word as a Latin word has letters. Is the manuscript a cipher with no state,
          word by word? Texts `units:<axis>`, the eight pages the families read (box.sources, his reading where
          there is one):
            canon    the units of the canon as they are (ch, sh signs of the wheel, a bench with its tall sign one
                     unit, a word of the family of `a` one unit)
            bench    the same with a bench read as e + sign + e (sources.BENCH_BEFORE_9NOV, the order ete)
            ljoint   canon with every word cut after a unit ending in l where the pair of signs is in no item of
                     the wheel (the joints of workbench/b0/2026-11-24_zdi/l_joints.py: such a word is two words
                     written without a space)
            nofirst  canon without the first line of every paragraph
            zl2      canon on hand 2 of the ZL transliteration (a repeat on another text)
          The search lays every kind of symbol on one of 17 rows: more kinds than 17 share rows (homophones),
          exactly as in untwist; `plan` prints the kinds of every axis.
          Controls: wordwise (Latin words of their own lengths on the lines of the manuscript: the lengths of the
          manuscript's words cannot be kept, a Latin word is as long as it is; the agent's choice), chopped (the
          same Latin run together and cut into the manuscript's words: Latin across the words), neighbour (Latin
          word by word, a letter with 2 or 3 homophones, which one is said by the letter before it in the word,
          the first of a word always its first: more kinds of symbol than 17 with no state over a space), noise,
          chain. A candidate: read (C and E z >= LEAST_Z against both nulls), C and E above every draw of both
          nulls, and the share of letters in forms of LONG + 2 letters and more above every draw of `chain`.
Assumed   by the agent: the triples search for the cuts of both families (untwist_sweep scored by pairs and its
          planted Latin did not come back for these cuts); the whole text one section for the solver (the
          families: a line a section; the solver loops over sections and a line a section costs fifty times
          more); which members (two of the highest, one at the median: a text and its 40 draws cost 13 minutes of a core); the
          homophones of wordwise; DRAWS.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py plan > results/2026-11-24_wordwise_null/wordwise_null_plan.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py run --part 0 --parts 2 --out results/2026-11-24_wordwise_null/wordwise_null_part0.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py limits --texts-from ../workbench/b0/2026-11-24_meze/meze_battery_limits.py --out results/2026-11-24_wordwise_null/wordwise_null_limits.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py spread checkpoints/untwist_tongues_*.json checkpoints/untwist_sweep_*.json --out results/2026-11-24_wordwise_null/wordwise_null_spread.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py fitted --out results/2026-11-24_wordwise_null/wordwise_null_fitted.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py starts --set units >> results/2026-11-24_wordwise_units/wordwise_units_plan.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py run --set units --starts 20 --without zl2 --part 0 --parts 2 --out results/2026-11-24_wordwise_units/wordwise_units_part0.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py table results/2026-11-24_wordwise_null/*.jsonl > results/2026-11-24_wordwise_null/wordwise_null_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import argparse
import functools
import statistics
import collections
import importlib.util
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import sources
from box.battery import decrypt
from analysis.kolo import joints
from box.control import streams
from analysis.slovo import untwist
from analysis.slovo import reader_sweep
from analysis.slovo import state_more as more
from analysis.slovo import state_sweep as sweep
from analysis.slovo import untwist_sweep as first
from analysis.slovo import move_reader as one_disc
from analysis.kolo import dial_quarters as quarters

SEED = 20261124
JOB = "wordwise_null"
NO_TURN = "none"
TOP = ("cut:Pbt|Beaidy", "cut:tBea|idcy")
MEDIAN = ("cut:PbtB|eicy",)
PLANTED_ON = TOP[:1]
CONTROLS_ON = TOP[0]
NEW_NULLS = ("inside", "chain")
TESTS = ("C_latin", "d2", "E_covered", "E_bits", "long")
READ_BY = ("C_latin", "E_covered")
LIMIT_TEXTS = ("prose", "noise", "hungarian", "syll200")
DRAWS = 20
LEAST_Z = 5.0
LONG = 4
BACK = 0.9
PLANT_TRIES = 3
SOLVER_SEEDS = 5
SPREAD_TOP = 6
SPREAD_MEDIAN = 3
SHOWN = 300
F66R = "f66r"
F66R_SHOWN = (50, 51, 54, 55)
LATIN = untwist.language_of("latin", triples=True)
SETS = ("members", "units")
UNITS = "units:"
UNIT_AXES = ("canon", "bench", "ljoint", "nofirst", "zl2")
UNITS_CONTROLS_ON = UNITS + "canon"
ZL_HAND = "2"
JOINTS_FROM = Path(__file__).resolve().parents[1] / "2026-11-24_zdi"
NEIGHBOUR_MOST = 3
NEIGHBOUR_LEAST = 2
NEIGHBOUR_RICH = 8
START_TRIALS = (4, 8, 20)
starts = untwist.STARTS

Lines = list[list[tuple[int, ...]]]


def main() -> None:
    global starts
    args = parse_args()
    starts = getattr(args, "starts", starts)
    if args.command == "plan":
        print(describe_plan() if args.set == "members" else describe_units_plan())
    elif args.command == "starts":
        print(describe_starts())
    elif args.command == "run":
        run_tasks(args)
    elif args.command == "limits":
        run_limits(args)
    elif args.command == "spread":
        run_spread(args)
    elif args.command == "fitted":
        run_fitted(args)
    else:
        print(describe_table([Path(name) for name in args.files]))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    plan = commands.add_parser("plan", help="the tasks and what is predicted of them, before anything is run")
    plan.add_argument("--set", choices=SETS, default=SETS[0])
    trials = commands.add_parser("starts", help="how many starts of the search the Latin controls of a set need")
    trials.add_argument("--set", choices=SETS[1:], default=SETS[1])
    runner = commands.add_parser(
        "run", help="the tasks of a part: a text and its null draws through the search and the solver"
    )
    runner.add_argument("--set", choices=SETS, default=SETS[0])
    runner.add_argument("--starts", type=int, default=untwist.STARTS)
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--seed", type=int, default=SEED)
    runner.add_argument("--draws", type=int, default=DRAWS)
    runner.add_argument("--only", help="only the tasks whose label holds this")
    runner.add_argument("--without", help="not the tasks whose label holds this")
    runner.add_argument("--out", required=True)
    limits = commands.add_parser(
        "limits", help="the texts of meze_battery_limits.py on its substitution path under the new nulls"
    )
    limits.add_argument("--texts-from", required=True, help="the path of meze_battery_limits.py")
    limits.add_argument("--texts", default=",".join(LIMIT_TEXTS))
    limits.add_argument("--draws", type=int, default=DRAWS)
    limits.add_argument("--out", required=True)
    spread = commands.add_parser(
        "spread", help="the highest members with no turn of the checkpoints: bare E over seeds of the solver"
    )
    spread.add_argument("files", nargs="+")
    spread.add_argument("--out", required=True)
    fitted = commands.add_parser(
        "fitted", help="noise after the search, judged by nulls drawn on the places the search found"
    )
    fitted.add_argument("--draws", type=int, default=DRAWS)
    fitted.add_argument("--out", required=True)
    table = commands.add_parser("table", help="the table of the finished records")
    table.add_argument("files", nargs="+")
    return parser.parse_args()


def describe_plan() -> str:
    out = [
        f"{JOB}: seed {SEED}, {DRAWS} draws a null, nulls {', '.join(NEW_NULLS)}; read = z >= {LEAST_Z} of {' and '.join(READ_BY)} against both"
    ]
    out += [f"  task {task.label}" for task in tasks()]
    out.append("predicted before the run:")
    out.append("  planted (the family's planted Latin, across the words): read over both nulls, bare E about 0.74")
    out.append("  wordwise (Latin word by word, no state): read over both nulls")
    out.append("  noise (the member's symbols in a random order): not read")
    out.append("  chain (a draw of the null `chain` as a text): not read over `chain`; it may stand over `inside`")
    out.append("  manuscript (the agent's guess): over `inside`, not over `chain`: not read")
    out.append("  limits: prose read under both new nulls, noise not; hungarian and syll200 written down as they come")
    return "\n".join(out)


def describe_units_plan() -> str:
    out = [
        f"{JOB} units: seed {SEED}, {DRAWS} draws a null, nulls {', '.join(NEW_NULLS)}; read = z >= {LEAST_Z} of {' and '.join(READ_BY)} against both;"
        f" a candidate = read, C and E above every draw of both nulls, letters in forms of {LONG + 2} and more above every draw of `chain`"
    ]
    out.append(
        f"the search lays every kind of symbol on one of {decrypt.NP} rows; kinds that share a row are homophones of its letter"
    )
    for axis in UNIT_AXES:
        words, _ = unit_words(axis)
        seen = collections.Counter(unit for line in words for word in line for unit in word)
        sizes = collections.Counter(len(word) for line in words for word in line)
        out.append(
            f"  {UNITS}{axis}: {len(words)} lines, {sum(len(line) for line in words)} words, {sum(seen.values())} symbols of {len(seen)} kinds"
            f" ({sum(times >= 20 for times in seen.values())} in 20 places and more); symbols a word: "
            + " ".join(f"{size}:{times}" for size, times in sorted(sizes.items()))
        )
        out.append("      " + " ".join(f"{unit}:{times}" for unit, times in seen.most_common()))
    out += [f"  task {task.label}" for task in unit_tasks()]
    out.append("predicted before the run:")
    out.append(
        "  wordwise (Latin word by word, its own word lengths, lines as long as the manuscript's): read over both nulls"
    )
    out.append("  chopped (the same Latin cut into the manuscript's words, across the words): read over both nulls")
    out.append(
        "  neighbour (Latin word by word, 2 or 3 homophones a letter by the letter before): read over both nulls if the path bears more kinds than 17; if its letters do not come back, that is a limit of the path"
    )
    out.append("  noise: not read. chain: not read over `chain`")
    out.append(
        "  manuscript, every axis (the agent's guess): above `inside` (a word has an inner order), not above `chain`: not read, no candidate"
    )
    return "\n".join(out)


def describe_starts() -> str:
    """The Latin controls of the units through the search alone, START_TRIALS starts, two seeds: the letters given back and the seconds."""
    out = [
        "how many starts of the search the Latin controls need (letters given back, seconds), before the manuscript is touched:"
    ]
    for kind in ("wordwise", "neighbour", "chopped"):
        task = Task(kind, UNITS_CONTROLS_ON)
        lines, count, truth = text_of(task, SEED)
        text = stream_of(lines)
        for trial in START_TRIALS:
            for seed in (0, 1):
                started = time.time()
                found = untwist.searched(
                    text, count, streams.np_rng(SEED, JOB, "starts", kind, trial, seed), trial, LATIN
                )
                back = float((found.letters[found.places(text)] == truth).mean())
                out.append(
                    f"  {task.label} ({count} kinds, {len(text.symbols)} symbols): {trial} starts, seed {seed}: back {back:.3f}, {time.time() - started:.0f} s"
                )
    return "\n".join(out)


def run_tasks(args: argparse.Namespace) -> None:
    mine = (tasks() if args.set == "members" else unit_tasks())[args.part :: args.parts]
    if args.only:
        mine = [task for task in mine if args.only in task.label]
    if args.without:
        mine = [task for task in mine if args.without not in task.label]
    path = Path(args.out)
    done = finished(path)
    print(sources.banner(*[sources.page(name) for name in reader_sweep.PAGES]), file=sys.stderr)
    print(
        f"{JOB} {args.set}: {starts} starts of the search, seed {args.seed}, {args.draws} draws a null", file=sys.stderr
    )
    for task in mine:
        if task.label in done:
            continue

        started = time.time()
        record = judged(task, args.seed, args.draws)
        record["seconds"] = round(time.time() - started)
        append(path, record)
        print(
            f"{task.label}: read {record['read']}, lower z {record['lower_z']}, {record['seconds']} s",
            file=sys.stderr,
            flush=True,
        )


def tasks() -> list[Task]:
    """The tasks in the order they are dealt to the parts (the controls first, the members between them)."""
    members = [Task("manuscript", cut) for cut in TOP + MEDIAN]
    planted = [Task("planted", cut) for cut in PLANTED_ON]
    controls = [Task(kind, CONTROLS_ON) for kind in ("wordwise", "noise", "chain")]
    return [
        members[0],
        planted[0],
        controls[0],
        members[1],
        controls[1],
        members[2],
        controls[2],
    ]


def unit_tasks() -> list[Task]:
    """The tasks of the units: the controls to one part, the axes of the manuscript to the other; hand 2 of ZL last (`--only zl2`)."""
    controls = [Task(kind, UNITS_CONTROLS_ON) for kind in ("wordwise", "neighbour", "chopped", "noise", "chain")]
    axes = [Task("manuscript", UNITS + axis) for axis in ("canon", "ljoint", "bench", "nofirst")]
    out = [task for pair in zip(controls, axes) for task in pair] + [controls[-1]]
    return [*out, Task("manuscript", UNITS + UNIT_AXES[-1])]


def judged(task: Task, seed: int, draws: int) -> dict:
    """A text and its null draws on the path (module, Path): the tests of each, z against either null, read or not."""
    lines, count, truth = text_of(task, seed)
    own, tries = None, 0
    while own is None or (truth is not None and own.tests["back"] < BACK and tries < PLANT_TRIES):
        own = read_on_the_path(lines, count, streams.np_rng(seed, JOB, "search", task.label, tries), 0, truth)
        tries += 1

    nulls: dict[str, list[dict]] = {}
    for kind in NEW_NULLS:
        dice = streams.np_rng(seed, JOB, "null", kind, task.label)
        nulls[kind] = []
        for draw in range(draws):
            drawn = decrypt.Reading(lines).null(kind, dice).sections
            rng = streams.np_rng(seed, JOB, "search", task.label, kind, draw)
            nulls[kind].append(read_on_the_path(drawn, count, rng, 1 + draw).tests)

    z = {
        kind: {
            name: rounded(decrypt.z_against(own.tests[name], np.array([one[name] for one in rows]))) for name in TESTS
        }
        for kind, rows in nulls.items()
    }
    lower = min(
        (z[kind][name] for kind in NEW_NULLS for name in READ_BY), key=lambda value: -np.inf if value is None else value
    )
    longest = str(LONG + 2)
    above_all = all(
        own.tests[name] > one[name] for kind in NEW_NULLS for one in nulls[kind] for name in READ_BY
    ) and all(own.tests["by_length"][longest] > one["by_length"][longest] for one in nulls["chain"])
    return {
        "record": "task",
        "label": task.label,
        "seed": seed,
        "symbols": sum(len(word) for line in lines for word in line),
        "kinds": count,
        "searches": tries,
        "text": own.tests,
        "nulls": nulls,
        "z": z,
        "lower_z": lower,
        "read": bool(lower is not None and lower >= LEAST_Z),
        "starts": starts,
        "above_all": above_all,
        "candidate": bool(lower is not None and lower >= LEAST_Z and above_all),
        "latin": " / ".join(own.latin)[:SHOWN],
        "split": own.split[:SHOWN],
        "key": own.key,
        "rows_shown": named_rows(own.latin, task.cut) if task.kind == "manuscript" else {},
    }


def read_on_the_path(
    lines: Lines, count: int, rng: np.random.Generator, solver_seed: int, truth: np.ndarray | None = None
) -> Read:
    """A text through the search and the solver (module, Path, Measure); truth: its plain letters, for `back`."""
    text = stream_of(lines)
    found = untwist.searched(text, count, rng, starts, LATIN)
    places = iter(found.places(text).tolist())
    reading = decrypt.Reading([[tuple(next(places) for _ in word) for line in lines for word in line]])
    solution = decrypt.solve(reading, seed=solver_seed, shifts=False)
    split = decrypt.segment(solution, reading)
    forms = decrypt.form_bits()
    by_length: collections.Counter = collections.Counter()
    for form in split.words[0]:
        by_length[min(len(form), LONG + 2) if form in forms else 1] += len(form)
    letters = reading.letters()
    tests = {
        "score": round(found.score / len(text.symbols), 4),
        "C_latin": round(solution.per_letter, 4),
        "d2": round(decrypt.d2_alphagrams(reading, solution), 4),
        "E_covered": round(split.covered, 4),
        "E_bits": round(split.bits_per_letter, 4),
        "long": round(sum(n for size, n in by_length.items() if size >= LONG) / letters, 4),
        "by_length": {str(size): round(by_length[size] / letters, 4) for size in range(1, LONG + 3)},
    }
    if truth is not None:
        tests["back"] = round(float((found.letters[found.places(text)] == truth).mean()), 4)

    words = iter(solution.text(reading)[0])
    by_line = [" ".join(next(words) for _ in line) for line in lines]
    return Read(tests, by_line, " ".join(split.words[0]), solution.table())


def stream_of(lines: Lines) -> untwist.Text:
    """Lines of words of symbols as the search takes a text with no turn: the symbols in a row, where a line starts."""
    symbols = np.array([symbol for line in lines for word in line for symbol in word], dtype=np.int64)
    starts = np.zeros(len(symbols), dtype=bool)
    starts[np.cumsum([0] + [sum(len(word) for word in line) for line in lines[:-1]])] = True
    return untwist.Text(symbols, np.zeros(len(symbols), dtype=np.int64), starts)


def text_of(task: Task, seed: int) -> tuple[Lines, int, np.ndarray | None]:
    """The lines of a task's text (module, Texts), how many kinds of symbol the search is given, the plain letters where there are any."""
    lines, kinds, text = member(task.cut)
    count = len(kinds)
    rng = streams.np_rng(seed, JOB, "text", task.label)
    if task.kind == "manuscript":
        return lines, count, None
    if task.kind == "planted":
        plant, letters, _ = untwist.planted(text, kinds, rng, untwist.letters_of("latin", len(text.symbols)))
        return in_the_shape(plant.symbols.tolist(), lines), count, letters
    if task.kind == "wordwise":
        return latin_word_by_word(lines, count, rng)
    if task.kind == "chopped":
        _, _, letters = latin_word_by_word(lines, count, streams.np_rng(seed, JOB, "text", f"wordwise {task.cut}"))
        letters = letters[: len(text.symbols)]
        offsets, counts = homophones_of(count)
        return in_the_shape([int(offsets[x] + rng.integers(counts[x])) for x in letters], lines), count, letters
    if task.kind == "neighbour":
        return latin_by_the_neighbour(lines)
    if task.kind == "noise":
        return in_the_shape(rng.permutation(text.symbols).tolist(), lines), count, None
    return decrypt.Reading(lines).drawn_by_pairs(rng).sections, count, None


@functools.cache
def member(cut: str) -> tuple[Lines, np.ndarray, untwist.Text]:
    """
    The manuscript under a cut with no turn as the families read it: its lines, the kind of every symbol, the text.

    Raises:
        ValueError: stream_of() does not give the text the families search.
    """
    if cut.startswith(UNITS):
        words, _ = unit_words(cut.removeprefix(UNITS))
        number = {
            unit: at for at, unit in enumerate(sorted({unit for line in words for word in line for unit in word}))
        }
        lines = [[tuple(number[unit] for unit in word) for word in line] for line in words]
        return lines, np.zeros(len(number), dtype=np.int64), stream_of(lines)

    words = first.written(cut)
    lines, kinds = sweep.numbered(words)
    lines = [[tuple(int(symbol) for symbol in word) for word in line] for line in lines]
    text = untwist.Text.of(lines, more.turns_of(words, NO_TURN))
    mine = stream_of(lines)
    if not (
        np.array_equal(mine.symbols, text.symbols) and np.array_equal(mine.starts, text.starts) and not text.turns.any()
    ):
        raise ValueError(f"{cut}: the text built here is not the text the families search")
    return lines, kinds, text


def named_rows(by_line: list[str], cut: str) -> dict[str, str]:
    return {name: by_line[at] for at, name in rows_of_f66r(cut).items()}


@functools.cache
def rows_of_f66r(cut: str) -> dict[int, str]:
    """
    Which rows of a member are the lines F66R_SHOWN of f66r: reader_sweep.parsed's walk again with the names of the
    lines kept (a word that is not cut into units ends a row, so a line may be more rows than one).

    Raises:
        ValueError: The walk does not give the rows the families read.
    """
    wanted = [f"{F66R}.{line}" for line in F66R_SHOWN]
    if cut.startswith(UNITS):
        return {at: name for at, name in enumerate(unit_words(cut.removeprefix(UNITS))[1]) if name in wanted}

    scheme = {one.key: one for one in reader_sweep.schemes()}[cut.removeprefix(first.SCHEME_OF_THE_SWEEP)]
    text = reader_sweep.Text.of(reader_sweep.PAGES, benches=True)
    rows: list[list[tuple]] = []
    names: list[str] = []
    for name, line in zip(text.names, text.lines):
        row: list[tuple] = []
        for token in [*line, None]:
            units = [] if token is None else units_of_token(text, token)
            if units:
                row.append(tuple(symbol for unit in min(units, key=len) for symbol in scheme.symbols_of(unit)))
                continue

            if sum(len(word) for word in row) >= reader_sweep.SHORTEST:
                rows.append(row)
                names.append(name)
            row = []
    if rows != reader_sweep.written(scheme)[0]:
        raise ValueError(f"{cut}: the rows named here are not the rows the families read")

    return {at: name for at, name in enumerate(names) if name in wanted}


@functools.cache
def unit_words(axis: str) -> tuple[list[list[tuple[str, ...]]], list[str]]:
    """
    The text of an axis of the units (module, Units): its lines as words of units, and the locus of every line.

    Raises:
        ValueError: An axis that is none of UNIT_AXES.
    """
    if axis not in UNIT_AXES:
        raise ValueError(f"an axis of the units is one of {UNIT_AXES}, not {axis!r}")

    alphabet = sources.BENCH_BEFORE_9NOV if axis == "bench" else sources.CANON
    if axis == "zl2":
        pages = list(sources.pages(reading="zl", hands=ZL_HAND))
    else:
        pages = [page for name in reader_sweep.PAGES for page in sources.page(name, alphabet=alphabet)]
    out, names = [], []
    for page in pages:
        for paragraph in page.paragraphs:
            for at, line in enumerate(paragraph):
                if not line or (axis == "nofirst" and at == 0):
                    continue

                words = [units_of_word(word) for word in line]
                if axis == "ljoint":
                    words = [piece for word in words for piece in cut_after_l(word)]
                words = [word for word in words if word]
                if words:
                    out.append(words)
                    names.append(line[0].locus)
    return out, names


def units_of_word(word: sources.Word) -> tuple[str, ...]:
    """A word in the units of its alphabet: a unit with one reading as it is, a bench with three orders as e, its sign, e."""
    out: list[str] = []
    for readings in word.units:
        out += readings[0] if len(readings) == 1 else next(one for one in readings if one[0] == one[-1] == "e")
    return tuple(out)


def cut_after_l(word: tuple[str, ...]) -> list[tuple[str, ...]]:
    """A word cut at its joints after l (module, Units: ljoint)."""
    pieces, piece = [], []
    for unit, after in zip(word, [*word[1:], None]):
        piece.append(unit)
        if (
            after is not None
            and joints.signs_of(unit)[-1] == "l"
            and ("l", bare_first_sign(after)) not in pairs_inside_items()
        ):
            pieces.append(tuple(piece))
            piece = []
    return [*pieces, tuple(piece)]


def bare_first_sign(unit: str) -> str:
    first_sign = joints.signs_of(unit)[0]
    return joints.BENCHED.get(first_sign, first_sign)


@functools.cache
def pairs_inside_items() -> frozenset:
    """The pairs of neighbouring signs inside the items of the wheel, as joint_spaces.py of JOINTS_FROM takes them."""
    sys.path.insert(0, str(JOINTS_FROM))
    import joint_spaces

    return joint_spaces.item_pairs(joint_spaces.wheel_items())


def units_of_token(text: reader_sweep.Text, token: int) -> list:
    """The ways a word of the text is cut into units, as reader_sweep.parsed takes them (none: the word ends its row)."""
    spelling = text.types[text.type_of[token]]
    return [one for one in map(one_disc.units_of, quarters.unbenched(spelling, one_disc.BENCH)) if one]


def in_the_shape(symbols: list[int], lines: Lines) -> Lines:
    """Symbols in a row cut into the words and lines of `lines`."""
    row = iter(symbols)
    return [[tuple(int(next(row)) for _ in word) for word in line] for line in lines]


def latin_word_by_word(lines: Lines, count: int, rng: np.random.Generator) -> tuple[Lines, int, np.ndarray]:
    """
    Held-out Latin word by word (module, Texts: wordwise): every line takes Latin words until it holds the symbols
    the member's line holds, a letter is one of its homophones (homophones_of) drawn evenly.
    """
    sizes = [sum(len(word) for word in line) for line in lines]
    offsets, counts = homophones_of(count)
    words = iter(decrypt.latin_words(sum(sizes) + 20 * len(sizes), skip=untwist.PLANT_SKIPPED))
    out, truth = [], []
    for size in sizes:
        line: list[tuple[int, ...]] = []
        held = 0
        while held < size:
            word = next(words)
            line.append(tuple(int(offsets[letter] + rng.integers(counts[letter])) for letter in word))
            truth += word
            held += len(word)
        out.append(line)
    return out, int(counts.sum()), np.array(truth)


def homophones_of(count: int) -> tuple[np.ndarray, np.ndarray]:
    """`count` kinds of symbol dealt to the 17 letters: count // 17 each, the rest one more to the commonest letters of Latin. Per letter its first symbol and how many it has."""
    counts = np.full(decrypt.NP, count // decrypt.NP, dtype=np.int64)
    counts[np.argsort(-LATIN.uni, kind="stable")[: count % decrypt.NP]] += 1
    return np.concatenate([[0], np.cumsum(counts)[:-1]]), counts


def latin_by_the_neighbour(lines: Lines) -> tuple[Lines, int, np.ndarray]:
    """
    Held-out Latin word by word (module, Units: neighbour): the NEIGHBOUR_RICH commonest letters have
    NEIGHBOUR_MOST homophones, the others NEIGHBOUR_LEAST; which one is written is the letter before it in the
    word modulo how many it has, the first letter of a word always its first homophone.
    """
    sizes = [sum(len(word) for word in line) for line in lines]
    counts = np.full(decrypt.NP, NEIGHBOUR_LEAST, dtype=np.int64)
    counts[np.argsort(-LATIN.uni, kind="stable")[:NEIGHBOUR_RICH]] = NEIGHBOUR_MOST
    offsets = np.concatenate([[0], np.cumsum(counts)[:-1]])
    words = iter(decrypt.latin_words(sum(sizes) + 20 * len(sizes), skip=untwist.PLANT_SKIPPED))
    out, truth = [], []
    for size in sizes:
        line: list[tuple[int, ...]] = []
        held = 0
        while held < size:
            word = next(words)
            line.append(
                tuple(int(offsets[letter] + before % counts[letter]) for before, letter in zip((0, *word), word))
            )
            truth += word
            held += len(word)
        out.append(line)
    return out, int(counts.sum()), np.array(truth)


def run_limits(args: argparse.Namespace) -> None:
    """The texts of meze_battery_limits.py on its substitution path, the whole text one section, under either new null."""
    spec = importlib.util.spec_from_file_location("meze_battery_limits", args.texts_from)
    limits = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(limits)
    path = Path(args.out)
    done = finished(path)
    for name in args.texts.split(","):
        if f"limit {name}" in done:
            continue

        started = time.time()
        plain = limits.plain_text(name)
        table = limits.code_table(name, plain)
        placed = [limits.placed(word, table) for word in plain[limits.SKIP_WORDS :]]
        sections, _ = limits.on_his_lines(placed, plain[limits.SKIP_WORDS :])
        reading = decrypt.Reading([[word for line in sections for word in line]])
        record = {"record": "limit", "label": f"limit {name}", "places": reading.letters(), "nulls": {}}
        for kind in NEW_NULLS:
            measured = decrypt.measure(reading, null_draws=args.draws, seed=0, shifts=False, null=kind)
            record["nulls"][kind] = {
                key: [round(float(one.value), 4), rounded(one.z), round(float(np.median(one.nulls)), 4)]
                for key, one in measured.measured.items()
                if key in ("C_latin", "d2", "E_covered", "E_bits")
            }
            record["latin"] = " ".join(form for section in measured.solution.text(reading) for form in section)[:SHOWN]
        lower = min(
            (record["nulls"][kind][key][1] for kind in NEW_NULLS for key in READ_BY),
            key=lambda value: -np.inf if value is None else value,
        )
        record["lower_z"] = lower
        record["read"] = bool(lower is not None and lower >= LEAST_Z)
        record["seconds"] = round(time.time() - started)
        append(path, record)
        print(
            f"limit {name}: read {record['read']}, lower z {lower}, {record['seconds']} s", file=sys.stderr, flush=True
        )


def run_spread(args: argparse.Namespace) -> None:
    """The kept rows of the highest members with no turn through the solver with SOLVER_SEEDS seeds (module, Spread)."""
    path = Path(args.out)
    done = finished(path)
    for family, name, piece in highest_members([Path(one) for one in args.files]):
        label = f"spread {family} {name}"
        if label in done:
            continue

        lines, _, text = member(name.split(" ")[0])
        places = iter(np.array(piece["rows"])[text.symbols].tolist())
        reading = decrypt.Reading([[tuple(next(places) for _ in word) for line in lines for word in line]])
        covered = [
            round(decrypt.segment(decrypt.solve(reading, seed=seed, shifts=False), reading).covered, 4)
            for seed in range(SOLVER_SEEDS)
        ]
        planted = piece["planted"]
        record = {
            "record": "spread",
            "label": label,
            "kept": piece["battery"]["E_covered"],
            "one_section": covered,
            "planted_back": planted["back"],
            "planted_kept": planted["battery"]["E_covered"] if planted.get("battery") else None,
        }
        append(path, record)
        print(f"{label}: kept {record['kept'][0]}, here {covered}", file=sys.stderr, flush=True)


def run_fitted(args: argparse.Namespace) -> None:
    """
    Why the nulls are drawn before the search: the noise of CONTROLS_ON through the search, then decrypt.measure on
    the places it found with either new null drawn on those places (the search is not run on the null).
    """
    task = Task("noise", CONTROLS_ON)
    lines, count, _ = text_of(task, SEED)
    text = stream_of(lines)
    found = untwist.searched(text, count, streams.np_rng(SEED, JOB, "search", task.label, 0), untwist.STARTS, LATIN)
    places = iter(found.places(text).tolist())
    reading = decrypt.Reading([[tuple(next(places) for _ in word) for line in lines for word in line]])
    record = {"record": "fitted", "label": f"fitted {task.label}", "nulls": {}}
    for kind in NEW_NULLS:
        measured = decrypt.measure(reading, null_draws=args.draws, seed=0, shifts=False, null=kind).measured
        record["nulls"][kind] = {
            key: [round(float(measured[key].value), 4), rounded(measured[key].z)] for key in READ_BY
        }
    append(Path(args.out), record)
    print(json.dumps(record), file=sys.stderr)


def highest_members(files: list[Path]) -> list[tuple[str, str, dict]]:
    """Per family the SPREAD_TOP members with no turn of the highest kept E (Latin), and SPREAD_MEDIAN at the median of all of them."""
    by_family: dict[str, list[tuple[float, str, dict]]] = collections.defaultdict(list)
    for path in files:
        family = path.name.rsplit("_", 1)[0]
        for name, piece in json.loads(path.read_bytes())["pieces"].items():
            parts = name.split(" ")
            if (
                parts[1] == NO_TURN
                and parts[0].startswith("cut:")
                and parts[-1] in (NO_TURN, "latin")
                and piece.get("battery")
            ):
                by_family[family].append((piece["battery"]["E_covered"][0], name, piece))
    out = []
    for family, found in by_family.items():
        found.sort(key=lambda one: -one[0])
        out += [(family, name, piece) for _, name, piece in found[:SPREAD_TOP]]
    everything = sorted(
        ((value, family, name, piece) for family, found in by_family.items() for value, name, piece in found),
        key=lambda one: one[0],
    )
    middle = len(everything) // 2
    out += [
        (family, name, piece)
        for _, family, name, piece in everything[
            middle - SPREAD_MEDIAN // 2 : middle - SPREAD_MEDIAN // 2 + SPREAD_MEDIAN
        ]
    ]
    return out


def describe_table(files: list[Path]) -> str:
    records = [json.loads(line) for path in files for line in path.read_text().splitlines() if line.strip()]
    out = [f"{JOB}: nulls {', '.join(NEW_NULLS)}; read = z >= {LEAST_Z} of {' and '.join(READ_BY)} against both nulls"]
    out.append(
        "\ntexts on the path of a member with no turn (search, solver, tests); per test: the text, then per null its median and the z of the text"
    )
    out.append(f"{'text':34s} {'read':5s} {'back':5s} " + " ".join(f"{name:>30s}" for name in TESTS))
    found = [record for record in records if record["record"] == "task"]
    for record in found:
        cells = []
        for name in TESTS:
            parts = [f"{record['text'][name]:.3f}"]
            for kind in NEW_NULLS:
                median = statistics.median(one[name] for one in record["nulls"][kind])
                parts.append(f"{median:.3f} z{shown_z(record['z'][kind][name])}")
            cells.append(f"{' | '.join(parts):>30s}")
        back = record["text"].get("back")
        out.append(
            f"{record['label'] + (' seed ' + str(record['seed']) if record['seed'] != SEED else ''):34s} {'yes' if record['read'] else 'no':5s} {'' if back is None else f'{back:.2f}':5s} "
            + " ".join(cells)
        )
    out.append(
        "\nof the draws of a null, how many the text stands above (per test: `inside`, `chain`), and the highest draw of `chain`"
    )
    for record in found:
        cells = []
        for name in ("score", *TESTS):
            above = [sum(record["text"][name] > one[name] for one in record["nulls"][kind]) for kind in NEW_NULLS]
            highest = max(one[name] for one in record["nulls"]["chain"])
            cells.append(
                f"{name} {record['text'][name]:.3f}: {above[0]}, {above[1]} of {len(record['nulls']['chain'])} (highest {highest:.3f})"
            )
        if "candidate" in record:
            longest = str(LONG + 2)
            own = record["text"]["by_length"][longest]
            above = sum(own > one["by_length"][longest] for one in record["nulls"]["chain"])
            cells.append(
                f"forms of {longest} and more {own:.3f}: {above} of {len(record['nulls']['chain'])} of `chain`"
            )
            cells.append(f"{record['starts']} starts; candidate {'yes' if record['candidate'] else 'no'}")
        out.append(f"  {record['label']:34s} " + "; ".join(cells))
    out.append(
        f"\nthe share of letters by the length of the Latin form the solver's text is split into (1: outside forms; {LONG + 2}: that and longer), the text and the median of its `chain` draws"
    )
    for record in found:
        own = record["text"]["by_length"]
        null = {size: statistics.median(one["by_length"][size] for one in record["nulls"]["chain"]) for size in own}
        out.append(
            f"  {record['label']:34s} " + "  ".join(f"{size}: {own[size]:.2f} / {null[size]:.2f}" for size in own)
        )
    out.append("\nwhat the solver reads (the words of the text; a slash a line)")
    for record in found:
        out.append(f"  {record['label']}: {record['latin']}")
        for line, latin in record["rows_shown"].items():
            out.append(f"      {line}: {latin}")
    limits = [record for record in records if record["record"] == "limit"]
    if limits:
        out.append(
            "\nthe texts of meze_battery_limits.py on its substitution path (no search); per test and null: the text, z, the null's median"
        )
        for record in limits:
            cells = [
                f"{key} {kind}: {values[0]:.3f} z{shown_z(values[1])} ({values[2]:.3f})"
                for kind in NEW_NULLS
                for key, values in record["nulls"][kind].items()
                if key in READ_BY or key == "d2"
            ]
            out.append(f"  {record['label']:16s} read {'yes' if record['read'] else 'no':4s} " + "; ".join(cells))
            out.append(f"      {record['latin'][:120]}")
    for record in records:
        if record["record"] == "fitted":
            cells = [
                f"{key} {kind}: {v[0]:.3f} z{shown_z(v[1])}"
                for kind in NEW_NULLS
                for key, v in record["nulls"][kind].items()
            ]
            out.append(
                f"\nnoise after the search against nulls drawn on the places it found (no search on the null): {'; '.join(cells)}"
            )
    spread = [record for record in records if record["record"] == "spread"]
    if spread:
        out.append(
            f"\nthe kept rows of members with no turn through the solver again, {SOLVER_SEEDS} seeds, the text one section: bare E kept (its z against `words`), here"
        )
        for record in spread:
            planted = (
                ""
                if record["planted_kept"] is None
                else f"; planted back {record['planted_back']:.2f}, E {record['planted_kept'][0]:.3f}"
            )
            here = record["one_section"]
            out.append(
                f"  {record['label']:52s} kept {record['kept'][0]:.3f} (z {record['kept'][1]})  here {min(here):.3f} to {max(here):.3f}, median {statistics.median(here):.3f}{planted}"
            )
    return "\n".join(out)


def shown_z(value: float | None) -> str:
    return " nan" if value is None else f"{value:+.1f}"


def rounded(value: float) -> float | None:
    return round(float(value), 2) if np.isfinite(value) else None


def finished(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return {json.loads(line)["label"] for line in path.read_text().splitlines() if line.strip()}


def append(path: Path, record: dict) -> None:
    with path.open("a") as out:
        out.write(json.dumps(record, ensure_ascii=False) + "\n")


@dataclass(frozen=True)
class Task:
    """A text on the path: its kind (module, Texts) and the cut of the member it has the shape of."""

    kind: str
    cut: str

    @property
    def label(self) -> str:
        return f"{self.kind} {self.cut}"


@dataclass(frozen=True)
class Read:
    """What the path reads off a text: its tests, the solver's words line by line, the split of E, the key."""

    tests: dict
    latin: list[str]
    split: str
    key: str


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
