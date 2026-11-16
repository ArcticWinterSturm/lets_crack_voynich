"""
The bench at the start of a word (I330) as a sieve of scribe's programs, and the first family with a state across the
seam put through it: a short program x a rule that moves the wheel by what was written x an operation that writes a
bench. A program is written forward into a text of the manuscript's shape and the text goes through
box.language.bench_seam; what does not pass does not go on to the battery of the language.

Question  Does any short program with a state write the bench at the start of a word as the manuscript does: after a
          word ending n, r, s nearly always, after y, o seldom, never first in a line?
Who said  RemoteFox, 14 Nov 2026: "porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez
          normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim"; 8 Nov 2026 10:42:51: "pokud je
          tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo,
          tak vynechas znak"; 16 Nov 2026: "lavice imho nejsou jen tak pro srandu ... obcas jsou v knize vedle vysokych
          znaku a ocividne to neco znamena". The short program of 1 to 3 steps, the beak aimed at what was written and
          the turn after a word are his as steps.py and wheel_rules.py quote them.
          Agent (axes of the search, none of them his choice): that the bench at the start of a word is the state the
          word before left (I330, the wheel agent 16 Nov); which rule moves the state; which operation writes the
          bench; where a line starts; the sieve's thresholds (bench_seam).
Family    a member is base | rules | reset.
  base    a program of steps.programs (1 to 3 steps, one fixed quarter q1..q4, output item, sign or run), an operation
          that writes a bench, and the beak's family f0..f3 (wheel_rules: which beak of which disc is aimed):
            bench2      the program's own last step: where the hit is a gap, the row's sign under the thread in a bench
            sign_bench  instructions.py: where the hit is `v` or a numbered sign, the same bench instead of the piece
          Both write one piece per letter and turn, so the bench is the wheel's, not the scribe's choice. Kept: a book
          that writes a bench and a plain piece beginning with a gallows somewhere (without both no text has both
          kinds of starts), one base per distinct book.
  rules   wheel_rules.Rules, the state T (the place of the row the beak is aimed at):
            off                     no state, the page's setting holds (the family's negative member)
            aim:<pick>.<way>        the beak aimed at the sign just written (8), aim:place (where the piece lies)
            aim:plain.*             the beak aimed at the sign of the plain letter just enciphered (5)
            each aim alone and with turn:word:1 / turn:word:67: one place on / back after every word (the wheel
            agent's candidate, 16 Nov, not RemoteFox's: the row runs o l d r v x k m f 169v t s 170 171 y e 172, right
            after r stands v and after s 170, signs the text never writes; aim at the last sign written, one place on,
            and a numbered sign there gives the next word its bench: aim:last.* + turn:word:1 + sign_bench)
            turn:word:1 / 67 / 17   the turn after a word alone (a state that counts words, blind to what was written)
            aim:random              the null: as much turning, drawn once per cell, blind to the sign written
          Not listed: the autokey and aim:table are tables (68 values per key): a search, not a list. The control's
          planted member is an aim:table built by hand.
  reset   page    T runs from the page's start (drawn among the family's live turns) to its end
          line    every line starts again at the page's start
          line@T  every line starts with the beak on place T of the row (the planted member's)
Text      the shape of Currier's language A in ZL (bench_seam.manuscript: 114 pages, their lines, the lengths of the
          words in units of the wheel); Latin in 17 classes under a key (a permutation) and the starts drawn from a
          fixed seed, the same for every member of a base. No filler, no slips of the scribe: a letter the program
          cannot write at the turn is left out and counted (lost).
Measure   bench_seam.profile_of the text (the shares of benched starts after n, r, s, after y, o, first in a line),
          passes (the sieve, thresholds as they stand), distance to the profile of language A.
Null      aim:random through the same code: how many members pass with a state that means nothing.
Checks    a member that passes is written again under other draws and its text with the words of every page shuffled
          (the page's setting stays, the seam goes): `confirm`.
Control   `control`: the planted member (the rule written into an aim:table by construction) passes and comes first
          in its base and before every member without a state and every null; its text shuffled does not pass; the
          same program without a state does not; the null beside it.
Merges    nothing: a bench [X] is written cXh, every other unit as it stands; a numbered sign at the end of a word is
          none of n, r, s, y, o.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py control
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py run --part 0 --parts 400 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py jobs > bench_sieve_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py summary pool/bench_sieve_*.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --members 'q1+thread4+item|sign_bench|f0|aim:last.near|line'
"""

