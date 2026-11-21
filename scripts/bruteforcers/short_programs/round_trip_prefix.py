"""
The second generation of round_trip.py: the first letter of a word written by a program of its own out of ring 1 (a
prefix), the rest of the word by a second program as before, the q of the qo- words as a mark, a jump or a piece of
ring 1; and a branch without a thread, where a mark of a disc cuts the item. Every member enciphers Latin and reads it
straight back (sieve 1), reads the manuscript back (sieve 2) and, past both, goes through the battery (sieve 3).

Question  Can a procedure whose prefix comes from ring 1 write the qo- words the first generation broke on (qodaiin,
          qotaiin, qokaiin: `q` stands on the wheel in `qokar` of ring 1 alone), give its Latin back, read his four
          pages and read as a language?
Who said  RemoteFox, 21 Nov 2026 (the wheel agent's chat): "ok, musime tam jeste nejak zapracovat hypotezu co
          zpusobuje ze se berou slova po q z kola. podle me je nejak dany ze prstenec 1 nejak dela predpony"; the same
          day: "also myslel jsem ze zkousime ted programy bez nite?", with his 10 Nov 2026 "mozna zadna nit neni ...
          mozna jak rotujes tak mas na necem zobacek a uriznes nejakou cast podle toho kde je zobacek? idk", "zadani
          neni jestli tam sedi zobacek, ale jestli tam sedi neco" and "co když prostě nastavíš něco (budu říkat
          zobáček ...) na písmeno co chceš zašifrovat ... pak nějaké další zobáčky a rotace dalších disků říkají co máš
          uříznout z kterého slova"; 28 Oct (I242): "q = skok na qokar"; 18 Nov: cuts by signs, not by angles (the copy
          of the wheel is not exact). The rest of what round_trip.py quotes holds here.
          Agent (axes, none of them his choice): the two roles of a word (A the first letter, B the rest; no Z), the
          outputs and cuts of the prefix, the marks and their kinds, when the scribe writes q (below), the batches.
Member    base | rules | stretch, the rules wheel_rules.Rules with their q (rules.name ends in `q:qo@` and the like).
  thread  base `thread[.near]|<prefix>|<rest>|<op>|f<family>`: the prefix a program of steps.py of 1 or 2 steps on the
          letter's quarter whose thread ends on ring 1 (thread1, above, find1, ... and the two-step ones through a
          turning ring, find4+thread1), copying the whole item (`item`), the sign under the thread (`sign`), the item
          from its start to the sign under the thread (`before`) or to the end of the unit under it (`unitbefore`):
          cuts by signs and units of steps.FIXED_CUTS; the rest a program as in the first generation (1 or 2 steps,
          the same quarter, output item, sign or run on ring 3 or 4, operation none, sign_bench or bench2) on the
          same beak's family f0..f3. One base per distinct pair of books.
  mark    base `mark[.near]|q<quarter>|d<dial>|h<hold>|p<marker>.<kind>|r<marker>.<kind>`, no thread (box.wheel.dialing,
          the wheel 12|3|4: rings 1 and 2 stand, rings 3 and 4 turn each by itself). The letter sets its disc (ring 3
          or 4): the dial, a mark of that disc (box.wheel.knife.SPECIAL: v, x, vo's v, the numbered signs: "sedí tam
          něco"), turned until it lies on the letter's sign of the row in the quarter. The other disc holds the
          state: its mark `hold` lies on place T of the row (wheel_rules' register T; every rule moves it as it moves
          the beak, aim:plain.* sets it on the sign of the letter just enciphered). The prefix is cut out of ring 1
          by a mark of the letter's disc, the rest out of the other turning ring by a mark of either turning disc;
          kind `whole` (the item the mark stands on), `head` (from the item's start to the sign under the mark,
          with it), `tail` (from it to the end): cuts by signs (box.wheel.dialing.HEAD, TAIL, as steps' before and
          after for the thread; between two signs the nearer). A prefix cut by the holding disc
          would not hold the letter, a knife of the standing disc cuts the same for every letter: neither is listed.
          The batch mark<n> has n distinct marks among dial, hold and the two knives (fewer marks first).
  gap     a thread or a mark in the gap between two items writes nothing (the first generation; the letter is left
          out, `lost`), or `.near` in the branch and `near` in the batch: it takes the nearer item, the thread or the
          mark on its edge sign (steps.Wheel(aim="nearest"), dialing.table(nearest=True); RemoteFox 3 Nov 2026, as
          steps.py quotes him: a human would not drop half the programs for where a thread happens to fall). On one
          quarter ring 1 has too few items for 17 letters: without it a prefix writes at most 14 letters and tells 13
          apart, with it q3+thread1+before writes 17 pieces for 17 letters; without it no member of either branch
          that gives its Latin back loses under a quarter of the letters (measured on the control's search).
  rules   the first generation's (round_trip.member_rules: off, the aims, aim:plain.*, the turn after a word, each
          aim alone and with one place on or back after every word), but in `mark` without aim:place (no thread, no
          place where a piece lies); each with every q of the axis:
            off           q is no mark: the prefix of ring 1 must write it (`before` of qokar is q, qo, qok)
            q, qo, qok    a word starting so has the prefix cut off and it carries nothing (wheel_rules.q_prefix)
            q@, qo@, qok@ the same prefix is a jump: the state goes under qokar first (wheel_rules.q_aim; one of
                          the places 52, 53, 54 of the row, the scribe's choice, the reader's reading)
  stretch page and line as round_trip.py.
When q    the round trip decides it so: off writes no q but what the prefix's pieces hold; a mark without the jump
          carries nothing, so the round trip leaves it out and the words are written to their length without it (the
          manuscript's q is cut off when it is read); a jump is a step of the cipher and the writer has to make it.
          When he jumps cannot be decided from the text (the reader sees the q and needs no reason), so it is an axis
          and both are tried, the member keeps the better: `shape` he jumps where the manuscript's word has the
          prefix (the q-words of the trip's pages), `stuck` he jumps when the word cannot be written from the turn it
          starts on (wheel_rules.write's jump) and writes the prefix then. `policy` in the record says which held.
Stages    as round_trip.py (sieve 1: `back` of the Latin of TRIP_PAGES pages of language A in the member's shape; sieve
          2: `parsed` of his four pages and samples of A and B, and `parsed_q` / `parsed_other` the same split by
          words starting with q or not, the question of this family; sieve 3 the battery past LEAST_BACK and
          LEAST_PARSED). `lost` is written, not filtered.
Null      the battery's own (the words of a line in another order, same code), as round_trip.py, but NULL_DRAWS = 10
          draws of it, not untwist's 3: with 3 the planted mark member's C stood at z 4.8 and the same text shuffled at
          5.5 (the z of three draws), with 10 the planted at C z 12.1, E z 7.8.
Planted   every part runs its branch's planted member (PLANTED: a prefix of ring 1, a q with the jump, the autokey on
          the plain letter) the whole way once; `control --branch` does it with a prediction and its text shuffled.
Merges    nothing: a bench [X] is written cXh and read as the bench or as its signs, every other unit as it stands.
Not built Z (the last letter by a third program, word_grammar's): every rest program again per base, the cost of a
          batch times the rests. The thread branch has no planted member the control holds for: on one quarter the
          rest's outputs of the first generation (item, sign, run of ring 3 or 4) cut 8 or 9 items, too few for 17
          letters, so a member either loses letters into gaps or, with `near`, writes two letters alike; the members
          that give their Latin back whole lose the letters whose sign the ring lacks (find3, find4: the planted one
          0.13, always the same letters), and the battery does not read that Latin (`control --branch thread`). Its batches
          are listed and counted, no job file. A rest cut by the thread as the prefix is (before, after of ring 3 or
          4) is the axis that could close it, not built here. Batches without `near` neither: no member of either
          branch found there loses less than a quarter of its letters.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py control --branch mark > results/2026-11-21_round_trip_prefix/control_mark_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py cost --batch marknear2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py run --batch marknear2 --part 0 --parts 100 --limit 2 --checkpoint results/2026-11-21_round_trip_prefix/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py jobs --batch marknear2 --parts 100 > round_trip_prefix_mark_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py summary pool/round_trip_prefix_*.json
"""

