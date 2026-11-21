"""
Every way of using the wheel as a short program with a state, tried as a cipher: the member enciphers Latin and reads
it straight back (does the procedure give its Latin back?), then reads the manuscript back (which words can it write
at all?), and what passes both goes through the battery of tests (does what it reads out of the manuscript stand as
Latin?).

Question  Which procedures with the wheel are ciphers a reader with the same wheel reads back unambiguously, how much of
          the manuscript can each of them have written, and does any of them read the manuscript as a language?
Who said  RemoteFox, 20 Nov 2026 (the wheel agent's chat, ~13:40): "hele takovej napad - co takhle zkusit vzit vsechny
          predstavitelny zpusoby pouziti iterativne, zasifrovat jimi latinu, hned ji zkusit desifrovat a pokud vyleze,
          zkusit to na voynichstine s baterii testu?"; to the wheel agent's plan of three stages: "ok". The same day:
          every brute force ends with the battery of tests (box.battery), "se ma pouzivat pokazdy kdyz zkousime neco
          bruteforcovat". The short program of 1 to 3 steps, the beak aimed at what was written or at the plain letter
          and the turn after a word are his as steps.py and wheel_rules.py quote them.
          Agent (axes of the search, none of them his choice): the thresholds LEAST_BACK (0.95 of the plain letters
          back) and LEAST_PARSED (0.5 of the words of his four pages read); the operations and rules of bench_sieve.py
          as the family; the stretches `page` and `line` as below; the text of the round trip and its shape; the
          sample of the languages A and B (SAMPLE_WORDS); the battery on his four pages.
Family    a member is base | rules | stretch.
  base    a program of steps.programs (1 to 3 steps, one fixed quarter q1..q4, output item, sign or run) x an
          operation x the beak's family f0..f3 (wheel_rules: which beak of which disc is aimed):
            none        the program's own book (gap rule `none`: a turn stands while it writes any letter)
            bench2      the program's own last step (programs that end with it): a gap under the thread writes the
                        row's sign in a bench
            sign_bench  instructions.py: where the hit is `v` or a numbered sign, a bench instead of the piece
          One base per distinct book (the book and where its pieces lie, as bench_sieve.py keeps them); a book that
          writes nothing at any turn is left out.
  rules   wheel_rules.Rules (bench_sieve.state_rules without aim:random, the null of another question): off; the beak
          aimed at the sign just written (8 ways), at where the piece lies (place), at the sign of the plain letter
          just enciphered (plain.q1..q4, plain.same: the autokey on the plain letter); each alone and with one place
          on / back after every word; the turn after a word alone (1, 67, 17 places).
  stretch page  the state runs over a page from one start (the page's setting)
          line  every line starts anew from a start of its own (the line's setting); NOT bench_sieve's `line` (every
                line from the page's start): here the writer draws a start per line and the reader finds one per line
Stages    1 the round trip (sieve 1). Held-out Latin (the plant's text, outside the battery's models) in 17 classes under
            a random key, the plain letters written by the member into the shape of TRIP_PAGES pages of language A
            (their lines, the lengths of their words in units of the wheel; bench_sieve.written_text: no filler, no
            slips of the scribe; a letter the member cannot write at the turn is left out and counted as `lost`), and
            read back by the same program with the start of every stretch given (the reader holds the key):
            `back` = the share of the letters written that come back, in their places. A member under LEAST_BACK
            does not tell its letters apart: it stops here.
          2 the manuscript read back (sieve 2). The member's program reads the manuscript, the start of every stretch
            chosen by the reading (Viterbi over the 68 places: for `page` the best of every start, for `line` every
            line its own); a word it cannot write anywhere is a slip. `parsed` = the share of words read on his four
            pages (RemoteFox's reading; box.sources), on a sample of Currier's language A and of B (ZL); `unparsed` =
            the 20 commonest slips over the three. The words of the manuscript with every reading they have
            (lattices.chains_of, bench units too: cth is the bench [t] or the signs as written).
          3 the battery (only past LEAST_BACK and LEAST_PARSED on his four pages): the places of the row read, a line
            of the manuscript a section, a word its places, a slip None, through untwist.judged_by_battery
            (decrypt.measure, null `words`, one key for the book, no order of the alphabet assumed: the solver B
            finds the letters of the places). `battery` = its tests, `latin` = what its solver reads.
Null      the battery's own (the words of a line in another order, same code). The manuscript stands over it by ~0.07
          bits a symbol with no rule (the seam): a small positive C or E is no finding. C and E decide; d1 (z nan,
          nulls alike) and d2 (negative even for true text) are kept but not read.
Planted   every part runs the whole path once on a text written by PLANTED (a member that passes the round trip) in
          the shapes of the three texts, its own Latin under the same key: `planted` in the checkpoint, the same
          fields. The command `control` does it with a prediction, and with the planted text shuffled.
Merges    nothing: a bench [X] is written cXh and read as the bench or as its signs, every other unit as it stands.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py control > results/2026-11-20_round_trip/control_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py cost --steps 1,2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py run --steps 1,2 --part 0 --parts 5000 --limit 5 --checkpoint results/2026-11-20_round_trip/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py jobs --steps 1,2 --parts 300 > round_trip_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py summary pool/round_trip_*.json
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
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from vm2 import core
from box import report
from box import sources
from vm2 import lattices
from box.battery import decrypt
from analysis.slovo import untwist
from box.language import bench_seam as bs
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import bench_sieve as bz
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import instructions as ins

JOB = "round_trip"
FORMAT = "round_trip 1"
LISTED = "round_trip.json"
GAP = "none"
NONE = "none"
STRETCHES = ("page", "line")
TEXTS = ("pages", "A", "B")
BATTERY_TEXT = "pages"
SAMPLED = ("A", "B")
SAMPLE_WORDS = 1000
TRIP_LANGUAGE = "A"
TRIP_PAGES = 3
LEAST_BACK = 0.95
LEAST_PARSED = 0.5
PARSED_STEPS = (0.1, 0.3, 0.5, 0.8)
DECIDING = ("C_latin", "E_covered")
LEAST_Z = 5.0
UNPARSED_SHOWN = 20
FEW_MEMBERS = 5
TOP_SHOWN = 40
WORDS_SHOWN = 60
DRAW_SEED = 20110
PLANTED = "q4+thread4+thread2+item|none|f0|aim:plain.q1|page"
PREDICTION = f"""\
Prediction (written before the run):
  planted   the planted member gives back at least {LEAST_BACK} of its letters, reads its own text in the manuscript's
            shapes whole (about 1.00 of the words) and the battery reads its Latin: C and E over the words of a line
            in another order by z >= {LEAST_Z}, the Latin legible. Its text with the words of every page shuffled does
            not stand (the state the word before left is gone and the plain text no longer runs across the words).
  family    most members do not give their Latin back: two plain letters write the same piece at the same turn and a
            reader with the same wheel cannot tell them apart. Of those that do, most read few words of the
            manuscript (a procedure writes few of its words). A member that reads half of his four pages goes through
            the battery; nothing is expected of it either way, and C and E a little above the null are the seam."""


def main() -> None:
    args = parse_args()
    {"list": write_list, "run": run, "jobs": jobs, "summary": summary, "control": control, "cost": cost}[args.command](args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help=f"the bases of the family into scripts/{LISTED}")
    runner = commands.add_parser("run", help="a part of the bases, every member of each")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first bases of the part (a probe of the time)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    lines = commands.add_parser("jobs", help="the job lines of a batch")
    lines.add_argument("--parts", type=int, required=True)
    reader = commands.add_parser("summary", help="over the checkpoints of finished jobs: the funnel, the best, the battery, the words")
    reader.add_argument("files", nargs="+")
    commands.add_parser("control", help="the planted member the whole way, and its text shuffled")
    timer = commands.add_parser("cost", help="seconds a member by stage on this machine, over bases spread over the list")
    timer.add_argument("--bases", type=int, default=6)
    for command in (runner, lines, timer):
        command.add_argument("--steps", default="1,2,3", help="the batch: the numbers of steps of its programs")
    for command in (runner, timer):
        command.add_argument("--seed", type=int, default=DRAW_SEED)
        command.add_argument("--null-draws", type=int, default=untwist.NULL_DRAWS)
    return parser.parse_args()


def write_list(args: argparse.Namespace) -> None:
    bases, counts = enumerated(bz.World.built())
    path = Path(__file__).resolve().parents[2] / LISTED
    path.write_text(json.dumps({"listing": listing_registration(), "counts": counts, "bases": bases}, indent=0) + "\n")
    print(f"{path.name}: {len(bases)} bases, {len(member_rules())} members each, {len(bases) * len(member_rules())} members")
    for key, value in counts.items():
        print(f"  {key}: {value}")


def enumerated(world: bz.World) -> tuple[list[str], dict[str, int]]:
    """The bases of the family (module), cheapest program first, and how many fell where, by steps and operation."""
    counts: collections.Counter = collections.Counter()
    seen: set[str] = set()
    bases = []
    programs = [program for program in st.programs() if program.input != "any"]
    progress = report.Progress(report.job_name(), total=len(programs), part="list", unit="program")
    for program in programs:
        steps = len(program.steps)
        counts[f"programs of {steps} steps"] += 1
        for op in operations_of(program):
            bound = bound_of(world, bz.Base(program.name, op, 0))
            for family in wr.FAMILIES:
                if not bound.alive(family).any():
                    counts[f"books writing nothing, {steps} steps"] += 1
                    continue

                mark = st.fingerprint(bound.books[family]) + hashlib.sha256(bound.places[family].tobytes()).hexdigest()
                if mark in seen:
                    counts[f"the same book, {steps} steps"] += 1
                    continue

                seen.add(mark)
                bases.append(bz.Base(program.name, op, family).name)
                counts[f"bases of {steps} steps, {op}"] += 1
        progress.advance(1, program.name)
    progress.finish()
    return bases, dict(sorted(counts.items()))


def operations_of(program: st.Program) -> tuple[str, ...]:
    return (bz.BENCH2,) if program.steps[-1] == bz.BENCH2 else (NONE, bz.SIGN_BENCH)


def bound_of(world: bz.World, base: bz.Base) -> wr.Bound:
    """
    The base's book bound for the rules of the state.

    Raises:
        ValueError: An operation the program does not take (operations_of).
    """
    program = bz.program_of(base.program)
    if base.op not in operations_of(program):
        raise ValueError(f"{base.name}: the operation is one of {operations_of(program)}")

    book = ins.book_of(world.composer, program, base.op) if base.op == bz.SIGN_BENCH else None
    return wr.bind(world.composer, world.universe, program, GAP, book=book)


@functools.cache
def member_rules() -> tuple[tuple[wr.Rules, str], ...]:
    """The rules and stretches of every member of a base (module, Family)."""
    rules = [wr.Rules()]
    for one, reset in bz.state_rules():
        if reset == "page" and not one.off and one.aim != wr.AIM_RANDOM:
            rules.append(one)
    return tuple((one, stretch) for one in rules for stretch in STRETCHES)


def run(args: argparse.Namespace) -> None:
    reg = registration()
    listed = listed_bases(args.steps)
    mine = listed[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    trial = Trial.built(args.seed, args.null_draws)
    print(sources.banner(bs.manuscript_words("pages")[0][0]), flush=True)
    print(f"{JOB} {FORMAT} registration {reg[:16]}; steps {args.steps}: {len(listed)} bases, {len(member_rules())} members each; part {args.part}/{args.parts}: {len(mine)} bases", flush=True)
    print(trial.describe(), flush=True)
    print(PREDICTION, flush=True)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "seed": args.seed,
        "steps": args.steps,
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

    names = [(name, rules, stretch) for name in mine for rules, stretch in member_rules()]
    progress = report.Progress(
        report.job_name(path) if path else report.job_name(),
        total=1 + len(names),
        part="members",
        unit="member",
        done=int(record["planted"] is not None) + sum(1 for name, rules, stretch in names if f"{name}|{rules.name}|{stretch}" in record["members"]),
        checkpoint=checkpoint,
    )
    started = time.time()
    if record["planted"] is None:
        record["planted"] = trial.planted()
        progress.advance(1, "planted")
    print(f"planted {PLANTED}: {record_line(record['planted'])}", flush=True)
    for name in mine:
        base = bz.base_named(name)
        for rules, stretch in member_rules():
            member = bz.member_name(base, rules, stretch)
            if member in record["members"]:
                continue

            one, parsed = trial.member(base, rules, stretch)
            record["members"][member] = one
            for form in parsed:
                record["parsed_by"][form] = record["parsed_by"].get(form, 0) + 1
            progress.advance(1, member)
        print(base_line(name, record["members"]) + f"; {time.time() - started:.0f} s", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(f"{len(mine)} bases of the part, {time.time() - started:.0f} s here; peak {peak_mb()} MB", flush=True)


def base_line(name: str, members: dict[str, dict]) -> str:
    rows = [one for member, one in members.items() if member.startswith(name + "|")]
    trip = [one for one in rows if one["back"] >= LEAST_BACK]
    best = max((one["parsed"]["pages"] for one in trip), default=0.0)
    return f"{name}: {len(trip)} of {len(rows)} members give their Latin back, the best of them reads {best:.3f} of his pages, {sum(one['battery'] is not None for one in rows)} through the battery"


def record_line(one: dict) -> str:
    parsed = "-" if one["parsed"] is None else " / ".join(f"{one['parsed'][text]:.3f}" for text in TEXTS)
    battery = "-" if one["battery"] is None else ", ".join(f"{key} {one['battery'][key][0]:.3f} z {one['battery'][key][1]:.1f}" for key in DECIDING)
    return f"back {one['back']:.3f}, lost {one['lost']:.3f}; parsed (pages / A / B) {parsed}; battery {battery}"


def jobs(args: argparse.Namespace) -> None:
    """The job lines of a batch (its steps), in --parts parts; a name carries the batch."""
    for part in range(args.parts):
        print(f"{JOB}: run --steps {args.steps} --part {part} --parts {args.parts} --job {job_prefix(args.steps)}{part:04d}")


def job_prefix(steps: str) -> str:
    return f"{JOB}_s{''.join(sorted(steps.split(',')))}_"


def summary(args: argparse.Namespace) -> None:
    """Over the checkpoints, one at a time (module, Stages): the funnel, the best by parse, the battery, the words."""
    funnel = collections.Counter()
    best: list[tuple[float, str, dict]] = []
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
            funnel["members"] += 1
            if one["back"] < LEAST_BACK:
                continue

            funnel["give their Latin back"] += 1
            for least in PARSED_STEPS:
                funnel[f"read at least {least} of his pages"] += one["parsed"]["pages"] >= least
            if one["battery"] is not None:
                funnel["through the battery"] += 1
                judged.append((member, one))
            best.append((parse_rank(one), member, one))
            best = sorted(best, key=lambda row: -row[0])[:TOP_SHOWN]
    print(f"{len(args.files)} checkpoints ({unfinished} unfinished)")
    print("the funnel:")
    for key in ("members", "give their Latin back", *(f"read at least {least} of his pages" for least in PARSED_STEPS), "through the battery"):
        print(f"  {key}: {funnel[key]}")
    if planted:
        held = sum(planted_holds(one) for one in planted)
        print(f"the planted text the whole way: holds in {held} of {len(planted)} parts; the first: {record_line(planted[0])}")
        print(f"  it reads: {planted[0]['latin']}")
    print(f"the best {len(best)} of the members that give their Latin back, by the words read (mean of pages / A / B):")
    for _, member, one in best:
        print(f"  {member}: {record_line(one)}")
    print(f"the battery ({len(judged)} members), by the lower of the z of C and E against the words of a line in another order:")
    for member, one in sorted(judged, key=lambda row: -lower_z(row[1])):
        print(f"  {member}: {record_line(one)}")
        print(f"    reads: {one['latin'][:120]}")
    passed = funnel["give their Latin back"]
    none = sorted((form for form in tokens if not parsed_by[form]), key=lambda form: -tokens[form])
    few = sorted((form for form in tokens if 0 < parsed_by[form] <= FEW_MEMBERS), key=lambda form: -tokens[form])
    print(f"words of the texts no member that gives its Latin back reads ({len(none)} of {len(tokens)} forms, {sum(tokens[f] for f in none)} of {sum(tokens.values())} words; the commonest {WORDS_SHOWN}):")
    print("  " + ", ".join(f"{form} {tokens[form]}" for form in none[:WORDS_SHOWN]))
    print(f"words only 1 to {FEW_MEMBERS} of the {passed} members read ({len(few)} forms; form, words, members):")
    print("  " + ", ".join(f"{form} {tokens[form]} {parsed_by[form]}" for form in few[:WORDS_SHOWN]))


def lower_z(one: dict) -> float:
    """The lower of the z of C and E (a z of nan, nulls all alike, counts as nothing)."""
    return min(float(z) if np.isfinite(z) else -np.inf for z in (one["battery"][key][1] for key in DECIDING))


def parse_rank(one: dict) -> float:
    return float(np.mean([one["parsed"][text] for text in TEXTS]))


def planted_holds(one: dict) -> bool:
    return bool(one["back"] >= LEAST_BACK and one["battery"] is not None and lower_z(one) >= LEAST_Z)


def control(args: argparse.Namespace) -> None:
    """Command control (module, Planted): the planted member the whole way, then its text shuffled."""
    began = time.time()
    trial = Trial.built(DRAW_SEED, untwist.NULL_DRAWS)
    print(f"{JOB} {FORMAT} registration {registration()[:16]}; control", flush=True)
    print(trial.describe(), flush=True)
    print(PREDICTION, flush=True)
    print(f"planted member: {PLANTED}", flush=True)
    progress = report.Progress(report.job_name(), total=2, part="control", unit="path")
    one = trial.planted()
    progress.advance(1, "planted")
    print(f"(a) the planted text: {record_line(one)}", flush=True)
    print(f"    the battery: {one['battery']}", flush=True)
    print(f"    it reads: {one['latin']}", flush=True)
    print(f"    {one['seconds']}", flush=True)
    mixed = trial.planted(shuffled=True)
    progress.advance(1, "shuffled")
    progress.finish()
    print(f"(b) the same text, the words of every page shuffled: {record_line(mixed)}", flush=True)
    print(f"    the battery: {mixed['battery']}", flush=True)
    print(f"    it reads: {mixed['latin']}", flush=True)
    stands = mixed["battery"] is not None and lower_z(mixed) >= LEAST_Z
    checks = {
        f"back {one['back']:.3f} >= {LEAST_BACK}": one["back"] >= LEAST_BACK,
        f"parsed his pages' shape {one['parsed']['pages']:.3f} >= 0.95": one["parsed"]["pages"] >= 0.95,
        f"the battery reads it: C and E z >= {LEAST_Z}": planted_holds(one),
        "shuffled: C and E do not both stand": not stands,
    }
    for check, holds in checks.items():
        print(f"  {'ok  ' if holds else 'FAIL'} {check}")
    print(f"control {'holds' if all(checks.values()) else 'DOES NOT HOLD'}")
    print(f"{time.time() - began:.0f} s on one core; peak {peak_mb()} MB")


def cost(args: argparse.Namespace) -> None:
    """Seconds a member by stage on this machine: every member of bases spread evenly over the batch."""
    trial = Trial.built(args.seed, args.null_draws)
    listed = listed_bases(args.steps)
    sample = listed[:: max(1, len(listed) // args.bases)][: args.bases]
    progress = report.Progress(report.job_name(), total=len(sample) * len(member_rules()), part="cost", unit="member")
    spent: collections.defaultdict = collections.defaultdict(list)
    reached = collections.Counter()
    for name in sample:
        base = bz.base_named(name)
        for rules, stretch in member_rules():
            one, _ = trial.member(base, rules, stretch)
            for stage, seconds in one["seconds"].items():
                spent[stage].append(seconds)
            reached["trip"] += 1
            reached["parse"] += one["parsed"] is not None
            reached["battery"] += one["battery"] is not None
            progress.advance(1, name)
        print(f"{name}: {reached['trip']} members tried, {reached['parse']} gave their Latin back, {reached['battery']} through the battery", flush=True)
    progress.finish()
    for stage in ("trip", "parse", "battery"):
        seconds = spent.get(stage, [])
        print(f"  {stage}: {reached[stage]} of {len(sample) * len(member_rules())} members, mean {np.mean(seconds) if seconds else 0:.3f} s, most {max(seconds, default=0):.3f} s")
    total = sum(sum(seconds) for seconds in spent.values()) / (len(sample) * len(member_rules()))
    print(f"a member {total:.3f} s on average; the batch {len(listed)} bases, {len(listed) * len(member_rules())} members, {len(listed) * len(member_rules()) * total / 3600:.0f} core-hours; peak {peak_mb()} MB")


def peak_mb() -> int:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


def listed_bases(steps: str) -> list[str]:
    """The bases of a batch (its numbers of steps): out of the code bundle's list when this code made it, else enumerated."""
    wanted = {int(n) for n in steps.split(",")}
    try:
        listing = json.loads(job.bundle_file(LISTED).read_text())
    except FileNotFoundError:
        listing = {}
    if listing.get("listing") == listing_registration():
        bases = listing["bases"]
    else:
        print(f"{LISTED} is not this code's list: the bases are enumerated here", file=sys.stderr, flush=True)
        bases = enumerated(bz.World.built())[0]
    return [name for name in bases if len(bz.program_of(bz.base_named(name).program).steps) in wanted]


