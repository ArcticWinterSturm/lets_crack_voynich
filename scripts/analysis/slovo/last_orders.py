"""
The rules whose turn of the wheel is read off the word just before (`*.last` of state_sweep), read with the order of
the alphabet on the row GIVEN from the list of autokey_orders: can the pieces untwist left unjudged be judged?

RemoteFox, 19 Nov 2026: "nevim proc proste neudelame bruteforce pres vsechny stavy. jakoze jeden krok, dva kroky,
n kroku. pak bruteforce po autoklicich na X ruznych variant, posledni pismeno, jen nektery znaky skacou a tak".
Under a rule whose turn takes few places (the gallows of the word before, its last sign, its end in y) untwist
searches the rows of the symbols and the order at once and ends below the truth (planted Latin back in a fifth of
the pieces). The turn is seen in what is written, so there is no hidden chain of turns: with the order given only
the table [row][symbol] is left to learn,

    row of the table = place of the plain letter + turn of the wheel there (mod 17).

Reader    a chain of places (the language of the order, autokey_orders.order_language), the table learnt by EM
          under the turns of the rule (state_sweep.fitted, no autokey: pair_of(0)), from random starts, the best
          kept; the places read are the argmax of its posteriors (state_sweep.read).
Null      the same code on the text with the words of every line in another order and the turns read off the
          words in that order (as many starts as the text gets).
Rivals    a wrong order still reads the symbols under the commonest turn right (the table takes up any order
          where the wheel stands still), so a text written by the rule stands above its null under ANY order. An
          order is right only if it also stands above the other orders under the same rule and cut.
Found     both: the best start MARGIN bits a symbol above the null, and MARGIN above the median of the rivals.
Check     `check`, on Latin planted in the shape of the text (the lines and words of the eight pages, a symbol
          of the text's kind at every place, the text's own turns; no filler, no slips): (i) planted in an order
          of the list and read with it: letters back, above the null, above the rivals, the share of starts at
          the level of the true table; (ii) planted in an order off the list: no order of the list found;
          (iii) the planted text with its words in another order: not found.
Battery   where a member is found: its places through box.battery (untwist.judged_by_battery, the null `words`),
          the first autokey_orders.BATTERY_PLACES of them, and the letters read kept.
Members   an order of the list x a rule (a feature whose turn takes few places x `last` x the line x 1 to 16
          times) x a cut (`core`, `front`), on the eight pages of state_sweep. An order and its step (place ->
          a * place) are one order under another number of times, so every number of times is read.
A part    one rule and cut under every PART_SPLIT-th order of the list (the orders of a part are spread over the
          axes). A member keeps its raw numbers (every start, the null); once the part is read, the battery on
          the members MARGIN above their null and MARGIN above the median of the other members of the part. The
          first order of a part also reads its own planted text (its rule, its order, the shape of the text) the
          same way, against RIVALS other orders, in every PLANT_BATTERY_EVERY-th part through the battery.
Read      `summary`: found = MARGIN above the null and MARGIN above the median of ALL the other orders of the
          rule and cut, over all the parts; the members CANDIDATE above the others (to read again with another
          seed: a feature of two places stands only a little above MARGIN on planted text); per feature the
          median and the most above the null (a text written by a rule stood 0.11 above it under any order).
Merged    what state_sweep.written merges (a symbol in fewer than move_reader.RARE places is the `rest` of its
          kind); the classes of the order.
Assumed   by the agent: what state_sweep assumes of a rule; the mode `last`; one table for the whole text; the
          language a bigram; the margin; the rivals.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py rates --cut core --rule ends_y.last.line.5
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py check --which i --cuts core > results/2026-11-24_last_orders/check_i_core_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py sample --orders a000,c001 --rules ends_y.last.line.5 --cuts core
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py size
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py jobs > last_orders_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py run --part 0 --checkpoint results/2026-11-24_last_orders/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py summary checkpoints/last_orders_*.json > results/2026-11-24_last_orders/last_orders_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import functools
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import report
from box import sources
from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import disc_reader
from analysis.slovo import state_more as more
from analysis.slovo import state_sweep as sweep
from analysis.slovo import autokey_orders as orders
from analysis.slovo import autokey_reader as reader
from analysis.slovo import move_reader as one_disc

JOB = "last_orders"
FORMAT = "last_orders/1"
PLACES = sweep.PLACES
MODE = "last"
CUTS = ("core", "front")
CHECK_FEATURES = ("gallows_place", "last_place", "ends_y")
CHECK_TIMES = (1, 5, 12)
FAMILY_FEATURES = ("gallows", "gallows_place", "last_place", "first_place", "ends_y", "q", "a")
FAMILY_STRETCH = "line"
STARTS = 4
RIVALS = 4
MARGIN = reader.MARGIN
SAME_LEVEL = reader.SAME_LEVEL
BACK = 0.9
SMOOTHING = 1e-3
MEMBER_SECONDS = 15
PART_SPLIT = 3
PLANT_BATTERY_EVERY = 25
CANDIDATE = 0.10
SHOWN = 30
NO_AUTOKEY = sweep.pair_of(0)
TURNED = (np.arange(PLACES)[None, :] + np.arange(PLACES)[:, None]) % PLACES


def main() -> None:
    args = parse_args()
    if args.command == "size":
        print(describe_size())
        return
    if args.command == "jobs":
        for part in range(len(parts())):
            print(f"{JOB}: run --part {part} --job {JOB}_{part:04d}")
        return
    if args.command == "summary":
        print(describe_summary([Path(name) for name in args.files]))
        return
    if args.command == "run":
        run_part(args)
        return
    described = {"rates": described_rates, "check": described_check, "sample": described_sample}[args.command]
    for line in described(args):
        print(line, flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    rates = commands.add_parser(
        "rates", help="the share of starts reaching the level of the true table on planted Latin"
    )
    rates.add_argument("--cut", default="core", choices=CUTS)
    rates.add_argument("--rule", default="ends_y.last.line.5")
    rates.add_argument("--order", default="a000")
    rates.add_argument("--seeds", type=int, default=2)
    rates.add_argument("--starts", type=int, default=16)
    check = commands.add_parser("check", help="the control with planted texts (module, Check)")
    check.add_argument("--which", choices=("i", "ii", "iii"), required=True)
    check.add_argument("--cuts", default=",".join(CUTS))
    check.add_argument("--features", default=",".join(CHECK_FEATURES))
    check.add_argument("--times", default=",".join(map(str, CHECK_TIMES)))
    check.add_argument("--stretch", default=FAMILY_STRETCH, choices=sweep.STRETCHES)
    check.add_argument("--battery", action="store_true", help="(i): the places read through the battery of tests too")
    sample = commands.add_parser("sample", help="members on the manuscript (a probe of the time and the record)")
    sample.add_argument(
        "--orders", required=True, help="keys of orders, comma separated (they are each other's rivals)"
    )
    sample.add_argument("--rules", required=True, help="rules feature.last.stretch.times, comma separated")
    sample.add_argument("--cuts", default="core")
    commands.add_parser("size", help="the members of a family and its cost")
    runner = commands.add_parser("run", help="a part: a rule and a cut under a third of the orders, the battery")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--limit", type=int, default=0, help="only the first orders of the part (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    commands.add_parser("jobs", help="the lines of the job file")
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs (module, Read)")
    summary.add_argument("files", nargs="+")
    return parser.parse_args()


def described_rates(args: argparse.Namespace):
    """Per planted seed: how many starts reach the level of the true table (within SAME_LEVEL bits a symbol, or above)."""
    order = orders.by_key()[args.order]
    text = Written.of(args.cut)
    turns = more.turns_of(text.words, args.rule)
    uni, chain = orders.order_language(order)
    yield f"{args.cut} {args.rule}, {order.key}: {text.size} symbols of {len(text.kinds)}; {args.starts} starts a seed"
    reached = 0
    for seed in range(args.seeds):
        rng = streams.np_rng(SEED, JOB, "rates", args.cut, args.rule, order.key, seed)
        places = orders.plain_places(order, text.size)
        plant = planted(text.lines, text.kinds, turns, places, rng)
        level = true_level(plant, text.kinds, turns, places, uni, chain)
        started = time.time()
        found = read_with_order(plant, text.kinds, turns, uni, chain, args.starts, rng)
        hits = int((found.values >= level - SAME_LEVEL).sum())
        reached += hits
        yield (
            f"  seed {seed}: the true table {level:.4f}; {hits} of {args.starts} starts at its level; best {found.values.max():.4f}, "
            f"median {np.median(found.values):.4f}, least {found.values.min():.4f}; letters back {letters_back(found.places, plant, places):.3f}; {time.time() - started:.0f} s"
        )
    yield f"share {reached}/{args.seeds * args.starts}"


def described_check(args: argparse.Namespace):
    """
    The control (module, Check). Prediction before the numbers: (i) every planted order is found, its letters come
    back (>= BACK) and some start of STARTS stands at the level of the true table; under the rivals the same text
    stands above its null too but below the right order; (ii) no order of the list is found on Latin planted in a
    random order (they may stand above their nulls: none above its rivals); (iii) nothing found.
    """
    prediction = {
        "i": f"every planted order found (above its null and above its rivals by {MARGIN}), letters back >= {BACK}, a start at the level of the true table",
        "ii": "no order of the list found (above their nulls they may stand: none above the others)",
        "iii": "nothing found (the right order may stand above its rivals: not above its null)",
    }[args.which]
    cuts = args.cuts.split(",")
    yield sources.banner(*[sources.page(name) for name in sweep.PAGES])
    yield f"{JOB} check ({args.which}), {STARTS} starts for a text and for its null; prediction: {prediction}"
    rules = [
        f"{feature}.{MODE}.{args.stretch}.{times}"
        for feature in args.features.split(",")
        for times in args.times.split(",")
    ]
    for cut in cuts:
        text = Written.of(cut)
        for at, rule in enumerate(rules):
            if args.which == "ii":
                yield from described_outside(text, cut, rule)
                continue

            order = orders.by_key()[
                orders.check_orders()[(at + len(rules) * cuts.index(cut)) % len(orders.check_orders())][0]
            ]
            yield described_planted(text, cut, rule, order, shuffled=args.which == "iii", battery=args.battery)


def described_planted(text: Written, cut: str, rule: str, order: orders.Order, shuffled: bool, battery: bool) -> str:
    """One planted text of (i) or (iii): read with its order and with its rivals."""
    started = time.time()
    rng = streams.np_rng(SEED, JOB, "check", cut, rule, order.key, shuffled)
    told, found, plant = planted_read(text, rule, order, rng, shuffled)
    out = (
        f"  {cut} {rule}, planted {order.key}{' (words in another order)' if shuffled else ''}: the true table {told['level']:.4f}, best {found.best:.4f}, "
        f"null {found.null:.4f}, above the null {found.above_null:+.4f}; rivals {' '.join(f'{key} {value:.4f}' for key, value in told['rivals'].items())}, "
        f"above their median {told['above_rivals']:+.4f}; found {told['found']}"
    )
    if not shuffled:
        out += f"; starts at the level of the truth {told['at_truth']} of {STARTS}; letters back {told['back']:.3f}"
    if battery:
        out += "\n" + described_battery(battery_of(found.places, plant.lines, order))
    return out + f"; {time.time() - started:.0f} s\n      {order.source}"


def planted_read(
    text: Written, rule: str, order: orders.Order, rng: np.random.Generator, shuffled: bool = False
) -> tuple[dict, Judged, Written]:
    """
    The plain text of an order written by a rule in the shape of the text (shuffled: its words then put in another
    order), read with the order and with its rivals: what is kept of it, the reading, the planted text.
    """
    turns = more.turns_of(text.words, rule)
    places = orders.plain_places(order, text.size)
    plant = text.with_lines(planted(text.lines, text.kinds, turns, places, rng))
    level = true_level(plant.lines, text.kinds, turns, places, *orders.order_language(order))
    if shuffled:
        plant = reordered(plant, rng)
    found = judged(plant, rule, order, rng)
    rivals = {rival.key: level_of(plant, rule, rival, rng) for rival in rivals_of(order)}
    above_rivals = found.best - float(np.median(list(rivals.values())))
    told = found.record() | {
        "level": round(level, 4),
        "rivals": {key: round(value, 4) for key, value in rivals.items()},
        "above_rivals": round(above_rivals, 4),
        "found": bool(found.above_null >= MARGIN and above_rivals >= MARGIN),
    }
    if not shuffled:
        told["at_truth"] = int((found.values >= level - SAME_LEVEL).sum())
        told["back"] = round(letters_back(found.places, plant.lines, places), 4)
    return told, found, plant


def described_outside(text: Written, cut: str, rule: str):
    """(ii): Latin planted in a random order off the list, read by Latin orders of the list under the rule and by a000 under the other numbers of times."""
    rng = streams.np_rng(SEED, JOB, "check", "outside", cut, rule)
    foreign = orders.Order(
        "random",
        "-",
        orders.LATIN,
        orders.by_key()["a000"].classes,
        tuple(int(one) for one in rng.permutation(PLACES)),
        "a random order",
    )
    listed = {(order.language, order.classes, orders.canonical(order.places)) for order in orders.orders()}
    on_list = (foreign.language, foreign.classes, orders.canonical(foreign.places)) in listed
    turns = more.turns_of(text.words, rule)
    places = orders.plain_places(foreign, text.size)
    plant = text.with_lines(planted(text.lines, text.kinds, turns, places, rng))
    level = true_level(plant.lines, text.kinds, turns, places, *orders.order_language(foreign))
    head, _, times = rule.rpartition(".")
    latin = [order for order in orders.orders() if order.language == orders.LATIN]
    tried = [(order, rule) for order in latin[:: max(1, len(latin) // 10)]]
    tried += [(orders.by_key()["a000"], f"{head}.{other}") for other in (2, 7, 11, 16) if other != int(times)]
    yield f"  {cut} {rule}: Latin planted in the random order {' '.join(map(str, foreign.places))} (on the list: {on_list}), the true table {level:.4f}"
    read = [(order, own_rule, judged(plant, own_rule, order, rng)) for order, own_rule in tried]
    for order, own_rule, found in read:
        others = [other.best for _, _, other in read if other is not found]
        above_rivals = found.best - float(np.median(others))
        yield (
            f"    {order.key} {own_rule}: best {found.best:.4f}, null {found.null:.4f}, above the null {found.above_null:+.4f}, above the median of the others {above_rivals:+.4f}; "
            f"found {found.above_null >= MARGIN and above_rivals >= MARGIN}; letters back {letters_back(found.places, plant.lines, places):.3f}"
        )


def described_sample(args: argparse.Namespace):
    """Members on the manuscript: per cut and rule the orders named, each against its null and against the others; the battery where a member is found."""
    yield sources.banner(*[sources.page(name) for name in sweep.PAGES])
    named = [orders.by_key()[key] for key in args.orders.split(",")]
    for cut in args.cuts.split(","):
        text = Written.of(cut)
        for rule in args.rules.split(","):
            read = []
            for order in named:
                started = time.time()
                found = judged(text, rule, order, streams.np_rng(SEED, JOB, cut, rule, order.key))
                read.append((order, found, time.time() - started))
            for order, found, seconds in read:
                above_rivals = found.best - float(np.median([other.best for _, other, _ in read if other is not found]))
                is_found = found.above_null >= MARGIN and above_rivals >= MARGIN
                record = found.record() | {
                    "above_rivals": round(above_rivals, 4),
                    "found": is_found,
                    "seconds": round(seconds),
                }
                yield f"{order.key} {rule} {cut}: {json.dumps(record)}"
                if is_found:
                    yield described_battery(battery_of(found.places, text.lines, order))


def describe_size() -> str:
    """The family the control allows: the rules of the mode `last` whose turn takes few places, every number of times, the cuts, the orders of the list."""
    seconds = member_count() * MEMBER_SECONDS + len(parts()) * (2 + RIVALS) * MEMBER_SECONDS // 2
    return (
        f"{JOB}: {len(FAMILY_FEATURES)} features ({', '.join(FAMILY_FEATURES)}) x {PLACES - 1} numbers of times, the stretch `{FAMILY_STRETCH}` = {len(rules())} rules; "
        f"x {len(CUTS)} cuts x {len(orders.orders())} orders = {member_count()} members on the eight pages, in {len(parts())} parts of about {len(parts()[0].orders)} orders; "
        f"{MEMBER_SECONDS} s a member on one core ({STARTS} starts for the text and {STARTS} for its null), the planted text of a part {(2 + RIVALS) * MEMBER_SECONDS // 2} s = "
        f"{seconds / 3600:.0f} core-hours, and the battery ({orders.BATTERY_SECONDS} s) on the planted text of every {PLANT_BATTERY_EVERY}th part and on what is found; "
        "the rivals of a member are the other orders of its rule and cut"
    )


def run_part(args: argparse.Namespace) -> None:
    reg = registration()
    part = parts()[args.part]
    mine = part.orders[: args.limit] if args.limit else part.orders
    print(
        f"{JOB} {FORMAT} registration {reg[:16]}; part {args.part}/{len(parts())}: {part.rule} {part.cut}, {len(mine)} orders",
        flush=True,
    )
    path = Path(args.checkpoint) if args.checkpoint else None
    record = sweep.load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "part": args.part,
        "members": {},
        "places": {},
        "planted": None,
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
        part="members",
        unit="member",
        done=len(record["members"]),
        checkpoint=checkpoint,
    )
    text = Written.of(part.cut)
    if record["planted"] is None:
        record["planted"] = planted_of_part(text, part, mine[0], battery=args.part % PLANT_BATTERY_EVERY == 0)
        print(f"planted {part.key(mine[0])}: {json.dumps(record['planted'])}", flush=True)
    for order in mine:
        key = part.key(order)
        if key in record["members"]:
            continue

        started = time.time()
        found = judged(text, part.rule, order, streams.np_rng(SEED, JOB, part.cut, part.rule, order.key))
        record["members"][key] = found.record() | {
            "battery": None,
            "read": None,
            "seconds": round(time.time() - started),
        }
        if found.above_null >= MARGIN:
            record["places"][key] = found.places.tolist()
        progress.advance(1, key)
        print(f"{key}: {json.dumps(record['members'][key])}", flush=True)
    for key in standing_out(record["members"]):
        if record["members"][key]["battery"] is None:
            order = orders.by_key()[key.split(" ")[0]]
            record["members"][key].update(battery_of(np.array(record["places"][key]), text.lines, order))
            checkpoint()
            print(f"battery {key}: {json.dumps(record['members'][key])}", flush=True)
    record["places"] = {}
    record["finished"] = True
    progress.finish()
    checkpoint()


def planted_of_part(text: Written, part: Part, order: orders.Order, battery: bool) -> dict:
    """The planted text of a part: the plain text of its first order written by its rule, read the way a member is (module, A part)."""
    started = time.time()
    rng = streams.np_rng(SEED, JOB, "plant", part.cut, part.rule, order.key)
    told, found, plant = planted_read(text, part.rule, order, rng)
    told |= {"order": order.key, "battery": None, "read": None}
    if battery:
        told.update(battery_of(found.places, plant.lines, order))
    return told | {"seconds": round(time.time() - started)}


def standing_out(members: dict[str, dict], margin: float = MARGIN) -> list[str]:
    """The members `margin` above their null and `margin` above the median of the other members given (of one rule and cut)."""
    above = above_others(members)
    return [
        key
        for key, one in members.items()
        if one["above_null"] >= margin and above[key] is not None and above[key] >= margin
    ]


def above_others(members: dict[str, dict]) -> dict[str, float | None]:
    """[member] its best start above the median of the best starts of the other members given; none where it is alone."""
    best = {key: one["best"] for key, one in members.items()}
    return {
        key: own - float(np.median([other for name, other in best.items() if name != key])) if len(best) > 1 else None
        for key, own in best.items()
    }


def battery_of(places: np.ndarray, lines: one_disc.Lines, order: orders.Order) -> dict:
    """The first places of a reading through the battery of tests (module, Battery), and the letters read."""
    judged_by = untwist.judged_by_battery(orders.first_places(reader.sections_of(places, lines)), seed=0)
    return {key: judged_by[key] for key in ("battery", "latin", "language", "A_best")} | {
        "read": orders.spelled(places, lines, order)
    }


def described_battery(told: dict) -> str:
    tests = told["battery"]
    return (
        f"      battery C z {tests['C_latin'][1]:+.1f}, d2 {tests['d2'][0]:.2f} (z {tests['d2'][1]:+.1f}), E {tests['E_covered'][0]:.2f} (z {tests['E_covered'][1]:+.1f}); "
        f"test A {told['language']}\n      reads {told['read'][:120]}\n      the solver {told['latin'][:120]}"
    )


def describe_summary(files: list[Path]) -> str:
    """
    The members of finished jobs (module, Read).

    Raises:
        ValueError: The checkpoints are of more than one registration.
    """
    groups: dict[tuple[str, str], dict[str, dict]] = collections.defaultdict(dict)
    planted: dict[str, dict] = {}
    registrations = set()
    unfinished = 0
    for path in files:
        record = json.loads(path.read_bytes())
        registrations.add(record["registration"])
        unfinished += not record["finished"]
        for key, one in record["members"].items():
            _, rule, cut = key.split(" ")
            groups[(rule, cut)][key] = one
        if record["planted"] is not None:
            part = parts()[record["part"]]
            planted[f"{record['planted']['order']} {part.rule} {part.cut}"] = record["planted"]
    if len(registrations) > 1:
        raise ValueError(f"checkpoints of {len(registrations)} registrations")

    members = {key: one for own in groups.values() for key, one in own.items()}
    above: dict[str, float | None] = {}
    for own in groups.values():
        above.update(above_others(own))
    found = [key for own in groups.values() for key in standing_out(own)]
    out = [
        (
            f"{JOB} {FORMAT}: {len(members)} members of {member_count()} in {len(files)} checkpoints, {unfinished} unfinished; "
            f"found ({MARGIN} above the null and {MARGIN} above the median of the other orders of the rule and cut): {len(found)}"
        )
    ]
    if planted:
        backs = [one["back"] for one in planted.values()]
        out.append(
            f"the planted texts of the parts ({len(planted)}): found {sum(one['found'] for one in planted.values())}, letters back {min(backs):.2f} to {max(backs):.2f}, "
            f"above their nulls {min(one['above_null'] for one in planted.values()):+.3f} to {max(one['above_null'] for one in planted.values()):+.3f}, "
            f"above their rivals {min(one['above_rivals'] for one in planted.values()):+.3f} to {max(one['above_rivals'] for one in planted.values()):+.3f}"
        )
        for key, one in planted.items():
            if one["battery"]:
                out.append(f"  planted {key}: back {one['back']:.3f}\n{described_battery(one)}")
    out.append("\nfeature         cut    members   above the null: median, most   above the other orders: most   found")
    by_feature: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
    for (rule, cut), own in groups.items():
        by_feature[(rule.split(".")[0], cut)] += list(own)
    for (feature, cut), keys in sorted(by_feature.items()):
        nulls = np.array([members[key]["above_null"] for key in keys])
        others = [above[key] for key in keys if above[key] is not None]
        out.append(
            f"  {feature:14s} {cut:6s} {len(keys):7d}   {np.median(nulls):+.4f}, {nulls.max():+.4f}             "
            f"{max(others, default=float('nan')):+.4f}                {sum(key in found for key in keys)}"
        )
    out.append(f"\nfound ({len(found)})")
    for key in found:
        out.append(described_member(key, members[key], above[key]))
    candidates = [key for key in members if above[key] is not None and above[key] >= CANDIDATE and key not in found]
    out.append(f"\n{CANDIDATE} above the other orders, not found: to read again with another seed ({len(candidates)})")
    for key in sorted(candidates, key=lambda one: -above[one])[:SHOWN]:
        out.append(described_member(key, members[key], above[key]))
    ranked = sorted((key for key in members if above[key] is not None), key=lambda one: -above[one])
    out.append("\nthe members by how far they stand above the other orders of their rule and cut")
    for key in ranked[:SHOWN]:
        out.append(described_member(key, members[key], above[key]))
    return "\n".join(out)


def described_member(key: str, one: dict, above: float | None) -> str:
    line = f"  {key:40s} above the null {one['above_null']:+.4f}, above the other orders {above:+.4f}; best {one['best']:.4f}, at the best level {one['at_best']}/{one['starts']}"
    if one["battery"]:
        line += "\n" + described_battery(one)
    return line


@functools.cache
def rules() -> tuple[str, ...]:
    return tuple(
        f"{feature}.{MODE}.{FAMILY_STRETCH}.{times}" for feature in FAMILY_FEATURES for times in range(1, PLACES)
    )


@functools.cache
def parts() -> tuple[Part, ...]:
    """Every part (module, A part), by cut, rule and third of the orders."""
    return tuple(Part(cut, rule, split) for cut in CUTS for rule in rules() for split in range(PART_SPLIT))


def member_count() -> int:
    return len(rules()) * len(CUTS) * len(orders.orders())


def registration() -> str:
    code = (
        b"".join(
            Path(module.__file__).read_bytes()
            for module in (one_disc, disc_reader, sweep, more, untwist, reader, orders)
        )
        + Path(__file__).read_bytes()
    )
    return hashlib.sha256(
        json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()
    ).hexdigest()


def rivals_of(order: orders.Order) -> list[orders.Order]:
    """RIVALS other orders of the list in the language of the order (Latin where it has too few), spread over the list."""
    others = [one for one in orders.orders() if one.language == order.language and one.key != order.key]
    if len(others) < RIVALS:
        others = [one for one in orders.orders() if one.language == orders.LATIN and one.key != order.key]
    return [others[at] for at in np.linspace(0, len(others) - 1, RIVALS).astype(int)]


def judged(text: Written, rule: str, order: orders.Order, rng: np.random.Generator, starts: int = STARTS) -> Judged:
    """A text read under a rule with the order given, and its null (module, Reader, Null)."""
    uni, chain = orders.order_language(order)
    own = read_with_order(text.lines, text.kinds, more.turns_of(text.words, rule), uni, chain, starts, rng)
    mixed = reordered(text, rng)
    null = read_with_order(mixed.lines, text.kinds, more.turns_of(mixed.words, rule), uni, chain, starts, rng)
    return Judged(text.size, own.values, float(null.values.max()), own.places)


def level_of(text: Written, rule: str, order: orders.Order, rng: np.random.Generator, starts: int = STARTS) -> float:
    """The best start of a text under a rule with an order, bits a symbol (a rival: no null, no places)."""
    uni, chain = orders.order_language(order)
    return float(
        read_with_order(text.lines, text.kinds, more.turns_of(text.words, rule), uni, chain, starts, rng).values.max()
    )


def read_with_order(
    lines: one_disc.Lines,
    kinds: np.ndarray,
    turns: np.ndarray,
    uni: np.ndarray,
    chain: np.ndarray,
    starts: int,
    rng: np.random.Generator,
) -> Read:
    """EM over the table from `starts` random tables under the turns given: the log2 likelihood a symbol of every start, the best table, the places it reads."""
    symbols, there = one_disc.padded(lines)
    values, best = [], None
    for _ in range(starts):
        value, table = sweep.fitted(symbols, there, turns, kinds, uni, chain, NO_AUTOKEY, rng, restarts=1)
        if best is None or value > max(values):
            best = table
        values.append(value)
    posterior = sweep.read(symbols, there, turns, best, uni, chain, NO_AUTOKEY, TURNED)[1]
    return Read(np.array(values), best, posterior.argmax(-1))


def planted(
    lines: one_disc.Lines, kinds: np.ndarray, turns: np.ndarray, places: np.ndarray, rng: np.random.Generator
) -> one_disc.Lines:
    """
    A plain text written under the turns of a text in its shape: `places` (the place of every plain letter, as many
    as the text has symbols), at every symbol of the text a symbol of the same kind standing on the row place +
    turn (its kind's symbols dealt to the rows, disc_reader.symbols_of_moves). No filler, no slips.
    """
    homophones = {
        int(kind): disc_reader.symbols_of_moves(np.flatnonzero(kinds == kind), rng) for kind in np.unique(kinds)
    }
    out, at = [], 0
    for number, line in enumerate(lines):
        row, position = [], 0
        for word in line:
            written = []
            for symbol in word:
                on_row = (int(places[at]) + int(turns[number, position])) % PLACES
                written.append(int(rng.choice(homophones[int(kinds[symbol])][on_row])))
                at += 1
                position += 1
            row.append(tuple(written))
        out.append(row)
    return out


def true_level(
    lines: one_disc.Lines, kinds: np.ndarray, turns: np.ndarray, places: np.ndarray, uni: np.ndarray, chain: np.ndarray
) -> float:
    """The log2 likelihood a symbol of a planted text under the table it was written with (read off it)."""
    symbols, there = one_disc.padded(lines)
    counts = np.full((PLACES, len(kinds)), SMOOTHING)
    np.add.at(counts, ((places + turns[there]) % PLACES, symbols[there]), 1.0)
    table = disc_reader.by_kind(counts, kinds)
    return sweep.read(symbols, there, turns, table, uni, chain, NO_AUTOKEY, TURNED)[0] / int(there.sum())


def letters_back(read: np.ndarray, lines: one_disc.Lines, places: np.ndarray) -> float:
    """The share of the places read [line][position] that are the places planted."""
    return float((np.concatenate(reader.flat(read, lines)) == places).mean())


def reordered(text: Written, rng: np.random.Generator) -> Written:
    """The words of every line in another order, a word with its symbols."""
    ways = [rng.permutation(len(line)) for line in text.lines]
    return Written(
        [[line[at] for at in way] for line, way in zip(text.words, ways)],
        [[line[at] for at in way] for line, way in zip(text.lines, ways)],
        text.kinds,
    )


@dataclass(frozen=True)
class Part:
    """A rule and a cut under every PART_SPLIT-th order of the list, from the `split`-th on."""

    cut: str
    rule: str
    split: int

    @property
    def orders(self) -> tuple[orders.Order, ...]:
        return orders.orders()[self.split :: PART_SPLIT]

    def key(self, order: orders.Order) -> str:
        return f"{order.key} {self.rule} {self.cut}"


@dataclass(frozen=True, eq=False)
class Written:
    """A text the rules read: its words (what the features of a rule see), their symbols as numbers, the kind of every symbol."""

    words: list[list[sweep.Word]]
    lines: one_disc.Lines
    kinds: np.ndarray

    @classmethod
    def of(cls, cut: str) -> Written:
        """The eight pages of state_sweep under a cut."""
        words = sweep.written(cut)
        lines, kinds = sweep.numbered(words)
        return cls(words, lines, kinds)

    def with_lines(self, lines: one_disc.Lines) -> Written:
        """Other symbols at the same places (a planted text): the words stay, the rule reads its turns off them."""
        return Written(self.words, lines, self.kinds)

    @property
    def size(self) -> int:
        return one_disc.symbols_in(self.lines)


@dataclass(frozen=True, eq=False)
class Read:
    """What EM found: the log2 likelihood a symbol of every start, the best table, the places it reads [line][position]."""

    values: np.ndarray
    table: np.ndarray
    places: np.ndarray


@dataclass(frozen=True, eq=False)
class Judged:
    """A text read with the order given: its starts (bits a symbol), the best start of its null, the places read."""

    symbols: int
    values: np.ndarray
    null: float
    places: np.ndarray

    @property
    def best(self) -> float:
        return float(self.values.max())

    @property
    def above_null(self) -> float:
        return self.best - self.null

    def record(self) -> dict:
        return {
            "best": round(self.best, 4),
            "null": round(self.null, 4),
            "values": [round(float(value), 4) for value in self.values],
            "above_null": round(self.above_null, 4),
            "above_starts": round(self.best - float(np.median(self.values)), 4),
            "at_best": int((self.values >= self.best - SAME_LEVEL).sum()),
            "starts": len(self.values),
            "symbols": self.symbols,
        }


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