from __future__ import annotations

import sys
import json
import time
import random
import hashlib
import argparse
import functools
import itertools
import collections
import dataclasses
from pathlib import Path

import numpy as np

from box import job
from vm2 import core
from box import report
from box import sources
from box.wheel import cut
from vm2 import lattices
from box.wheel import knife
from box.wheel import dialing
from box.battery import decrypt
from analysis.slovo import untwist
from box.language import bench_seam as bs
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import round_trip as rt
from bruteforcers.short_programs import bench_sieve as bz
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import instructions as ins

JOB = "round_trip_prefix"
FORMAT = "round_trip_prefix 1"
LISTED = "round_trip_prefix.json"
MARK = "mark"
THREAD = "thread"
BRANCHES = (MARK, THREAD)
PREFIX_RING = 1
REST_RINGS = (3, 4)
PREFIX_CUTS = ("item", "sign", "before", "unitbefore")
REST_OUTPUTS = st.OUTPUTS
NEAR = "near"
GAPS = {"": "middle", NEAR: "nearest"}
STEPS_OF_BATCH = {f"{THREAD}{gap}{a}{b}": (gap, a, b) for gap in (NEAR, "") for a in (1, 2) for b in (1, 2)}
MARKS_OF_BATCH = {f"{MARK}{gap}{n}": (gap, n) for gap in (NEAR, "") for n in (2, 3, 4)}
UNLISTED = (f"{THREAD}{NEAR}22", f"{THREAD}22")
BATCHES = tuple(batch for batch in (*MARKS_OF_BATCH, *STEPS_OF_BATCH) if batch not in UNLISTED)
KEPT = (f"{MARK}{NEAR}2", f"{MARK}2", f"{THREAD}{NEAR}11", f"{THREAD}11")
MARK_KINDS = {"whole": cut.WHOLE, "head": dialing.HEAD, "tail": dialing.TAIL}
LETTER_DISCS = (3, 4)
FAMILY = 0
SHAPE = "shape"
STUCK = "stuck"
JUMPS = {"q": ("q",), "qo": ("q", "o"), "qok": ("q", "o", "k")}
Q_AXIS = ((None, False),) + tuple((prefix, aim) for prefix in wr.Q_PREFIXES for aim in (False, True))
TEXTS = rt.TEXTS
BATTERY_TEXT = rt.BATTERY_TEXT
LEAST_BACK = rt.LEAST_BACK
LEAST_PARSED = rt.LEAST_PARSED
LEAST_Z = rt.LEAST_Z
PARSED_STEPS = rt.PARSED_STEPS
DECIDING = rt.DECIDING
UNPARSED_SHOWN = rt.UNPARSED_SHOWN
TOP_SHOWN = 40
WORDS_SHOWN = 60
FEW_MEMBERS = 5
DRAW_SEED = 21110
NULL_DRAWS = 10
PLANTED = {
    MARK: "mark.near|q1|dr4.17|hr3.30|pr4.14.tail|rr4.33.tail|aim:plain.q1,q:qo@|page",
    THREAD: "thread.near|q3+thread1+before|q3+find4+item|none|f2|aim:plain.q1,q:qo@|page",
}
PREDICTION = f"""\
Prediction (written before the run):
  planted   the planted member (a prefix of ring 1, qo as a jump under qokar, the beak set on the plain letter after
            every letter) gives back at least {LEAST_BACK} of its letters, reads its own text in the manuscript's shapes
            whole (about 1.00 of the words, its qo-words among them) and the battery reads its Latin: C and E over the
            words of a line in another order by z >= {LEAST_Z}, the Latin legible. Its text with the words of every page
            shuffled does not stand (the state the word before left is gone).
  family    most members do not give their Latin back. Of those that do, the prefix of ring 1 reads more of the
            q-words than the first generation (none read qokaiin, qodaiin, qotaiin): with q off only where the prefix
            cuts q, qo or qok out of qokar, with q as a mark or a jump wherever the rest after the prefix is written.
            Whether any member reads half of his four pages, and what the battery says of it, is not expected
            either way; C and E a little above the null are the seam."""