def listing_registration() -> str:
    """What a kept list holds for: the wheel's reading, the code that makes the books, the family's format."""
    code = b"".join(Path(module.__file__).read_bytes() for module in (st, ins))
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (st, ins, wr, bs, bz, untwist, decrypt)) + Path(__file__).read_bytes()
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


@functools.cache
def manuscript(which: str) -> tuple[tuple[str, tuple[tuple[sources.Word, ...], ...]], ...]:
    """
    The pages of a text (bench_seam.manuscript_words), a page its lines of words; A and B a sample of whole pages spread
    evenly over the language, the fewest that hold SAMPLE_WORDS words.
    """
    pages: dict[str, list] = {}
    for line in bs.manuscript_words(which):
        pages.setdefault(line[0].page, []).append(tuple(line))
    items = [(page, tuple(lines)) for page, lines in pages.items()]
    if which not in SAMPLED:
        return tuple(items)

    total = sum(len(line) for _, lines in items for line in lines)
    count = max(1, round(len(items) * SAMPLE_WORDS / total))
    while True:
        taken = items[:: max(1, len(items) // count)][:count]
        if sum(len(line) for _, lines in taken for line in lines) >= SAMPLE_WORDS or count >= len(items):
            return tuple(taken)
        count += 1


def shape_of(which: str) -> bz.Shape:
    """A text's pages and lines as the lengths of its words in units of the wheel (bench_sieve.shape_of)."""
    return bz.Shape(tuple((page, tuple(tuple(bz.length_in_units(word.written) for word in line) for line in lines)) for page, lines in manuscript(which)))


@functools.cache
def trip_shape() -> bz.Shape:
    """TRIP_PAGES pages of language A spread over it: the shape the round trip writes Latin into."""
    pages = bz.shape_of(TRIP_LANGUAGE).pages
    return bz.Shape(pages[:: len(pages) // TRIP_PAGES][:TRIP_PAGES])


def stretched(shape: bz.Shape, stretch: str) -> bz.Shape:
    """The shape a stretch at a time: `page` as it is, `line` every line a page of its own (its own start)."""
    if stretch == "page":
        return shape
    return bz.Shape(tuple((f"{page}:{k}", (row,)) for page, rows in shape.pages for k, row in enumerate(rows)))


def stretched_lines(pages: list[tuple[str, list[list]]], stretch: str) -> list[tuple[str, list[list]]]:
    if stretch == "page":
        return pages
    return [(f"{page}:{k}", [line]) for page, lines in pages for k, line in enumerate(lines)]


class Trial:
    """What every member is tried on, built once: the wheel, the Latin and its shape, the texts read back."""

    def __init__(self, seed: int, null_draws: int) -> None:
        self.world = bz.World.built()
        self.seed = seed
        self.null_draws = null_draws
        self.books: dict[tuple[str, str], Book] = {}
        self.bounds: dict[str, wr.Bound] = {}

    @classmethod
    def built(cls, seed: int, null_draws: int) -> Trial:
        return cls(seed, null_draws)

    def describe(self) -> str:
        texts = "; ".join(f"{text} {len(manuscript(text))} pages, {sum(len(line) for _, lines in manuscript(text) for line in lines)} words" for text in TEXTS)
        trip = trip_shape()
        return (
            f"the round trip: Latin in the shape of {', '.join(page for page, _ in trip.pages)} (language {TRIP_LANGUAGE}, ZL), "
            f"{sum(len(row) for _, rows in trip.pages for row in rows)} words; the texts read back: {texts} (A and B ZL, pages RemoteFox's reading)"
        )

    def tokens(self) -> dict[str, int]:
        """Every form of the three texts and how many words it is."""
        return dict(collections.Counter(word.written for text in TEXTS for _, lines in manuscript(text) for line in lines for word in line))

    def bound(self, base: bz.Base) -> wr.Bound:
        if base.name not in self.bounds:
            self.bounds = {base.name: bound_of(self.world, base)}
        return self.bounds[base.name]

    def book(self, text: str, stretch: str) -> Book:
        """A text of the manuscript as a member of the stretch reads it, built once."""
        if (text, stretch) not in self.books:
            pages = [(page, [[(lattices.chains_of(word, bench_units=True), word.written) for word in line] for line in lines]) for page, lines in manuscript(text)]
            self.books[(text, stretch)] = Book(self.world, stretched_lines(pages, stretch))
        return self.books[(text, stretch)]

    def member(self, base: bz.Base, rules: wr.Rules, stretch: str) -> tuple[dict, set[str]]:
        """A member through the stages (module, Stages): its record, and the forms it reads when it gives its Latin back."""
        bound = self.bound(base)
        timer = Timer()
        back, lost = self.round_trip(bound, base.family, rules, stretch)
        one = {"back": round(back, 4), "lost": round(lost, 4), "parsed": None, "unparsed": [], "battery": None, "latin": None}
        timer.lap("trip")
        if back < LEAST_BACK:
            return one | {"seconds": timer.seconds}, set()

        reader = reading_machine(self.world, bound, base.family, rules)
        read = {text: self.book(text, stretch).read(reader) for text in TEXTS}
        one |= parse_fields(read)
        timer.lap("parse")
        if one["parsed"][BATTERY_TEXT] >= LEAST_PARSED:
            one |= self.judged(read[BATTERY_TEXT])
            timer.lap("battery")
        return one | {"seconds": timer.seconds}, {form for got in read.values() for form in got.parsed()}

    def round_trip(self, bound: wr.Bound, family: int, rules: wr.Rules, stretch: str, shape: bz.Shape | None = None) -> tuple[float, float]:
        """Stage 1: the share of the letters written that the member reads back with the start of every stretch given, and the share lost."""
        text, starts = self.written(bound, family, rules, stretch, shape or trip_shape())
        if not text.lines:
            return 0.0, 1.0

        book = Book(self.world, written_sections(text.lines))
        _, words = wr.read_given(book.context, wr.writer(self.world.universe, bound, family, rules), [starts[label] for label in book.labels])
        return bz.letters_back(decrypt.Reading([words]), text), text.lost

    def written(self, bound: wr.Bound, family: int, rules: wr.Rules, stretch: str, shape: bz.Shape) -> tuple[bz.Text, dict[str, int]]:
        """The member's text of the Latin in the shape, a stretch at a time, and the start every stretch was written from."""
        shape = stretched(shape, stretch)
        draw = bz.draw_of(bound, family, shape, self.seed)
        text = bz.written_text(self.world, bound, family, rules, "page", shape, draw)
        return text, {page: start for (page, _), start in zip(shape.pages, draw.starts)}

    def judged(self, got: Got) -> dict:
        """Stage 3: the places read through the battery, a line a section."""
        judged = untwist.judged_by_battery(got.by_line(), seed=self.seed, null_draws=self.null_draws)
        return {"battery": judged["battery"], "latin": judged["latin"]}

    def planted(self, shuffled: bool = False) -> dict:
        """
        The whole path on the planted member's own texts (module, Planted): the round trip as for every member, then its
        Latin written into the shapes of the three texts read back and judged as the manuscript is.
        """
        base, rules, stretch = bz.member_named(PLANTED)
        bound = self.bound(base)
        timer = Timer()
        back, lost = self.round_trip(bound, base.family, rules, stretch)
        timer.lap("trip")
        reader = reading_machine(self.world, bound, base.family, rules)
        read = {}
        for text in TEXTS:
            written, _ = self.written(bound, base.family, rules, stretch, shape_of(text))
            lines = shuffled_by_page(written.lines, random.Random(self.seed)) if shuffled else written.lines
            read[text] = Book(self.world, written_sections(lines)).read(reader)
        one = {"back": round(back, 4), "lost": round(lost, 4)} | parse_fields(read)
        timer.lap("parse")
        one |= self.judged(read[BATTERY_TEXT])
        timer.lap("battery")
        return one | {"seconds": timer.seconds}


def written_sections(lines: bs.Lines) -> list[tuple[str, list[list]]]:
    """A written text a stretch (its label) at a time, a word its chains read as the manuscript's are and its form."""
    sections: dict[str, list] = {}
    for line in lines:
        sections.setdefault(line[0][1], []).append([(wr.chains_of_written(written), written) for written, _ in line])
    return list(sections.items())


def shuffled_by_page(lines: bs.Lines, rng: random.Random) -> bs.Lines:
    """The words of every page in a new order (bench_seam.shuffled), the labels of the stretches kept."""
    mixed = bs.shuffled([[(written, label.split(":")[0]) for written, label in line] for line in lines], rng)
    return [[(written, label) for (written, _), (_, label) in zip(new, line)] for new, line in zip(mixed, lines)]


def reading_machine(world: bz.World, bound: wr.Bound, family: int, rules: wr.Rules) -> core.Machine:
    """The member's program in mode `read`: the start of every section chosen by the reading."""
    return core.Machine(wr.compiled(rules, bound, family, "read"), world.universe.world(bound.books[family]))


def parse_fields(read: dict[str, Got]) -> dict:
    """Stage 2 of a record: the share of words read per text, the commonest slips over the texts."""
    slips: collections.Counter = collections.Counter()
    for got in read.values():
        slips.update(got.slips())
    return {"parsed": {text: round(got.share, 4) for text, got in read.items()}, "unparsed": [[form, n] for form, n in slips.most_common(UNPARSED_SHOWN)]}


class Book:
    """
    Words to be read back, a section a stretch: per section its lines, a word its chains and its form. prefix: the q
    prefix cut off the words that have it (wheel_rules.Context, rules with q_prefix).
    """

    def __init__(self, world: bz.World, sections: list[tuple[str, list[list]]], prefix: str | None = None) -> None:
        self.world = world
        self.labels = [label for label, _ in sections]
        self.lines = [lines for _, lines in sections]
        self.forms = [form for lines in self.lines for line in lines for _, form in line]
        chains = [[word for line in lines for word, _ in line] for lines in self.lines]
        rows = [[k for k, line in enumerate(lines) for _ in line] for lines in self.lines]
        self.context = wr.Context.of(world.universe, chains, rows, prefix=prefix)

    def read(self, machine: core.Machine) -> Got:
        got = core.sections(machine, self.context.page.built.lattice, self.context.text(machine.compiled), "best")
        words = [None if got.letters[t] is None or got.way[t] == -2 else tuple(got.letters[t]) for t in range(len(got.letters))]
        return Got(self, words)


@dataclass
class Got:
    """A book read back: per word its places of the row, None for a slip."""

    book: Book
    words: list[tuple[int, ...] | None]

    @property
    def share(self) -> float:
        return sum(word is not None for word in self.words) / max(1, len(self.words))

    def slips(self) -> list[str]:
        return [form for form, word in zip(self.book.forms, self.words) if word is None and form is not None]

    def parsed(self) -> set[str]:
        return {form for form, word in zip(self.book.forms, self.words) if word is not None and form is not None}

    def by_line(self) -> list[list[tuple[int, ...] | None]]:
        """The words read, a line of the book a list (the battery's sections)."""
        words = iter(self.words)
        return [[next(words) for _ in line] for lines in self.book.lines for line in lines]


class Timer:
    def __init__(self) -> None:
        self.at = time.perf_counter()
        self.seconds: dict[str, float] = {}

    def lap(self, stage: str) -> None:
        now = time.perf_counter()
        self.seconds[stage] = round(now - self.at, 3)
        self.at = now


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