from __future__ import annotations

import sys
import json
import time
import random
import hashlib
import argparse
import resource
import functools
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import report
from box import sources
from vm2 import lattices
from box.language import bench_seam as bs
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import instructions as ins

JOB = "bench_sieve"
FORMAT = "bench_sieve 1"
LISTED = "bench_sieve.json"
LANGUAGE = "A"
GAP = "none"
BENCH2 = "bench2"
SIGN_BENCH = "sign_bench"
BENCH_OPS = (BENCH2, SIGN_BENCH)
RESETS = ("page", "line")
LINE_AT = "line@"
WORD_STEPS = (0, 1, wr.FAMILY - 1)
TURNS_ALONE = (1, wr.FAMILY - 1, wr.QUARTER)
OFF, NULL, STATE = "off", "null", "state"
DRAW_SEED = 16110
PLAIN_LETTERS = 150_000
LETTERS_PER_UNIT = 6
MOST_LOST = 0.3
SHOWN = 20
CONFIRM_SEEDS = 3
CONFIRM_SHUFFLES = 20
CONTROL_BASES = 5
PLANT_PROGRAMS = ("q1+thread4+bench2+item", "q1+below+bench2+item", "q2+thread4+bench2+item", "q1+thread4+bench2+sign")
SECONDS_PER_BASE = 300.0  # one x86 core: 11 bases of two parts run side by side, 16 Nov 2026 (alone 106 to 358 s)
PREDICTION = """\
Prediction (written before the run on the family):
  control   the planted member passes and is the first of the members of its own base and before every member with no
            state and every null of the sample; its text with the words of the pages shuffled does not pass in any of
            the shuffles; the same program with no state does not. The plant is stronger than the manuscript (1.00 /
            0.00 / 0.00 against 0.83 / 0.30 / 0.02), so by the distance to language A a member of another base with
            shares like the manuscript's may stand before it: its place among all is printed, not required.
  null      aim:random passes seldom: a state that means nothing does not sort n, r, s from y, o and keep the first
            word of a line clean at once; where it passes, it is the bar the family's share has to stand above.
  family    most members write benches after every ending alike or lose the start of the line: they do not pass. A
            member that passes has to pass again under other draws and fail when shuffled, or it is the page's setting,
            not the seam. The wheel agent's candidate (aim:last.* + turn:word:1 + sign_bench) is in the list by name;
            nothing is expected of it either way."""


def main() -> None:
    args = parse_args()
    {
        "list": write_list,
        "run": run,
        "jobs": jobs,
        "summary": summary,
        "control": control,
        "confirm": confirm,
        "cost": cost,
    }[args.command](args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="the bases of the family into scripts/bench_sieve.json")
    runner = commands.add_parser("run", help="a part of the bases, every member of each")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first bases of the part (a probe of the time)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    lines = commands.add_parser("jobs", help="the job lines of the whole family")
    lines.add_argument("--minutes", type=float, default=15.0, help="minutes on one x86 core a job")
    reader = commands.add_parser("summary", help="over the checkpoints of finished jobs: who passed, the nearest")
    reader.add_argument("files", nargs="+")
    reader.add_argument("--show", type=int, default=SHOWN)
    reader.add_argument("--most-lost", type=float, default=MOST_LOST, help="a member that loses a larger share of the plain letters is not taken as passing")
    commands.add_parser("control", help="the planted member, its negatives and the null")
    checker = commands.add_parser("confirm", help="members written again under other draws, and shuffled")
    checker.add_argument("--members", required=True, help="names of members, separated by ;")
    checker.add_argument("--seeds", type=int, default=CONFIRM_SEEDS)
    checker.add_argument("--shuffles", type=int, default=CONFIRM_SHUFFLES)
    timer = commands.add_parser("cost", help="seconds a base on this machine, over a sample of the list")
    timer.add_argument("--bases", type=int, default=12)
    for command in (runner, checker):
        command.add_argument("--seed", type=int, default=DRAW_SEED)
    return parser.parse_args()