def main() -> None:
    args = parse_args()
    {"list": write_list, "run": run, "jobs": jobs, "summary": summary, "control": control, "cost": cost}[args.command](args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help=f"the bases of every batch into scripts/{LISTED}")
    runner = commands.add_parser("run", help="a part of a batch's bases, every member of each")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first bases of the part (a probe of the time)")
    runner.add_argument("--base", action="append", default=[], help="these bases of the batch instead of a part of its list (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    lines = commands.add_parser("jobs", help="the job lines of a batch")
    lines.add_argument("--parts", type=int, required=True)
    reader = commands.add_parser("summary", help="over the checkpoints of finished jobs: the funnel, the q-words, the best, the battery")
    reader.add_argument("files", nargs="+")
    checker = commands.add_parser("control", help="a branch's planted member the whole way, and its text shuffled")
    checker.add_argument("--branch", choices=BRANCHES, required=True)
    checker.add_argument("--null-draws", type=int, default=NULL_DRAWS, help="the battery's nulls (z from so many draws)")
    timer = commands.add_parser("cost", help="seconds a member by stage on this machine, over bases spread over a batch")
    timer.add_argument("--bases", type=int, default=3)
    timer.add_argument("--members", type=int, default=0, help="only so many members of a base, spread over its list (0: all)")
    for command in (runner, lines, timer):
        command.add_argument("--batch", choices=BATCHES, required=True)
    for command in (runner, timer):
        command.add_argument("--seed", type=int, default=DRAW_SEED)
        command.add_argument("--null-draws", type=int, default=NULL_DRAWS)
    return parser.parse_args()


def write_list(args: argparse.Namespace) -> None:
    """The bases of every batch counted; those of KEPT (the batches with job files) into scripts/LISTED, the rest enumerated where run."""
    batches, counts = enumerated()
    path = Path(__file__).resolve().parents[2] / LISTED
    kept = {batch: batches[batch] for batch in KEPT}
    path.write_text(json.dumps({"listing": listing_registration(), "counts": counts, "batches": kept}, indent=0) + "\n")
    for batch, bases in batches.items():
        members = len(bases) * len(member_rules(branch_of(batch)))
        print(f"{batch}: {len(bases)} bases, {len(member_rules(branch_of(batch)))} members each, {members} members")
    for key, value in counts.items():
        print(f"  {key}: {value}")


def branch_of(batch: str) -> str:
    return MARK if batch in MARKS_OF_BATCH else THREAD


def enumerated(wanted: tuple[str, ...] = BATCHES) -> tuple[dict[str, list[str]], dict[str, int]]:
    """
    The bases of the wanted batches (module, Member), one per distinct book within a batch, and how many fell where;
    with every batch also the candidates of UNLISTED counted (thread22: a prefix and a rest of two steps each, three
    quarters of a million pairs).
    """
    counts: collections.Counter = collections.Counter()
    batches: dict[str, list[str]] = {batch: [] for batch in wanted}
    seen: set[str] = set()
    if wanted == BATCHES:
        for batch in UNLISTED:
            counts[f"{batch}: candidates, not listed"] = len(thread_names((STEPS_OF_BATCH[batch],)))
    marks = [name for gap in GAPS if any(MARKS_OF_BATCH.get(batch, ("?",))[0] == gap for batch in wanted) for name in mark_names(gap)]
    threads = thread_names(tuple(steps for batch, steps in STEPS_OF_BATCH.items() if batch in wanted))
    candidates = [name for name in marks + threads if batch_of(name) in batches]
    progress = report.Progress(report.job_name(), total=len(candidates), part="list", unit="base")
    for k, name in enumerate(candidates):
        bound = bound_named(name)
        batch = batch_of(name)
        if not writes_both_roles(bound):
            counts[f"{batch}: a role writes nothing"] += 1
        elif writes_plain_text(bound):
            counts[f"{batch}: a role writes the plain text"] += 1
        else:
            mark = batch_of(name) + st.fingerprint(bound.books[FAMILY]) + ("" if bound.places is None else hashlib.sha256(bound.places[FAMILY].tobytes()).hexdigest())
            if mark in seen:
                counts[f"{batch}: the same book"] += 1
            else:
                seen.add(mark)
                batches[batch].append(name)
                counts[f"{batch}: bases"] += 1
        if k % 200 == 0:
            progress.advance(min(200, len(candidates) - k), name)
    progress.finish()
    return batches, dict(sorted(counts.items()))


def writes_both_roles(bound: wr.Bound) -> bool:
    """Some turn writes some letter as a first letter and some letter as a later one."""
    book = bound.books[FAMILY]
    return bool((book[:, :, 0] >= 0).any() and (book[:, :, 1] >= 0).any())


def writes_plain_text(bound: wr.Bound) -> bool:
    """A role writes every letter as its own sign of the row (steps.identity): it copies the plain text."""
    book = bound.books[FAMILY]
    return any(st.identity(world().composer.wheel, book[:, :, role : role + 1]) for role in range(wr.ROLES))


def mark_names(gap: str = "") -> list[str]:
    """Every mark base of a rule of the gap (module, Member), fewer distinct marks first."""
    out = []
    for quarter in range(1, 5):
        for disc in LETTER_DISCS:
            other = REST_RINGS[0] if disc == REST_RINGS[1] else REST_RINGS[1]
            mine, theirs = disc_markers(disc), disc_markers(other)
            for dial, hold, prefix, rest in itertools.product(mine, theirs, mine, mine + theirs):
                for prefix_kind, rest_kind in itertools.product(MARK_KINDS, MARK_KINDS):
                    out.append((len({dial, hold, prefix, rest}), mark_name(gap, quarter, dial, hold, prefix, prefix_kind, rest, rest_kind)))
    return [name for _, name in sorted(out, key=lambda row: row[0])]


@functools.cache
def disc_markers(ring: int) -> tuple[knife.Marker, ...]:
    return tuple(marker for marker in knife.markers() if marker.ring == ring)


def mark_name(gap: str, quarter: int, dial: knife.Marker, hold: knife.Marker, prefix: knife.Marker, prefix_kind: str, rest: knife.Marker, rest_kind: str) -> str:
    return f"{token(MARK, gap)}|q{quarter}|d{marker_id(dial)}|h{marker_id(hold)}|p{marker_id(prefix)}.{prefix_kind}|r{marker_id(rest)}.{rest_kind}"


def token(branch: str, gap: str) -> str:
    """The first part of a base's name: the branch, and `.near` under the rule of the gap `nearest`."""
    return branch + (f".{gap}" if gap else "")


def token_of(name: str) -> tuple[str, str]:
    """
    The branch and the rule of the gap of a base's name.

    Raises:
        ValueError: A name of neither branch.
    """
    branch, _, gap = name.split("|", 1)[0].partition(".")
    if branch not in BRANCHES or gap not in GAPS:
        raise ValueError(f"a base is {MARK}|..., {THREAD}|... or either with .{NEAR}, not {name!r}")
    return branch, gap


def marker_id(marker: knife.Marker) -> str:
    return f"r{marker.ring}.{marker.place}"


@functools.cache
def marker_of(name: str) -> knife.Marker:
    ring, place = name.removeprefix("r").split(".")
    found = [m for m in knife.markers() if m.ring == int(ring) and m.place == int(place)]
    if len(found) != 1:
        raise ValueError(f"no single mark r{ring}.{place} among box.wheel.knife.markers()")
    return found[0]


def thread_names(steps: tuple[tuple[str, int, int], ...] = tuple(STEPS_OF_BATCH.values())) -> list[str]:
    """Every thread base (module, Member) of the gap and steps of prefix and rest: prefix x rest x operation x family on one quarter."""
    out = []
    prefixes = prefix_programs()
    rests = rest_programs()
    for (gap, a, b) in steps:
        for prefix in prefixes:
            if len(prefix.steps) != a:
                continue
            for rest in rests:
                if len(rest.steps) != b or rest.input != prefix.input:
                    continue
                for op in rt.operations_of(rest):
                    for family in wr.FAMILIES:
                        out.append(f"{token(THREAD, gap)}|{prefix.name}|{rest.name}|{op}|f{family}")
    return out


@functools.cache
def prefix_programs() -> tuple[st.Program, ...]:
    """Programs of 1 or 2 steps on one quarter whose thread ends on ring 1, with the prefix's cuts."""
    composer = world().composer
    out = []
    for program in st.programs(2, outputs=PREFIX_CUTS):
        if program.input != "any" and ends_on(composer, program) == (PREFIX_RING,):
            out.append(program)
    return tuple(out)


@functools.cache
def rest_programs() -> tuple[st.Program, ...]:
    """Programs of 1 or 2 steps on one quarter whose output lies on ring 3 or 4 (bench2 at the end: the ring before)."""
    composer = world().composer
    out = []
    for program in st.programs(2, outputs=REST_OUTPUTS):
        if program.input != "any" and ends_on(composer, program) in tuple((ring,) for ring in REST_RINGS):
            out.append(program)
    return tuple(out)


def ends_on(composer: st.Composer, program: st.Program) -> tuple[int, ...]:
    pos = composer.position(program.input, program.steps)
    return tuple(sorted(set(pos.ring[pos.alive & ((pos.item >= 0) | (pos.bench >= 0))].tolist())))


def batch_of(name: str) -> str:
    branch, gap = token_of(name)
    parts = name.split("|")
    if branch == MARK:
        markers = {parts[2][1:], parts[3][1:], parts[4][1:].rsplit(".", 1)[0], parts[5][1:].rsplit(".", 1)[0]}
        return f"{MARK}{gap}{len(markers)}"
    return f"{THREAD}{gap}{len(bz.program_of(parts[1]).steps)}{len(bz.program_of(parts[2]).steps)}"


@functools.cache
def world(gap: str = "") -> bz.World:
    """
    The wheel with the tables of the fixed cuts (the prefix's before, unitbefore) under a rule of the gap, its
    universe and composer; every rule of the gap has the same universe of pieces in the same order.

    Raises:
        ValueError: A rule of the gap whose universe differs (the books of the two could not share the reading).
    """
    wheel = st.Wheel(aim=GAPS[gap], fixed_cuts=True)
    universe = rd.Universe.of(wheel)
    if gap and universe.pieces != world().universe.pieces:
        raise ValueError(f"the wheel of the gap {gap!r} has another universe of pieces")
    benches = np.array(sorted(wheel.bench_id.values()))
    plain = np.array([k for k, piece in enumerate(universe.pieces) if piece[0] in st.GALLOWS])
    return bz.World(st.Composer(wheel), universe, benches, plain)


@functools.cache
def piece_ids() -> dict[tuple[str, ...], int]:
    return {piece: k for k, piece in enumerate(world().universe.pieces)}


def bound_named(name: str) -> wr.Bound:
    """
    The base's two books side by side (role 0 the prefix, role 1 the rest; wheel_rules, Roles) as a bound of one family.

    Raises:
        ValueError: A name of neither branch, or a mark cutting a piece the universe lacks.
    """
    branch, gap = token_of(name)
    parts = name.split("|")
    if branch == MARK:
        book, places = mark_book(parts, gap), None
    else:
        book, places = thread_book(parts, gap)
    universe = world().universe
    return wr.Bound(
        name,
        [book],
        1,
        wr.ROLES,
        [np.zeros(book.size, dtype=np.int64)],
        {},
        tuple(universe.pieces),
        places,
        wr.ROLES,
    )


def thread_book(parts: list[str], gap: str) -> tuple[np.ndarray, list[np.ndarray]]:
    """[68, 17, 2] the prefix's and the rest's books of the family, and where each piece lies (aim:place)."""
    _, prefix, rest, op, family = parts
    family = int(family[1:])
    books, places = zip(role_book(prefix, rt.NONE, family, gap), role_book(rest, op, family, gap))
    return np.ascontiguousarray(np.concatenate(books, axis=2)), [np.ascontiguousarray(np.concatenate(places, axis=2))]


@functools.cache
def role_book(name: str, op: str, family: int, gap: str = "") -> tuple[np.ndarray, np.ndarray]:
    """
    A program's book of one family [68, 17, 1] under an operation and a rule of the gap, and where its pieces lie
    (aim:place).

    Raises:
        ValueError: An operation the program does not take (round_trip.operations_of; a prefix takes none).
    """
    program = bz.program_of(name)
    composer = world(gap).composer
    if op != rt.NONE and op not in rt.operations_of(program):
        raise ValueError(f"{name}: the operation is one of {rt.operations_of(program)}")
    book = ins.book_of(composer, program, op) if op == bz.SIGN_BENCH else composer.codebook(program, rt.GAP)
    book = rd.trimmed(np.ascontiguousarray(book[wr.family_slice(family)]), 1)[:, :, :1]
    return np.ascontiguousarray(book), np.ascontiguousarray(wr.piece_places(composer, program)[family][:, :, :1])


def mark_book(parts: list[str], gap: str = "") -> np.ndarray:
    """
    [68, 17, 2] per place T of the holding mark and letter: the prefix cut out of ring 1 and the rest cut out of the
    other turning ring when the dial lies on the letter's sign of the quarter (module, Member: mark).

    Raises:
        ValueError: A piece the universe lacks.
    """
    _, quarter, dial, hold, prefix, rest = parts
    quarter = int(quarter[1:])
    dial, hold = marker_of(dial[1:]), marker_of(hold[1:])
    prefix_marker, prefix_kind = prefix[1:].rsplit(".", 1)
    rest_marker, rest_kind = rest[1:].rsplit(".", 1)
    prefix_marker, rest_marker = marker_of(prefix_marker), marker_of(rest_marker)
    letters = np.arange(st.NP) + st.QUARTER * (quarter - 1)
    book = np.full((wr.FAMILY, st.NP, wr.ROLES), -1, dtype=np.int64)
    first = cut_table(knife.Knife(prefix_marker, PREFIX_RING), prefix_kind, dial, None, bool(gap))
    book[:, :, 0] = first[letters, 0][None, :]
    if rest_marker.ring == dial.ring:
        table = cut_table(knife.Knife(rest_marker, hold.ring), rest_kind, dial, hold, bool(gap))
        book[:, :, 1] = table[letters, :].T
    else:
        table = cut_table(knife.Knife(rest_marker, dial.ring), rest_kind, hold, dial, bool(gap))
        book[:, :, 1] = table[:, letters]
    return book


@functools.cache
def cut_table(blade: knife.Knife, kind: str, marker_dial: knife.Marker, ring_dial: knife.Marker | None, nearest: bool = False) -> np.ndarray:
    """dialing.table by signs as piece ids of the universe, -1 where nothing is cut."""
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    table = dialing.table(blade, MARK_KINDS[kind], rule, marker_dial, ring_dial, nearest)
    ids = piece_ids()
    missing = {piece for row in table for piece in row if piece is not None and piece not in ids}
    if missing:
        raise ValueError(f"{blade.describe()} {kind}: pieces the universe lacks: {sorted(missing)[:5]}")
    return np.array([[-1 if piece is None else ids[piece] for piece in row] for row in table], dtype=np.int64)


@functools.cache
def member_rules(branch: str) -> tuple[tuple[wr.Rules, str], ...]:
    """The rules, each with every q of the axis, and stretches of every member of a base (module, Member: rules)."""
    rules = [one for one, stretch in rt.member_rules() if stretch == rt.STRETCHES[0]]
    if branch == MARK:
        rules = [one for one in rules if one.aim != wr.AIM_PLACE]
    return tuple(
        (dataclasses.replace(one, q_prefix=prefix, q_aim=aim), stretch)
        for one in rules
        for prefix, aim in Q_AXIS
        for stretch in rt.STRETCHES
    )


def member_name(base: str, rules: wr.Rules, stretch: str) -> str:
    return f"{base}|{rules.name}|{stretch}"


def member_named(name: str) -> tuple[str, wr.Rules, str]:
    base, rules, stretch = name.rsplit("|", 2)
    if stretch not in rt.STRETCHES:
        raise ValueError(f"a member is base|rules|stretch, not {name!r}")
    return base, wr.rules_named(rules), stretch


def run(args: argparse.Namespace) -> None:
    reg = registration()
    branch = branch_of(args.batch)
    if args.base:
        wrong = [base for base in args.base if batch_of(base) != args.batch]
        if wrong:
            raise ValueError(f"bases of another batch than {args.batch}: {wrong}")
        listed = mine = list(args.base)
    else:
        listed = listed_bases(args.batch)
        mine = listed[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    trial = Trial(args.seed, args.null_draws)
    members = member_rules(branch)
    print(sources.banner(bs.manuscript_words("pages")[0][0]), flush=True)
    print(f"{JOB} {FORMAT} registration {reg[:16]}; batch {args.batch}: {len(listed)} bases, {len(members)} members each; part {args.part}/{args.parts}: {len(mine)} bases", flush=True)
    print(trial.describe(), flush=True)
    print(PREDICTION, flush=True)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = rt.load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "seed": args.seed,
        "batch": args.batch,
        "listed": len(listed),
        "part": args.part,
        "parts": args.parts,
        "planted": None,
        "members": {},
        "tokens": trial.tokens(),
        "parsed_by": {},
        "finished": False,
    }

    def checkpoint() -> None:
        if path is None:
            return

        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        if args.job is not None:
            job.push_checkpoint_bytes(report.job_name(path), data, force=True)

    names = [member_name(base, rules, stretch) for base in mine for rules, stretch in members]
    progress = report.Progress(
        report.job_name(path) if path else report.job_name(),
        total=1 + len(names),
        part="members",
        unit="member",
        done=int(record["planted"] is not None) + sum(1 for name in names if name in record["members"]),
        checkpoint=checkpoint,
    )
    started = time.time()
    if record["planted"] is None:
        record["planted"] = trial.planted(PLANTED[branch])
        progress.advance(1, "planted")
    print(f"planted {PLANTED[branch]}: {record_line(record['planted'])}", flush=True)
    for base in mine:
        for rules, stretch in members:
            name = member_name(base, rules, stretch)
            if name in record["members"]:
                continue

            one, parsed = trial.member(base, rules, stretch)
            record["members"][name] = one
            for form in parsed:
                record["parsed_by"][form] = record["parsed_by"].get(form, 0) + 1
            progress.advance(1, name)
        print(base_line(base, record["members"]) + f"; {time.time() - started:.0f} s", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(f"{len(mine)} bases of the part, {time.time() - started:.0f} s here; peak {rt.peak_mb()} MB", flush=True)


def base_line(base: str, members: dict[str, dict]) -> str:
    rows = [one for name, one in members.items() if name.startswith(base + "|")]
    trip = [one for one in rows if one["back"] >= LEAST_BACK]
    best = max(trip, key=lambda one: one["parsed"]["pages"], default=None)
    told = "" if best is None else f" (q-words {best['parsed_q']['pages']:.3f}, the rest {best['parsed_other']['pages']:.3f})"
    return f"{base}: {len(trip)} of {len(rows)} members give their Latin back, the best of them reads {0.0 if best is None else best['parsed']['pages']:.3f} of his pages{told}, {sum(one['battery'] is not None for one in rows)} through the battery"


def record_line(one: dict) -> str:
    def shares(key: str) -> str:
        return "-" if one[key] is None else " / ".join(f"{one[key][text]:.3f}" for text in TEXTS)

    battery = "-" if one["battery"] is None else ", ".join(f"{key} {one['battery'][key][0]:.3f} z {one['battery'][key][1]:.1f}" for key in DECIDING)
    return f"back {one['back']:.3f} ({one['policy']}), lost {one['lost']:.3f}; parsed (pages / A / B) {shares('parsed')}, q-words {shares('parsed_q')}, the rest {shares('parsed_other')}; battery {battery}"


def jobs(args: argparse.Namespace) -> None:
    """The job lines of a batch in --parts parts; a name carries the batch."""
    for part in range(args.parts):
        print(f"{JOB}: run --batch {args.batch} --part {part} --parts {args.parts} --job {JOB}_{args.batch}_{part:04d}")


def summary(args: argparse.Namespace) -> None:
    """Over the checkpoints, one at a time: the funnel by q, the q-words, the best by parse, the battery, the words."""
    funnel: collections.Counter = collections.Counter()
    by_q: collections.Counter = collections.Counter()
    best: list[tuple[float, str, dict]] = []
    best_q: list[tuple[float, str, dict]] = []
    judged: list[tuple[str, dict]] = []
    tokens: dict[str, int] = {}
    parsed_by: collections.Counter = collections.Counter()
    planted: list[dict] = []
    unfinished = 0
    for name in args.files:
        record = json.loads(Path(name).read_bytes())
        unfinished += not record.get("finished")
        tokens = tokens or record["tokens"]
        parsed_by.update(record["parsed_by"])
        if record.get("planted") is not None:
            planted.append(record["planted"])
        for member, one in record["members"].items():
            q = q_of(member)
            funnel["members"] += 1
            by_q[(q, "members")] += 1
            if one["back"] < LEAST_BACK:
                continue

            funnel["give their Latin back"] += 1
            by_q[(q, "back")] += 1
            by_q[(q, "q-words 0.5")] += one["parsed_q"]["pages"] >= 0.5
            for least in PARSED_STEPS:
                funnel[f"read at least {least} of his pages"] += one["parsed"]["pages"] >= least
            if one["battery"] is not None:
                funnel["through the battery"] += 1
                judged.append((member, one))
            best = sorted(best + [(rt.parse_rank(one), member, one)], key=lambda row: -row[0])[:TOP_SHOWN]
            best_q = sorted(best_q + [(one["parsed_q"]["pages"], member, one)], key=lambda row: -row[0])[:TOP_SHOWN // 2]
    print(f"{len(args.files)} checkpoints ({unfinished} unfinished)")
    print("the funnel:")
    for key in ("members", "give their Latin back", *(f"read at least {least} of his pages" for least in PARSED_STEPS), "through the battery"):
        print(f"  {key}: {funnel[key]}")
    print("by q (members / give their Latin back / of those read at least half the q-words of his pages):")
    for prefix, aim in Q_AXIS:
        q = q_label(prefix, aim)
        print(f"  {q:5s} {by_q[(q, 'members')]} / {by_q[(q, 'back')]} / {by_q[(q, 'q-words 0.5')]}")
    if planted:
        held = sum(rt.planted_holds(one) for one in planted)
        print(f"the planted text the whole way: holds in {held} of {len(planted)} parts; the first: {record_line(planted[0])}")
        print(f"  it reads: {planted[0]['latin']}")
    print(f"the best {len(best)} of the members that give their Latin back, by the words read (mean of pages / A / B):")
    for _, member, one in best:
        print(f"  {member}: {record_line(one)}")
    print(f"the best {len(best_q)} by the q-words of his pages read:")
    for _, member, one in best_q:
        print(f"  {member}: {record_line(one)}")
    print(f"the battery ({len(judged)} members), by the lower of the z of C and E against the words of a line in another order:")
    for member, one in sorted(judged, key=lambda row: -rt.lower_z(row[1])):
        print(f"  {member}: {record_line(one)}")
        print(f"    reads: {one['latin'][:120]}")
    passed = funnel["give their Latin back"]
    none = sorted((form for form in tokens if not parsed_by[form]), key=lambda form: -tokens[form])
    few = sorted((form for form in tokens if 0 < parsed_by[form] <= FEW_MEMBERS), key=lambda form: -tokens[form])
    print(f"words of the texts no member that gives its Latin back reads ({len(none)} of {len(tokens)} forms, {sum(tokens[f] for f in none)} of {sum(tokens.values())} words; the commonest {WORDS_SHOWN}):")
    print("  " + ", ".join(f"{form} {tokens[form]}" for form in none[:WORDS_SHOWN]))
    print(f"words only 1 to {FEW_MEMBERS} of the {passed} members read ({len(few)} forms; form, words, members):")
    print("  " + ", ".join(f"{form} {tokens[form]} {parsed_by[form]}" for form in few[:WORDS_SHOWN]))
    q_forms = sorted((form for form in tokens if form.startswith("q")), key=lambda form: -tokens[form])
    print(f"the q-words of the texts and how many members that give their Latin back read them (the commonest {WORDS_SHOWN}):")
    print("  " + ", ".join(f"{form} {tokens[form]} {parsed_by[form]}" for form in q_forms[:WORDS_SHOWN]))


def q_of(member: str) -> str:
    rules = wr.rules_named(member.rsplit("|", 2)[1])
    return q_label(rules.q_prefix, rules.q_aim)


def q_label(prefix: str | None, aim: bool) -> str:
    return "off" if prefix is None else prefix + ("@" if aim else "")


def control(args: argparse.Namespace) -> None:
    """Command control (module, Planted): the branch's planted member the whole way, then its text shuffled."""
    began = time.time()
    trial = Trial(DRAW_SEED, args.null_draws)
    planted = PLANTED[args.branch]
    base, rules, stretch = member_named(planted)
    print(f"{JOB} {FORMAT} registration {registration()[:16]}; control of the branch {args.branch}, the battery against {args.null_draws} draws of its null", flush=True)
    print(trial.describe(), flush=True)
    print(PREDICTION, flush=True)
    print(f"planted member: {planted}", flush=True)
    print(f"  {describe_base(base)}; rules {rules.name}, stretch {stretch}", flush=True)
    progress = report.Progress(report.job_name(), total=2, part="control", unit="path")
    one = trial.planted(planted)
    progress.advance(1, "planted")
    print(f"(a) the planted text: {record_line(one)}", flush=True)
    print(f"    the battery: {one['battery']}", flush=True)
    print(f"    it reads: {one['latin']}", flush=True)
    print(f"    its first line of his pages' shape: {one['sample']}", flush=True)
    print(f"    {one['seconds']}", flush=True)
    mixed = trial.planted(planted, shuffled=True)
    progress.advance(1, "shuffled")
    progress.finish()
    print(f"(b) the same text, the words of every page shuffled: {record_line(mixed)}", flush=True)
    print(f"    the battery: {mixed['battery']}", flush=True)
    print(f"    it reads: {mixed['latin']}", flush=True)
    stands = mixed["battery"] is not None and rt.lower_z(mixed) >= LEAST_Z
    checks = {
        f"back {one['back']:.3f} >= {LEAST_BACK}": one["back"] >= LEAST_BACK,
        f"parsed his pages' shape {one['parsed']['pages']:.3f} >= 0.95": one["parsed"]["pages"] >= 0.95,
        f"its q-words parsed {one['parsed_q']['pages']:.3f} >= 0.95": one["parsed_q"]["pages"] >= 0.95,
        f"the battery reads it: C and E z >= {LEAST_Z}": rt.planted_holds(one),
        "shuffled: C and E do not both stand": not stands,
    }
    for check, holds in checks.items():
        print(f"  {'ok  ' if holds else 'FAIL'} {check}")
    print(f"control {'holds' if all(checks.values()) else 'DOES NOT HOLD'}")
    print(f"{time.time() - began:.0f} s on one core; peak {rt.peak_mb()} MB")


def describe_base(base: str) -> str:
    branch, gap = token_of(base)
    parts = base.split("|")
    told = "; a line or thread in a gap takes the nearer item" if gap else "; a line or thread in a gap writes nothing"
    if branch == THREAD:
        prefix, rest = bz.program_of(parts[1]), bz.program_of(parts[2])
        return f"prefix: {prefix.describe()}; rest: {rest.describe()}; operation {parts[3]}, beak's family {parts[4]}{told}"
    dial, hold = marker_of(parts[2][1:]), marker_of(parts[3][1:])
    prefix, prefix_kind = parts[4][1:].rsplit(".", 1)
    rest, rest_kind = parts[5][1:].rsplit(".", 1)
    rest_marker = marker_of(rest)
    cut_ring = hold.ring if rest_marker.ring == dial.ring else dial.ring
    return (
        f"the letter's sign in quarter {parts[1][1:]} sets {dial.describe()}; {hold.describe()} holds the state; "
        f"prefix: {prefix_kind} of ring 1 under {marker_of(prefix).describe()}; rest: {rest_kind} of ring {cut_ring} under {rest_marker.describe()}{told}"
    )


def cost(args: argparse.Namespace) -> None:
    """Seconds a member by stage on this machine: members of bases spread evenly over the batch."""
    trial = Trial(args.seed, args.null_draws)
    listed = listed_bases(args.batch)
    members = member_rules(branch_of(args.batch))
    chosen = members if not args.members else members[:: max(1, len(members) // args.members)][: args.members]
    sample = listed[:: max(1, len(listed) // args.bases)][: args.bases]
    progress = report.Progress(report.job_name(), total=len(sample) * len(chosen), part="cost", unit="member")
    spent: collections.defaultdict = collections.defaultdict(list)
    reached = collections.Counter()
    for base in sample:
        for rules, stretch in chosen:
            one, _ = trial.member(base, rules, stretch)
            for stage, seconds in one["seconds"].items():
                spent[stage].append(seconds)
            reached["trip"] += 1
            reached["parse"] += one["parsed"] is not None
            reached["battery"] += one["battery"] is not None
            progress.advance(1, base)
        print(f"{base}: {reached['trip']} members tried, {reached['parse']} gave their Latin back, {reached['battery']} through the battery", flush=True)
    progress.finish()
    tried = len(sample) * len(chosen)
    for stage in ("trip", "parse", "battery"):
        seconds = spent.get(stage, [])
        print(f"  {stage}: {reached[stage]} of {tried} members, mean {np.mean(seconds) if seconds else 0:.3f} s, most {max(seconds, default=0):.3f} s")
    total = sum(sum(seconds) for seconds in spent.values()) / max(1, tried)
    print(f"a member {total:.3f} s on average; the batch {len(listed)} bases, {len(listed) * len(members)} members, {len(listed) * len(members) * total / 3600:.0f} core-hours; a base {len(members) * total / 60:.1f} min; peak {rt.peak_mb()} MB")


def listed_bases(batch: str) -> list[str]:
    """The bases of a batch: out of the code bundle's list when this code made it, else enumerated here."""
    try:
        listing = json.loads(job.bundle_file(LISTED).read_text())
    except FileNotFoundError:
        listing = {}
    if listing.get("listing") == listing_registration() and batch in listing["batches"]:
        return listing["batches"][batch]

    print(f"{LISTED} does not hold this code's list of {batch}: the batch is enumerated here", file=sys.stderr, flush=True)
    return enumerated((batch,))[0][batch]


def listing_registration() -> str:
    """What a kept list holds for: the wheel's reading, the code that makes the books, the family's format."""
    code = b"".join(Path(module.__file__).read_bytes() for module in (st, ins, dialing, knife, cut))
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


def registration() -> str:
    modules = (st, ins, wr, bs, bz, rt, untwist, decrypt, dialing, knife, cut)
    code = b"".join(Path(module.__file__).read_bytes() for module in modules) + Path(__file__).read_bytes()
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


@functools.cache
def forms(which: str) -> tuple[tuple[str, tuple[tuple[str, ...], ...]], ...]:
    """The written forms of a text, a page its lines: the trip's pages of language A (round_trip.trip_shape) or a text read back."""
    if which != "trip":
        return tuple((page, tuple(tuple(word.written for word in line) for line in lines)) for page, lines in rt.manuscript(which))
    pages: dict[str, list[tuple[str, ...]]] = {}
    for line in bs.manuscript(rt.TRIP_LANGUAGE):
        pages.setdefault(line[0][1], []).append(tuple(written for written, _ in line))
    items = list(pages.items())
    chosen = items[:: len(items) // rt.TRIP_PAGES][: rt.TRIP_PAGES]
    return tuple((page, tuple(lines)) for page, lines in chosen)


@functools.cache
def q_cut_of(written: str, prefix: str) -> tuple[str, ...]:
    """The units of the q prefix a written word starts with in every spelling (wheel_rules.strip_q), () if none."""
    chains = lattices.chains_of_spellings((written,), bench_units=True)
    n = [wr.q_prefix_length(chain, prefix) for chain in chains]
    if min(n) == 0:
        return ()
    return tuple(unit[0][0][0] for unit in chains[0][: n[0]])


@functools.cache
def shape_for(which: str, prefix: str | None, cut_given: bool) -> tuple[bz.Shape, bz.Cuts | None]:
    """
    A text's shape as a member writes it (module, When q): the lengths in units without the q prefix the member cuts
    off, and per word the prefix written before it when the jump follows the manuscript (cut_given).
    """
    pages, cuts = [], []
    for page, lines in forms(which):
        rows, row_cuts = [], []
        for line in lines:
            cut_here = [q_cut_of(written, prefix) if prefix else () for written in line]
            rows.append(tuple(max(1, bz.length_in_units(written) - len(c)) for written, c in zip(line, cut_here)))
            row_cuts.append(tuple(cut_here))
        pages.append((page, tuple(rows)))
        cuts.append(tuple(row_cuts))
    return bz.Shape(tuple(pages)), (tuple(cuts) if cut_given else None)


def stretched_cuts(cuts: bz.Cuts | None, stretch: str) -> bz.Cuts | None:
    if cuts is None or stretch == "page":
        return cuts
    return tuple((row,) for rows in cuts for row in rows)


def policies(rules: wr.Rules) -> tuple[str, ...]:
    return (SHAPE, STUCK) if rules.q_aim else (SHAPE,)


class Trial:
    """What every member is tried on, built once: the wheel, the Latin and its shapes, the texts read back."""

    def __init__(self, seed: int, null_draws: int) -> None:
        self.world = world()
        self.seed = seed
        self.null_draws = null_draws
        self.books: dict[tuple[str, str, str | None], rt.Book] = {}
        self.bounds: dict[str, wr.Bound] = {}

    def describe(self) -> str:
        texts = "; ".join(f"{text} {len(rt.manuscript(text))} pages, {sum(len(line) for _, lines in rt.manuscript(text) for line in lines)} words" for text in TEXTS)
        trip = forms("trip")
        return (
            f"the round trip: Latin in the shape of {', '.join(page for page, _ in trip)} (language {rt.TRIP_LANGUAGE}, ZL), "
            f"{sum(len(line) for _, lines in trip for line in lines)} words; the texts read back: {texts} (A and B ZL, pages RemoteFox's reading)"
        )

    def tokens(self) -> dict[str, int]:
        return rt.Trial.tokens(self)

    def bound(self, base: str) -> wr.Bound:
        if base not in self.bounds:
            self.bounds = {base: bound_named(base)}
        return self.bounds[base]

    def book(self, text: str, stretch: str, prefix: str | None) -> rt.Book:
        """A text of the manuscript as a member of the stretch reads it, its q prefix cut off, built once."""
        key = (text, stretch, prefix)
        if key not in self.books:
            pages = [(page, [[(lattices.chains_of(word, bench_units=True), word.written) for word in line] for line in lines]) for page, lines in rt.manuscript(text)]
            self.books[key] = rt.Book(self.world, rt.stretched_lines(pages, stretch), prefix)
        return self.books[key]

    def member(self, base: str, rules: wr.Rules, stretch: str) -> tuple[dict, set[str]]:
        """A member through the stages (module, Stages): its record, and the forms it reads when it gives its Latin back."""
        bound = self.bound(base)
        timer = rt.Timer()
        one = self.trip_fields(bound, rules, stretch)
        timer.lap("trip")
        if one["back"] < LEAST_BACK:
            return one | {"seconds": timer.seconds}, set()

        reader = reading_machine(self.world, bound, rules)
        read = {text: self.book(text, stretch, rules.q_prefix).read(reader) for text in TEXTS}
        one |= parse_fields(read)
        timer.lap("parse")
        if one["parsed"][BATTERY_TEXT] >= LEAST_PARSED:
            one |= self.judged(read[BATTERY_TEXT])
            timer.lap("battery")
        return one | {"seconds": timer.seconds}, {form for got in read.values() for form in got.parsed()}

    def trip_fields(self, bound: wr.Bound, rules: wr.Rules, stretch: str) -> dict:
        """Sieve 1 under every policy of the jump (module, When q), the best kept."""
        got = {policy: self.round_trip(bound, rules, stretch, policy) for policy in policies(rules)}
        policy = max(got, key=lambda key: got[key][0])
        back, lost = got[policy]
        return {
            "back": round(back, 4),
            "lost": round(lost, 4),
            "policy": policy,
            "parsed": None,
            "parsed_q": None,
            "parsed_other": None,
            "unparsed": [],
            "battery": None,
            "latin": None,
        }

    def round_trip(self, bound: wr.Bound, rules: wr.Rules, stretch: str, policy: str) -> tuple[float, float]:
        """Stage 1: the share of the letters written that the member reads back with the start of every stretch given, and the share lost."""
        text, starts = self.written(bound, rules, stretch, "trip", policy)
        if not text.lines:
            return 0.0, 1.0

        book = rt.Book(self.world, rt.written_sections(text.lines), rules.q_prefix)
        machine = wr.given_reader(self.world.universe, bound, FAMILY, rules)
        _, words = wr.read_given(book.context, machine, [starts[label] for label in book.labels])
        return bz.letters_back(decrypt.Reading([words]), text), text.lost

    def written(self, bound: wr.Bound, rules: wr.Rules, stretch: str, which: str, policy: str) -> tuple[bz.Text, dict[str, int]]:
        """The member's text of the Latin in a text's shape, a stretch at a time, and the start every stretch was written from."""
        shape, cuts = shape_for(which, rules.q_prefix, rules.q_aim and policy == SHAPE)
        shape = rt.stretched(shape, stretch)
        draw = bz.draw_of(bound, FAMILY, shape, self.seed)
        jump = JUMPS[rules.q_prefix] if rules.q_aim and policy == STUCK else None
        text = bz.written_text(self.world, bound, FAMILY, rules, "page", shape, draw, stretched_cuts(cuts, stretch), jump)
        return text, {page: start for (page, _), start in zip(shape.pages, draw.starts)}

    def judged(self, got: rt.Got) -> dict:
        """Stage 3: the places read through the battery, a line a section."""
        judged = untwist.judged_by_battery(got.by_line(), seed=self.seed, null_draws=self.null_draws)
        return {"battery": judged["battery"], "latin": judged["latin"]}

    def planted(self, name: str, shuffled: bool = False) -> dict:
        """
        The whole path on the planted member's own texts (module, Planted): the round trip as for every member, then its
        Latin written into the shapes of the three texts (its jumps where the manuscript has the prefix) read back and
        judged as the manuscript is.
        """
        base, rules, stretch = member_named(name)
        bound = self.bound(base)
        timer = rt.Timer()
        one = self.trip_fields(bound, rules, stretch)
        timer.lap("trip")
        reader = reading_machine(self.world, bound, rules)
        read = {}
        sample = ""
        for text in TEXTS:
            written, _ = self.written(bound, rules, stretch, text, SHAPE)
            lines = rt.shuffled_by_page(written.lines, random.Random(self.seed)) if shuffled else written.lines
            sample = sample or " ".join(form for form, _ in lines[0])
            read[text] = rt.Book(self.world, rt.written_sections(lines), rules.q_prefix).read(reader)
        one |= parse_fields(read)
        timer.lap("parse")
        one |= self.judged(read[BATTERY_TEXT])
        timer.lap("battery")
        return one | {"sample": sample, "seconds": timer.seconds}


def reading_machine(world_: bz.World, bound: wr.Bound, rules: wr.Rules) -> core.Machine:
    """The member's program in mode `read`: the start of every section and the place under qokar chosen by the reading."""
    return core.Machine(wr.compiled(rules, bound, FAMILY, "read"), world_.universe.world(bound.books[FAMILY]))


def parse_fields(read: dict[str, rt.Got]) -> dict:
    """Stage 2 of a record: the share of words read per text, of its q-words and of the others, the commonest slips."""
    fields = rt.parse_fields(read)
    fields["parsed_q"], fields["parsed_other"] = {}, {}
    for text, got in read.items():
        forms_ = got.book.forms
        q = [word is not None for form, word in zip(forms_, got.words) if form is not None and form.startswith("q")]
        other = [word is not None for form, word in zip(forms_, got.words) if form is None or not form.startswith("q")]
        fields["parsed_q"][text] = round(sum(q) / max(1, len(q)), 4)
        fields["parsed_other"][text] = round(sum(other) / max(1, len(other)), 4)
    return fields


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