def write_list(args: argparse.Namespace) -> None:
    world = World.built()
    bases, counts = enumerated(world)
    path = Path(__file__).resolve().parents[2] / LISTED
    path.write_text(json.dumps({"listing": listing_registration(), "counts": counts, "bases": bases}, indent=0) + "\n")
    members = len(state_rules()) * len(bases)
    print(f"{path.name}: {len(bases)} bases, {len(state_rules())} members each, {members} members; {counts}")


def enumerated(world: World) -> tuple[list[str], dict[str, int]]:
    """The bases of the family (module), cheapest program first, and how many programs fell where."""
    counts = {"programs": 0, "books": 0, "no bench or no plain gallows": 0, "the same book": 0}
    seen: set[str] = set()
    bases = []
    programs = [p for p in st.programs() if p.input != "any"]
    progress = report.Progress(report.job_name(), total=len(programs), part="list", unit="program")
    for program in programs:
        counts["programs"] += 1
        op = BENCH2 if program.steps[-1] == BENCH2 else SIGN_BENCH
        bound = bound_of(world, Base(program.name, op, 0))
        for family in wr.FAMILIES:
            counts["books"] += 1
            if not writes_both_starts(world, bound, family):
                counts["no bench or no plain gallows"] += 1
                continue

            mark = st.fingerprint(bound.books[family]) + hashlib.sha256(bound.places[family].tobytes()).hexdigest()
            if mark in seen:
                counts["the same book"] += 1
                continue

            seen.add(mark)
            bases.append(Base(program.name, op, family).name)
        progress.advance(1, program.name)
    progress.finish()
    return bases, counts


def writes_both_starts(world: World, bound: wr.Bound, family: int) -> bool:
    """The family's book holds a bench and a plain piece beginning with a gallows: the two kinds of starts."""
    book = bound.books[family]
    return bool(np.isin(book, world.benches).any() and np.isin(book, world.plain_gallows).any())


def run(args: argparse.Namespace) -> None:
    reg = registration()
    listed = listed_bases()
    mine = listed[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    print(sources.banner(sources.words(reading="zl", language=LANGUAGE)[0]), flush=True)
    print(f"{JOB} {FORMAT} registration {reg[:16]}; the shape of Currier's language {LANGUAGE} (ZL)", flush=True)
    print(f"{len(listed)} bases, {len(state_rules())} members each; part {args.part}/{args.parts}: {len(mine)} bases", flush=True)
    print(PREDICTION, flush=True)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "language": LANGUAGE,
        "seed": args.seed,
        "listed": len(listed),
        "part": args.part,
        "parts": args.parts,
        "bases": {},
        "finished": False,
    }

    def checkpoint() -> None:
        if path is None:
            return

        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        if args.job is not None:
            job.push_checkpoint_bytes(report.job_name(path), data, force=True)

    progress = report.Progress(
        report.job_name(path) if path else report.job_name(),
        total=len(mine),
        part="bases",
        unit="base",
        done=sum(1 for name in mine if name in record["bases"]),
        checkpoint=checkpoint,
    )
    world = World.built()
    shape = shape_of(LANGUAGE)
    target = target_profile()
    started = time.time()
    for name in mine:
        if name in record["bases"]:
            continue

        rows = rows_of(world, base_named(name), shape, args.seed)
        record["bases"][name] = [row.as_record() for row in rows]
        progress.advance(1, name)
        print(base_line(name, rows, target) + f"; {time.time() - started:.0f} s", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(f"{len(mine)} bases of the part, {time.time() - started:.0f} s here; peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB", flush=True)


def rows_of(world: World, base: Base, shape: Shape, seed: int, extra: tuple[tuple[wr.Rules, str], ...] = ()) -> list[Row]:
    """Every member of the base (and the extra ones) written and counted, under one draw."""
    bound = bound_of(world, base)
    draw = draw_of(bound, base.family, shape, seed)
    rows = []
    for rules, reset in (*state_rules(), *extra):
        text = written_text(world, bound, base.family, rules, reset, shape, draw)
        rows.append(Row(member_name(base, rules, reset), bs.profile_of(text.lines), text.lost, text.dead))
    return rows


def base_line(name: str, rows: list[Row], target: bs.Profile) -> str:
    passed = [row for row in rows if row.passes]
    nearest = min(rows, key=lambda row: row.rank(target))
    return (
        f"{name}: passes {sum(row.kind == STATE for row in passed)} with a state, {sum(row.kind == NULL for row in passed)} null, "
        f"{sum(row.kind == OFF for row in passed)} off; nearest {nearest.rules_and_reset} {nearest.profile}"
    )


def written_text(world: World, bound: wr.Bound, family: int, rules: wr.Rules, reset: str, shape: Shape, draw: Draw) -> Text:
    """
    The plain letters of the draw written by the member into the manuscript's shape (wheel_rules.write, core.forward),
    as lines of words in EVA. Written line by line: under the reset `page` a line starts on the turn the line before
    ended on (the rules of the family do nothing at a new line). It is the page written by one call of write() but
    for one thing: write() starts again after every letter left out, so there a letter left out at the start of a
    line may change the last word of the line before; here a line is finished before the next begins. A line that
    takes no letter is left out and counted, under `page` the rest of its page with it.
    """
    machine = wr.writer(world.universe, bound, family, rules)
    rng = random.Random(draw.seed)
    lines: bs.Lines = []
    at = left_out = written = dead = 0
    for (page, rows), drawn_start in zip(shape.pages, draw.starts):
        start = int(reset.removeprefix(LINE_AT)) if reset.startswith(LINE_AT) else drawn_start
        turn = start
        for k, row in enumerate(rows):
            need = LETTERS_PER_UNIT * sum(row) + 60
            if at + need > len(draw.letters):
                at = 0
            try:
                made = wr.write(
                    world.universe,
                    bound,
                    family,
                    rules,
                    [list(row)],
                    [[0] * len(row)],
                    draw.letters[at : at + need],
                    [turn if reset == "page" else start],
                    rng,
                    machine=machine,
                )
            except wr.DeadTurn:
                dead += 1 if reset != "page" else len(rows) - k
                if reset == "page":
                    break
                continue

            at += made.written + made.left_out
            written += made.written
            left_out += made.left_out
            turn = made.turns[-1]
            lines.append([(wr.eva(wr.units_written(word)), page) for word in made.sections[0]])
    return Text(lines, left_out / max(1, left_out + written), dead)


def draw_of(bound: wr.Bound, family: int, shape: Shape, seed: int) -> Draw:
    """The key (a permutation of the 17 classes), the plain letters under it and a start per page, from the seed."""
    rng = random.Random(seed)
    key = np.random.default_rng(rng.randrange(1 << 30)).permutation(pl.ALPHABET)
    alive = np.flatnonzero(bound.alive(family)).tolist()
    starts = tuple(rng.choice(alive) for _ in shape.pages)
    return Draw(key[plain_letters()].tolist(), starts, rng.randrange(1 << 30))


@functools.cache
def plain_letters() -> np.ndarray:
    return np.array(pl.latin_letters(PLAIN_LETTERS), dtype=np.int64)


@functools.cache
def shape_of(language: str) -> Shape:
    """The pages of the language in ZL, their lines, the lengths of their words in units of the wheel."""
    pages: dict[str, list[tuple[int, ...]]] = {}
    for line in bs.manuscript(language):
        pages.setdefault(line[0][1], []).append(tuple(length_in_units(written) for written, _ in line))
    return Shape(tuple((page, tuple(rows)) for page, rows in pages.items()))


@functools.cache
def length_in_units(written: str) -> int:
    return max(1, len(lattices.chains_of_spellings((written,), bench_units=True)[0]))


@functools.cache
def target_profile() -> bs.Profile:
    return bs.profile_of(bs.manuscript(LANGUAGE))


@functools.cache
def state_rules() -> tuple[tuple[wr.Rules, str], ...]:
    """The rules and resets of every member of a base (module, Family)."""
    rules = [wr.Rules(aim=wr.AIM_RANDOM)]
    for aim in (*wr.AIMS, wr.AIM_PLACE, *wr.AIM_PLAINS):
        rules.append(wr.Rules(aim=aim))
        rules += [wr.Rules(aim=aim, turn="word", turn_step=step) for step in WORD_STEPS if step]
    rules += [wr.Rules(turn="word", turn_step=step) for step in TURNS_ALONE]
    return ((wr.Rules(), RESETS[0]),) + tuple((one, reset) for one in rules for reset in RESETS)


def kind_of(rules_name: str) -> str:
    return OFF if rules_name == "off" else NULL if rules_name == f"aim:{wr.AIM_RANDOM}" else STATE


def bound_of(world: World, base: Base) -> wr.Bound:
    """
    The base's book bound for the rules of the state.

    Raises:
        ValueError: An operation that is none of BENCH_OPS, or bench2 on a program that does not end with it.
    """
    program = program_of(base.program)
    if base.op not in BENCH_OPS or (base.op == BENCH2) != (program.steps[-1] == BENCH2):
        raise ValueError(f"{base.name}: the operation is bench2 for a program ending with it, else sign_bench")

    book = None if base.op == BENCH2 else ins.book_of(world.composer, program, base.op)
    return wr.bind(world.composer, world.universe, program, GAP, book=book)


def program_of(name: str) -> st.Program:
    parts = name.split("+")
    return st.Program(parts[0], tuple(parts[1:-1]), parts[-1])


def member_name(base: Base, rules: wr.Rules, reset: str) -> str:
    return f"{base.name}|{rules.name}|{reset}"


def member_named(name: str) -> tuple[Base, wr.Rules, str]:
    """
    Raises:
        ValueError: A name that is not base | rules | reset.
    """
    parts = name.split("|")
    if len(parts) != 5 or not (parts[4] in RESETS or parts[4].startswith(LINE_AT)):
        raise ValueError(f"a member is program|operation|f<family>|rules|reset, not {name!r}")
    return base_named("|".join(parts[:3])), wr.rules_named(parts[3]), parts[4]


def base_named(name: str) -> Base:
    program, op, family = name.split("|")
    return Base(program, op, int(family[1:]))


def jobs(args: argparse.Namespace) -> None:
    """The job lines of the whole list, about --minutes on one x86 core each (SECONDS_PER_BASE, measured by `cost`)."""
    if not SECONDS_PER_BASE:
        raise ValueError("SECONDS_PER_BASE is not measured yet: `cost`")

    bases = listed_bases()
    parts = max(1, round(len(bases) * SECONDS_PER_BASE / (args.minutes * 60)))
    for part in range(parts):
        print(f"{JOB}: run --part {part} --parts {parts} --job {JOB}_{part:04d}")


def summary(args: argparse.Namespace) -> None:
    """Over the checkpoints, one at a time: how many members passed by kind, who, and the nearest of all."""
    target = target_profile()
    counts = {kind: [0, 0] for kind in (STATE, NULL, OFF)}
    passed: list[Row] = []
    nearest: list[Row] = []
    bases = unfinished = 0
    for name in args.files:
        record = json.loads(Path(name).read_bytes())
        unfinished += not record.get("finished")
        for rows in record["bases"].values():
            bases += 1
            for raw in rows:
                row = Row.of_record(raw)
                counts[row.kind][0] += 1
                counts[row.kind][1] += row.passes
                if row.passes:
                    passed.append(row)
                if row.kind != NULL:
                    nearest.append(row)
            nearest = sorted(nearest, key=lambda row: row.rank(target))[: args.show]
    print(f"{len(args.files)} checkpoints ({unfinished} unfinished), {bases} bases; language {LANGUAGE}: {target}")
    for kind, (members, passes) in counts.items():
        writing = sum(row.kind == kind and row.lost <= args.most_lost for row in passed)
        print(f"  {kind:5s} {passes} of {members} members pass ({passes / max(1, members):.4f}); {writing} of them lose at most {args.most_lost:.2f} of the plain letters")
    passed = [row for row in passed if row.lost <= args.most_lost]
    by_rules: dict[str, int] = {}
    for row in passed:
        by_rules[row.rules_and_reset] = by_rules.get(row.rules_and_reset, 0) + 1
    print("passes by rules and reset: " + ", ".join(f"{key} {n}" for key, n in sorted(by_rules.items(), key=lambda kv: -kv[1])))
    print(f"the members that pass and lose at most {args.most_lost:.2f}, nearest to language {LANGUAGE} first (at most {args.show} of {sum(row.kind != NULL for row in passed)}):")
    for row in sorted((row for row in passed if row.kind != NULL), key=lambda row: row.rank(target))[: args.show]:
        print("  " + row.line(target))
    print(f"the nearest {args.show} of every member, passing first:")
    for row in nearest:
        print("  " + row.line(target))


def control(args: argparse.Namespace) -> None:
    """Command control (module): the planted member, its negatives, the null, through the code of `run`."""
    world = World.built()
    shape = shape_of(LANGUAGE)
    target = target_profile()
    print(f"{JOB} {FORMAT} registration {registration()[:16]}; language {LANGUAGE}: {target}, passes {bs.passes(target)}", flush=True)
    print(PREDICTION, flush=True)
    base, rules, reset = planted_member(world)
    planted = member_name(base, rules, reset)
    print(f"planted member: {planted}", flush=True)
    print(f"  its table: n, r, s -> place {rules.aim_table[wr.table_keys(tuple(world.universe.pieces)).index('n')]}, every other unit and the start of a line -> place {reset.removeprefix(LINE_AT)}", flush=True)
    listed = listed_bases()
    others = [base_named(name) for name in listed[:: max(1, len(listed) // CONTROL_BASES)][:CONTROL_BASES]]
    progress = report.Progress(report.job_name(), total=1 + len(others), part="control", unit="base")
    rows = rows_of(world, base, shape, DRAW_SEED, extra=((rules, reset),))
    progress.advance(1, base.name)
    for other in others:
        if other != base:
            rows += rows_of(world, other, shape, DRAW_SEED)
        progress.advance(1, other.name)
    progress.finish()
    ranked = sorted(rows, key=lambda row: row.rank(target))
    place = [row.name for row in ranked].index(planted) + 1
    mine = ranked[place - 1]
    print(f"(a) planted: {mine.line(target)}")
    print(f"    rank {place} of {len(rows)} members of {1 + len(others)} bases; passes: {mine.passes}")
    bound = bound_of(world, base)
    text = written_text(world, bound, base.family, rules, reset, shape, draw_of(bound, base.family, shape, DRAW_SEED))
    rng = random.Random(DRAW_SEED)
    shuffles = [bs.profile_of(bs.shuffled(text.lines, rng)) for _ in range(CONFIRM_SHUFFLES)]
    print(f"(b) its text with the words of every page shuffled: passes {sum(map(bs.passes, shuffles))} of {len(shuffles)}; one: {shuffles[0]}")
    for row in rows:
        if row.name.startswith(base.name + "|") and row.kind == OFF:
            print(f"    the same program with no state: {row.line(target)}")
    for kind in (STATE, NULL, OFF):
        of_kind = [row for row in rows if row.kind == kind and row.name != planted]
        print(f"(c) {kind}: {sum(row.passes for row in of_kind)} of {len(of_kind)} members of the sample pass")
    print("the first members of the control by the distance:")
    for row in ranked[:8]:
        print("  " + row.line(target))
    rivals = [row for row in rows if row.name != planted and (row.kind != STATE or row.name.startswith(base.name + "|"))]
    before = [row.name for row in rivals if row.rank(target) <= mine.rank(target)]
    print(f"    before it among the members of its base, the members with no state and the nulls ({len(rivals)}): {before or 'none'}")
    ok = mine.passes and not before and not any(map(bs.passes, shuffles))
    print(f"control {'holds' if ok else 'DOES NOT HOLD'}")


def planted_member(world: World) -> tuple[Base, wr.Rules, str]:
    """
    A member that writes I330 by construction: a program ending with bench2, two turns of its book (HIGH where the
    gallows letters fall into a bench, LOW where no letter does and a plain gallows is written) and the aim:table that
    sends the beak to HIGH after a piece ending n, r, s and to LOW after every other; every line starts on LOW.

    Raises:
        ValueError: No program of PLANT_PROGRAMS has two such turns.
    """
    pieces = tuple(world.universe.pieces)
    keys = wr.table_keys(pieces)
    ends_high = np.array([k for k, piece in enumerate(pieces) if piece[-1] in bs.HIGH])
    ends_low = np.array([k for k, piece in enumerate(pieces) if piece[-1] in bs.LOW])
    best = None
    for name in PLANT_PROGRAMS:
        for family in wr.FAMILIES:
            base = Base(name, BENCH2, family)
            book = bound_of(world, base).books[family][:, :, 0]
            benches = np.isin(book, world.benches).sum(1)
            plain = np.isin(book, world.plain_gallows).sum(1)
            high_ends = np.isin(book, ends_high).sum(1)
            low_ends = np.isin(book, ends_low).sum(1)
            for high in np.flatnonzero(benches).tolist():
                for low in np.flatnonzero((benches == 0) & (plain > 0)).tolist():
                    score = benches[high] * plain[low] * (high_ends[high] + high_ends[low]) * (low_ends[high] + low_ends[low])
                    if score and (best is None or score > best[0]):
                        best = (int(score), base, high, low)
    if best is None:
        raise ValueError(f"no program of {PLANT_PROGRAMS} has a turn with a bench and one without")

    _, base, high, low = best
    table = tuple(high if key in bs.HIGH else low for key in keys)
    return base, wr.Rules(aim=wr.AIM_TABLE, aim_table=table), f"{LINE_AT}{low}"


def confirm(args: argparse.Namespace) -> None:
    """Members written again under other draws, each text also with the words of its pages shuffled."""
    world = World.built()
    shape = shape_of(LANGUAGE)
    target = target_profile()
    members = [member_named(name) for name in args.members.split(";") if name]
    progress = report.Progress(report.job_name(), total=len(members) * args.seeds, part="confirm", unit="text")
    print(f"{JOB} confirm: {len(members)} members, {args.seeds} draws each (the first is the run's), {args.shuffles} shuffles a text; language {LANGUAGE}: {target}", flush=True)
    for base, rules, reset in members:
        bound = bound_of(world, base)
        name = member_name(base, rules, reset)
        passes = shuffled_passes = 0
        for k in range(args.seeds):
            text = written_text(world, bound, base.family, rules, reset, shape, draw_of(bound, base.family, shape, args.seed + k))
            profile = bs.profile_of(text.lines)
            rng = random.Random(args.seed + k)
            shuffled = sum(bs.passes(bs.profile_of(bs.shuffled(text.lines, rng))) for _ in range(args.shuffles))
            passes += bs.passes(profile)
            shuffled_passes += shuffled
            progress.advance(1, name)
            print(f"  {name} draw {k}: {profile}; passes {bs.passes(profile)}, distance {bs.distance(profile, target):.3f}, lost {text.lost:.2f}; shuffled passes {shuffled} of {args.shuffles}", flush=True)
        print(f"{name}: passes {passes} of {args.seeds} draws, shuffled {shuffled_passes} of {args.seeds * args.shuffles}", flush=True)
    progress.finish()


def cost(args: argparse.Namespace) -> None:
    """Seconds a base (every member of it) on this machine: bases spread evenly over the list."""
    world = World.built()
    shape = shape_of(LANGUAGE)
    listed = listed_bases()
    sample = listed[:: max(1, len(listed) // args.bases)][: args.bases]
    progress = report.Progress(report.job_name(), total=len(sample), part="cost", unit="base")
    seconds = []
    for name in sample:
        started = time.perf_counter()
        rows_of(world, base_named(name), shape, DRAW_SEED)
        seconds.append(time.perf_counter() - started)
        progress.advance(1, name)
        print(f"{name}: {seconds[-1]:.1f} s", flush=True)
    progress.finish()
    mean = sum(seconds) / len(seconds)
    members = len(state_rules())
    print(f"{len(sample)} bases: mean {mean:.1f} s a base ({mean / members:.2f} s a member), most {max(seconds):.1f} s; peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB")
    print(f"the list: {len(listed)} bases, {len(listed) * members} members, {len(listed) * mean / 3600:.1f} core-hours on this machine")


def listed_bases() -> list[str]:
    """The bases: out of the file of the code bundle when this code made it, else enumerated here (minutes)."""
    try:
        listing = json.loads(job.bundle_file(LISTED).read_text())
    except FileNotFoundError:
        listing = {}
    if listing.get("listing") == listing_registration():
        return listing["bases"]

    print(f"{LISTED} is not this code's list: the bases are enumerated here", file=sys.stderr, flush=True)
    return enumerated(World.built())[0]


def listing_registration() -> str:
    """What a kept list holds for: the wheel's reading and the code that makes the books."""
    code = b"".join(Path(module.__file__).read_bytes() for module in (st, ins))
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (st, ins, wr, bs)) + Path(__file__).read_bytes()
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


def load(path: Path | None, reg: str, name: str | None) -> dict | None:
    if path is not None and name is not None:
        job.pull_checkpoint(path)
    if path is None or not path.exists():
        return None

    record = json.loads(path.read_bytes())
    if record.get("registration") != reg:
        print(f"{path}: registration {str(record.get('registration'))[:12]}, not {reg[:12]}: starts afresh", file=sys.stderr, flush=True)
        return None
    return record


@dataclass
class World:
    """The wheel, its composer and universe, and the ids of the pieces that start a word with a gallows."""

    composer: st.Composer
    universe: rd.Universe
    benches: np.ndarray
    plain_gallows: np.ndarray

    @classmethod
    def built(cls) -> World:
        wheel = st.Wheel()
        universe = rd.Universe.of(wheel)
        benches = np.array(sorted(wheel.bench_id.values()))
        plain = np.array([k for k, piece in enumerate(universe.pieces) if piece[0] in st.GALLOWS])
        return cls(st.Composer(wheel), universe, benches, plain)


@dataclass(frozen=True)
class Base:
    program: str
    op: str
    family: int

    @property
    def name(self) -> str:
        return f"{self.program}|{self.op}|f{self.family}"


@dataclass(frozen=True)
class Shape:
    """Per page its name and its lines, a line the lengths of its words in units."""

    pages: tuple[tuple[str, tuple[tuple[int, ...], ...]], ...]


@dataclass(frozen=True)
class Draw:
    letters: list[int]
    starts: tuple[int, ...]
    seed: int


@dataclass(frozen=True)
class Text:
    lines: bs.Lines
    lost: float
    dead: int


@dataclass(frozen=True)
class Row:
    """A member's text counted: its profile, the share of plain letters lost, the lines that took no letter."""

    name: str
    profile: bs.Profile
    lost: float
    dead: int

    @property
    def passes(self) -> bool:
        return bs.passes(self.profile)

    @property
    def rules_and_reset(self) -> str:
        return "|".join(self.name.split("|")[3:])

    @property
    def kind(self) -> str:
        return kind_of(self.name.split("|")[3])

    def rank(self, target: bs.Profile) -> tuple[bool, float]:
        return (not self.passes, bs.distance(self.profile, target))

    def line(self, target: bs.Profile) -> str:
        return f"{'passes' if self.passes else 'no    '} {bs.distance(self.profile, target):.3f} {self.name}: {self.profile}; lost {self.lost:.2f}, dead lines {self.dead}"

    def as_record(self) -> list:
        p = self.profile
        counts = [p.high_benched, p.high_plain, p.low_benched, p.low_plain, p.first_benched, p.first_plain, p.other_benched, p.other_plain]
        return [self.name, *counts, round(self.lost, 3), self.dead]

    @classmethod
    def of_record(cls, record: list) -> Row:
        return cls(record[0], bs.Profile(*record[1:9]), record[9], record[10])


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
