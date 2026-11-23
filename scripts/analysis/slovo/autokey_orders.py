"""
The autokey on the plain place before under every order of the alphabet on the row a human could hold in mind
(a family for the pool): the reader of autokey_reader.py with the order given, the battery of tests at the end.

RemoteFox, 10 Nov 2026: "co když prostě nastavíš něco (budu říkat zobáček …) na písmeno co chceš zašifrovat";
"nastavím disk na poslední písmeno předchozího slova, nebo tak něco"; 19 Nov: "pak bruteforce po autoklicich na X
ruznych variant"; 20 Nov: "tohle zapis do skillu jakoze se ma pouzivat pokazdy kdyz zkousime neco bruteforcovat";
23 Nov ~10:00, to the wheel agent: "zbytek pak udelej". The autokey with the order of the alphabet searched from a
random start is not found (the wheel agent's probes of 23 Nov: six searches, 0 of about 50 starts); with the order
given, it is. So the orders are proposed here, as data, and each is read.

Orders    (the agent's axes, not RemoteFox's; `list` prints them all with where each comes from) a class is the set
          of letters one place of the row carries, a class on the place `places` gives it.
          a  Latin: the alphabet in its order under another folding of its letters into 17 classes (i/j, u/v,
             c/k/q, x, y, z merged or dropped, h dropped, p beside f or b); latin17 itself is the link to state_sweep
             (I358: there the order was the alphabet in its order and the multiplier hidden).
          b  every other language of the battery (box.battery.models.MEDIEVAL): the classes of latin17, and the
             language's own seventeen commonest letters as classes, the others to a neighbour or dropped; the
             alphabet of every corpus is a to z (no diacritics), so its natural order is the order of a to z.
          c  every language: the vowels first and then the consonants (the consonants first is the same order
             turned on the row), and the classes by how common they are in the language, commonest first.
          d  the five places of the row whose signs the text never writes (`v`, 169v, 170, 171, 172;
             box.sources.wheel.row) carry no letter: the alphabet in pairs (ab cd ef gh ik lm no pq rs tu xy z),
             twelve classes on the twelve written places; or the seventeen classes of latin17 with the last five
             (o r s t u), or the first five (a b c d e), on the five special places. Laid going round the row from
             any place in either direction, the written places taking their classes in turn and the special ones
             theirs.
          e  the vowels on the five special places, the twelve consonants of latin17 on the twelve written ones
             (latin17 has exactly five vowels and twelve consonants).
          Two orders one turns into the other by a turn, a mirror or a step of the row (place -> a * place + b)
          read alike (the table and k take it up, but for the first symbol of a line): one of them is kept.
Members   an order x k (1 to 16) x a cut (`core`, `front`; not `across`: on planted Latin no start of 24 reaches
          the truth, autokey_reader.py) x a text (`eight`: state_sweep's eight pages, his readings where he read; `four`: his four pages;
          `zl_a`, `zl_b`: the pages ZL gives the language A or B, his readings where he read). The language of a
          member is its order's.
A member  autokey_reader.judged with the starts the text needs; the battery where the best start stands MARGIN
          bits a symbol above the null, on the first BATTERY_PLACES places (it takes about 7 minutes there; on all
          of ZL B it would take most of an hour); on the first member of a job also its own planted text (its
          order, its k, the shape of its text) read the same way, in every PLANT_BATTERY_EVERY-th job through the
          battery whatever the margin.
Read      `summary`: the members found, by how far above their nulls, with the battery and the letters read;
          per axis and text how many members and how far the best stands; the planted texts of the jobs.
Check     `check`: (i) texts planted with orders of the list (not the alphabet in its order) found and read by the
          battery; (ii) a text planted with an order not on the list found by no member; (iii) the planted texts
          with the words of every line in another order not found.
Not built the page as a stretch with its own table (eight anchors only); a key word before the alphabet (no small
          bounded list of words); the orders of d and e in other languages than Latin.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_orders.py list > results/2026-11-23_autokey_orders/orders_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_orders.py check --which i --only 0,1,2 > results/2026-11-23_autokey_orders/check_i_0_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_orders.py sample --orders a000 --ks 1-16 --cuts core --texts eight
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_orders.py jobs > autokey_orders_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_orders.py run --part 0 --checkpoint results/2026-11-23_autokey_orders/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/autokey_orders.py summary checkpoints/autokey_orders_*.json > results/2026-11-23_autokey_orders/autokey_orders_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import time
import hashlib
import argparse
import functools
import itertools
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import report
from box import sources
from box.battery import models
from box.wheel import readback
from box.control import streams
from box.plaintext import latin17
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import disc_reader
from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc
from analysis.slovo import autokey_reader as reader

JOB = "autokey_orders"
FORMAT = "autokey_orders/1"
PLACES = reader.PLACES
LETTERS = "abcdefghijklmnopqrstuvwxyz"
VOWELS = "aeiou"
LATIN = "latin"
KS = tuple(range(1, PLACES))
CUTS = ("core", "front")
TEXTS = ("eight", "four", "zl_a", "zl_b")
SECONDS = {"eight": 65, "four": 115, "zl_a": 160, "zl_b": 220}
BATTERY_SECONDS = 420
PLANT_BATTERY_EVERY = 25
BATTERY_PLACES = 4000
PART_SECONDS = 1500
PLANT_SKIPPED = 300
SHOWN = 30
READ = 300
PAIRS12 = ("ab", "cd", "ef", "gh", "ijk", "lm", "no", "pq", "rs", "tuvw", "xy", "z")
NEIGHBOURS = {
    "a": "e",
    "b": "pv",
    "c": "kqs",
    "d": "t",
    "e": "i",
    "f": "pv",
    "g": "ck",
    "h": "",
    "i": "jy",
    "j": "iy",
    "k": "cq",
    "l": "r",
    "m": "n",
    "n": "m",
    "o": "u",
    "p": "bf",
    "q": "ck",
    "r": "l",
    "s": "zx",
    "t": "d",
    "u": "vw",
    "v": "uw",
    "w": "vu",
    "x": "sc",
    "y": "ij",
    "z": "sc",
}


def main() -> None:
    args = parse_args()
    if args.command == "list":
        print(describe_orders())
        return
    if args.command == "jobs":
        for part in range(len(parts())):
            print(f"{JOB}: run --part {part} --job {JOB}_{part:05d}")
        return
    if args.command == "summary":
        print(describe_summary([Path(name) for name in args.files]))
        return
    if args.command == "check":
        only = [int(one) for one in args.only.split(",")] if args.only else None
        for line in described_check(args.which, args.text, only):
            print(line, flush=True)
        return
    if args.command == "sample":
        describe_sample(args)
        return
    run_part(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="every order with where it comes from, and the count of members and parts")
    runner = commands.add_parser(
        "run", help="the members of a part: an order, a k, a cut, a text read with the order given, the battery"
    )
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--limit", type=int, default=0, help="only the first members of the part (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    commands.add_parser("jobs", help="the lines of the job file")
    summary = commands.add_parser(
        "summary", help="over the checkpoints of finished jobs: the members found, the battery, the text"
    )
    summary.add_argument("files", nargs="+")
    check = commands.add_parser("check", help="the control with planted texts (module, Check)")
    check.add_argument("--which", choices=("i", "ii", "iii"), required=True)
    check.add_argument("--text", default="eight", choices=TEXTS)
    check.add_argument(
        "--only",
        default="",
        help="only these of the planted orders (i, iii) or of the members (ii), by number, comma separated",
    )
    sample = commands.add_parser("sample", help="members on the manuscript, printed (a probe of time and record)")
    sample.add_argument("--orders", required=True, help="keys of orders, comma separated")
    sample.add_argument("--ks", default="5", help="k or a range a-b")
    sample.add_argument("--cuts", default="core")
    sample.add_argument("--texts", default="eight")
    sample.add_argument("--battery", action="store_true", help="the battery on every member whatever the margin")
    return parser.parse_args()


@functools.cache
def orders() -> tuple[Order, ...]:
    """Every order of the family (module, Orders), one of every set that a turn, a mirror or a step of the row makes alike."""
    out: list[Order] = []
    seen: set = set()
    for order in [*merged_latin(), *other_languages(), *vowels_and_frequency(), *special_places()]:
        same = (order.language, order.classes, canonical(order.places))
        if same in seen:
            continue
        seen.add(same)
        out.append(order)
    counted: collections.Counter = collections.Counter()
    keyed = []
    for order in sorted(out, key=lambda one: one.axis):
        keyed.append(
            Order(
                f"{order.axis}{counted[order.axis]:03d}",
                order.axis,
                order.language,
                order.classes,
                order.places,
                order.source,
            )
        )
        counted[order.axis] += 1
    return tuple(keyed)


def merged_latin() -> list[Order]:
    """Axis a: Latin, the alphabet in its order under foldings into 17 classes."""
    out = [
        in_alphabet(
            "a",
            LATIN,
            latin17_folding(),
            "latin17 (j y > i, k q > c, v w > u, x z > s, p > f): the alphabet of state_sweep, I358",
        )
    ]
    for dropped in ("x", "y", "xy"):
        folding = latin17_folding() | {letter: "" for letter in dropped}
        out.append(in_alphabet("a", LATIN, folding, f"latin17 with {' and '.join(dropped)} dropped, not folded"))
    p_ways = {"p > f": {}, "f > p": {"f": "p", "p": "p"}, "p > b": {"p": "b"}}
    for way, changed in p_ways.items():
        if way != "p > f":
            out.append(in_alphabet("a", LATIN, latin17_folding() | changed, f"latin17 with {way}"))
    for kept in ("j", "v", "q", "x", "y"):
        for way, changed in p_ways.items():
            folding = latin17_folding() | changed | {kept: kept, "h": ""}
            if kept == "v":
                folding["w"] = "v"
            out.append(in_alphabet("a", LATIN, folding, f"latin17 with {kept} a letter of its own, h dropped, {way}"))
    out.append(
        in_alphabet(
            "a", LATIN, latin17_folding() | {"p": "p", "h": ""}, "latin17 with p a letter of its own, h dropped"
        )
    )
    return out


def other_languages() -> list[Order]:
    """Axis b: every other language of the battery, its alphabet a to z in its order: the classes of latin17, its own seventeen commonest letters."""
    out = []
    for language in models.MEDIEVAL:
        if language == LATIN:
            continue
        out.append(in_alphabet("b", language, latin17_folding(), f"{language}, a to z folded as latin17"))
        shares = letter_shares(language)
        heads = sorted(sorted(LETTERS, key=lambda letter: -shares[letter])[:PLACES])
        folding = {}
        for letter in LETTERS:
            if letter in heads:
                folding[letter] = letter
                continue
            folding[letter] = next((other for other in NEIGHBOURS[letter] if other in heads), "")
        out.append(
            in_alphabet(
                "b",
                language,
                folding,
                f"{language}, its seventeen commonest letters a to z, the others to a neighbour or dropped",
            )
        )
    return out


def vowels_and_frequency() -> list[Order]:
    """Axis c: every language, the classes of latin17 with the vowels first, and by how common they are."""
    out = []
    classes = folded_classes(latin17_folding())
    vowels_first = tuple(sorted(classes, key=lambda one: (one[0] not in VOWELS, one[0])))
    for language in models.MEDIEVAL:
        out.append(
            Order(
                "",
                "c",
                language,
                vowels_first,
                tuple(range(PLACES)),
                f"{language}, latin17, the vowels a e i o u first, then the consonants",
            )
        )
        uni, _ = class_counts(language, classes)
        by_frequency = tuple(classes[at] for at in np.argsort(-uni, kind="stable"))
        out.append(
            Order(
                "", "c", language, by_frequency, tuple(range(PLACES)), f"{language}, latin17, the commonest class first"
            )
        )
    return out


def special_places() -> list[Order]:
    """Axes d and e: the five special places of the row carry no letter, the last five, the first five, or the vowels."""
    out = []
    classes = folded_classes(latin17_folding())
    vowels = tuple(one for one in classes if one[0] in VOWELS)
    consonants = tuple(one for one in classes if one[0] not in VOWELS)
    for start in range(PLACES):
        for way in (1, -1):
            written, special = around(start, way)
            told = f"going round the row from place {start} {'up' if way == 1 else 'down'}"
            out.append(
                Order(
                    "",
                    "d",
                    LATIN,
                    PAIRS12,
                    written,
                    f"Latin in pairs on the twelve written places, the special ones empty, {told}",
                )
            )
            out.append(
                Order(
                    "",
                    "d",
                    LATIN,
                    classes,
                    written + special,
                    f"latin17, the first twelve on the written places, the last five on the special ones, {told}",
                )
            )
            out.append(
                Order(
                    "",
                    "d",
                    LATIN,
                    classes,
                    special + written,
                    f"latin17, the first five on the special places, the other twelve on the written ones, {told}",
                )
            )
            out.append(
                Order(
                    "",
                    "e",
                    LATIN,
                    vowels + consonants,
                    special + written,
                    f"latin17, the vowels on the special places, the consonants on the written ones, {told}",
                )
            )
    return out


def around(start: int, way: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """The written places and the special ones of the row in the order of a walk round it from `start`."""
    walk = [(start + way * step) % PLACES for step in range(PLACES)]
    return tuple(place for place in walk if place not in special()), tuple(
        place for place in walk if place in special()
    )


@functools.cache
def special() -> tuple[int, ...]:
    """The places of the row whose signs the text never writes: `v` and the numbered signs 169v, 170, 171, 172."""
    return tuple(
        at for at, item in enumerate(sources.wheel.row()[:PLACES]) if item.text == "v" or item.text.startswith("@")
    )


def latin17_folding() -> dict[str, str]:
    return {letter: latin17.FOLD17.get(letter, letter) for letter in LETTERS}


def in_alphabet(axis: str, language: str, folding: dict[str, str], source: str) -> Order:
    """The classes of a folding (letter -> the letter of its class, "" dropped) in the order of their letters, on the places 0 to 16."""
    classes = folded_classes(folding)
    if len(classes) != PLACES:
        raise ValueError(f"{source}: {len(classes)} classes, not {PLACES}")
    return Order("", axis, language, classes, tuple(range(PLACES)), source)


def folded_classes(folding: dict[str, str]) -> tuple[str, ...]:
    """[class] its letter first and then the letters folded into it, the classes in the order of their letters."""
    members: dict[str, list[str]] = collections.defaultdict(list)
    for letter in LETTERS:
        if folding.get(letter, letter):
            members[folding.get(letter, letter)].append(letter)
    return tuple(head + "".join(sorted(set(own) - {head})) for head, own in sorted(members.items()))


def canonical(places: tuple[int, ...]) -> tuple[int, ...]:
    """The least of the places under every turn, mirror and step of the row (place -> a * place + b)."""
    return min(tuple((a * place + b) % PLACES for place in places) for a in range(1, PLACES) for b in range(PLACES))


@functools.cache
def corpus_lines(language: str) -> tuple[str, ...]:
    """The lines of the texts of a language the battery's models are built from (box.battery.models.train_languages17), as far as they read."""
    out, read = [], 0
    for line in sources.corpora.words(language, tokenizer="model", held_out=models.HELD_OUT.get(language)):
        text = "".join(line)
        out.append(text)
        read += len(text)
        if read >= readback.LANG_CHARACTERS:
            break
    return tuple(out)


@functools.cache
def class_counts(language: str, classes: tuple[str, ...]) -> tuple[np.ndarray, np.ndarray]:
    """
    The counts of the classes [class] and of a class after a class [class][class] in the texts of a language, as
    the battery counts its 17 classes (letters across words and lines, readback.LANG_LETTERS of them, + 0.5);
    letters in no class dropped.
    """
    folded = folder(classes)
    taken, out = 0, []
    for line in corpus_lines(language):
        one = folded(line)
        out.append(one)
        taken += len(one)
        if taken >= readback.LANG_LETTERS:
            break
    stream = np.frombuffer("".join(out).encode(), dtype=np.uint8) - ord("A")
    size = len(classes)
    uni = np.bincount(stream, minlength=size) + 0.5
    pairs = (
        np.bincount(stream[:-1].astype(np.int64) * size + stream[1:], minlength=size * size).reshape(size, size) + 0.5
    )
    return uni, pairs


def folder(classes: tuple[str, ...]):
    """A function folding text into one capital letter a class (A for the first), dropping the rest."""
    table = str.maketrans({letter: chr(ord("A") + at) for at, own in enumerate(classes) for letter in own})
    other = re.compile(f"[^A-{chr(ord('A') + len(classes) - 1)}]")
    return lambda text: other.sub("", text.translate(table))


@functools.cache
def letter_shares(language: str) -> dict[str, float]:
    uni, _ = class_counts(language, tuple(LETTERS))
    return {letter: float(share) for letter, share in zip(LETTERS, uni / uni.sum())}


@functools.cache
def order_language(order: Order) -> tuple[np.ndarray, np.ndarray]:
    """The language of an order over the places: the first place of a line [17], a place after a place [17][17]."""
    uni, pairs = class_counts(order.language, order.classes)
    return reader.places_language(uni, pairs, np.array(order.places))


def plain_places(order: Order, count: int) -> np.ndarray:
    """
    `count` letters of a text of the order's language folded into its classes, as their places: the text the models
    leave out where there is one (untwist.letters_of), its first PLANT_SKIPPED words skipped.

    Raises:
        ValueError: The texts of the language have fewer letters.
    """
    folded = folder(order.classes)
    out: list[int] = []
    skipped = 0
    for line in sources.corpora.words(order.language, tokenizer="model", only=models.HELD_OUT.get(order.language)):
        for word in line:
            one = folded(word)
            if not one:
                continue
            if skipped < PLANT_SKIPPED:
                skipped += 1
                continue

            out += [order.places[ord(letter) - ord("A")] for letter in one]
            if len(out) >= count:
                return np.array(out[:count])
    raise ValueError(f"the texts of {order.language!r} have fewer than {count} letters")


@functools.cache
def members() -> tuple[Member, ...]:
    """Every member (module, Members), by text, cut, order and k."""
    out = []
    for text in TEXTS:
        for cut in CUTS:
            for order in orders():
                out += [Member(order.key, k, cut, text) for k in KS]
    return tuple(out)


@functools.cache
def parts() -> tuple[tuple[Member, ...], ...]:
    """
    The members cut into parts of about PART_SECONDS with the planted text of the first member, a part one text;
    every PLANT_BATTERY_EVERY-th part also runs the battery on that planted text (BATTERY_SECONDS more).
    """
    out = []
    for text in TEXTS:
        own = [member for member in members() if member.text == text]
        size = max(1, (PART_SECONDS - SECONDS[text]) // SECONDS[text])
        out += [tuple(own[at : at + size]) for at in range(0, len(own), size)]
    return tuple(out)


@functools.cache
def by_key() -> dict[str, Order]:
    return {order.key: order for order in orders()}


def run_part(args: argparse.Namespace) -> None:
    reg = registration()
    mine = parts()[args.part]
    if args.limit:
        mine = mine[: args.limit]
    print(f"{JOB} {FORMAT} registration {reg[:16]}; part {args.part}/{len(parts())}: {len(mine)} members", flush=True)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = sweep.load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "part": args.part,
        "members": {},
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
    for member in mine:
        if member.key in record["members"]:
            continue

        record["members"][member.key] = judged(
            member, whole_way=not record["members"], plant_battery=args.part % PLANT_BATTERY_EVERY == 0
        )
        progress.advance(1, member.key)
        print(f"{member.key}: {json.dumps(record['members'][member.key])}", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


def judged(
    member: Member,
    whole_way: bool = False,
    lines: one_disc.Lines | None = None,
    battery: bool = False,
    keep_places: bool = False,
    plant_battery: bool = True,
) -> dict:
    """
    One member (module, A member); whole_way: the member's own planted text read the same way, and with
    plant_battery through the battery whatever the margin; `lines` in place of the text (a planted one), of the
    text's shape; battery: the battery whatever the margin; keep_places: the places read, under `places`.
    """
    started = time.time()
    order = by_key()[member.order]
    own, kinds = reader.text_of(member.text, member.cut)
    lines = lines or own
    uni, chain = order_language(order)
    rng = streams.np_rng(SEED, JOB, member.key)
    found = reader.judged(lines, len(kinds), member.k, uni, chain, reader.starts_for(member.text), rng)
    out = told(found, order, lines, battery or found.found)
    if whole_way:
        places = plain_places(order, found.symbols)
        plant = reader.planted(own, kinds, places, member.k, streams.np_rng(SEED, JOB, "plant", member.key))
        planted = reader.judged(plant, len(kinds), member.k, uni, chain, reader.starts_for(member.text), rng)
        out["planted"] = told(planted, order, plant, plant_battery) | {
            "back": round(float((np.concatenate(reader.flat(planted.places, plant)) == places).mean()), 4)
        }
    if keep_places:
        out["places"] = found.places
    out["seconds"] = round(time.time() - started)
    return out


def told(found: reader.Judged, order: Order, lines: one_disc.Lines, battery: bool) -> dict:
    """What a member keeps: its levels and gaps; with `battery` the battery on its first places and the letters read."""
    out = {
        "best": round(found.best, 4),
        "null": round(found.null, 4),
        "above_null": round(found.above_null, 4),
        "above_starts": round(found.above_starts, 4),
        "at_best": found.at_best,
        "starts": found.starts,
        "symbols": found.symbols,
        "found": found.found,
        "battery": None,
        "read": None,
    }
    if battery:
        judged_by = untwist.judged_by_battery(first_places(reader.sections_of(found.places, lines)), seed=0)
        out.update({key: judged_by[key] for key in ("battery", "latin", "language", "A_best")})
        out["read"] = spelled(found.places, lines, order)
    return out


def first_places(sections: untwist.Sections) -> untwist.Sections:
    """The first lines of a reading, up to BATTERY_PLACES places (the battery takes minutes on the eight pages, on ZL B most of an hour)."""
    out, held = [], 0
    for section in sections:
        if held >= BATTERY_PLACES:
            break
        out.append(section)
        held += sum(len(word) for word in section)
    return out


def spelled(places: np.ndarray, lines: one_disc.Lines, order: Order) -> str:
    """The places read as the letters of their classes (the first letter of a class; `?` on a place no class lies on)."""
    letter = ["?"] * PLACES
    for own, place in zip(order.classes, order.places):
        letter[place] = own[0]
    words = []
    for at, line in enumerate(lines):
        read = iter(places[at].tolist())
        words += ["".join(letter[next(read)] for _ in word) for word in line]
    return " ".join(words)[:READ]


def describe_orders() -> str:
    out = [f"{JOB} {FORMAT}: {len(orders())} orders, {len(members())} members in {len(parts())} parts"]
    for axis, own in itertools.groupby(orders(), key=lambda order: order.axis):
        own = list(own)
        out.append(f"\naxis {axis}: {len(own)} orders")
        for order in own:
            laid = (
                ""
                if order.places == tuple(range(len(order.classes)))
                else f"  places {' '.join(map(str, order.places))}"
            )
            out.append(f"  {order.key} {order.language:14s} {' '.join(order.classes)}{laid}\n       {order.source}")
    cost = collections.Counter()
    first = {}
    for at, part in enumerate(parts()):
        text = part[0].text
        first.setdefault(text, at)
        cost[text] += (len(part) + 1) * SECONDS[text] + (BATTERY_SECONDS if at % PLANT_BATTERY_EVERY == 0 else 0)
    out.append(
        "\nthe cost, core-hours by text (seconds a member on one core "
        + ", ".join(f"{text} {SECONDS[text]}" for text in TEXTS)
        + f"; a part also reads its first member's planted text, every {PLANT_BATTERY_EVERY}th part runs the battery on it, {BATTERY_SECONDS} s):"
    )
    for text, seconds in cost.items():
        own = [part for part in parts() if part[0].text == text]
        out.append(
            f"  {text}: {seconds / 3600:.0f} in {len(own)} parts of {len(own[0])} members, the lines {first[text]} to {first[text] + len(own) - 1} of the job file"
        )
    out.append(f"  together {sum(cost.values()) / 3600:.0f}")
    return "\n".join(out)


def described_check(which: str, text: str, only: list[int] | None = None):
    """
    The control (module, Check) on a text of the shape of `text`, the cut `core`. Prediction before the numbers:
    (i) every planted order is found (the best start MARGIN above the null) and its letters come back (>= 0.95),
    the battery reads Latin (letters inside words of the dictionary well above its nulls); (ii) no order of the
    list is found on a text planted with a random order; (iii) the shuffled planted texts are not found.
    """
    prediction = {
        "i": "every planted order found, its letters back, the battery reads it",
        "ii": "no member found",
        "iii": "nothing found",
    }[which]
    yield f"{JOB} check ({which}) on {text} core; prediction: {prediction}"
    own, kinds = reader.text_of(text, "core")
    size = sum(len(word) for line in own for word in line)
    if which == "ii":
        rng = streams.np_rng(SEED, JOB, "check", "outside", text)
        k = 5
        foreign = Order(
            "random",
            "-",
            LATIN,
            by_key()["a000"].classes,
            tuple(int(one) for one in rng.permutation(PLACES)),
            "a random order",
        )
        listed = {(order.language, order.classes, canonical(order.places)) for order in orders()}
        plant = reader.planted(own, kinds, plain_places(foreign, size), k, rng)
        tried = [order for order in orders() if order.language == LATIN]
        tried = [Member(order.key, k, "core", text) for order in tried[:: max(1, len(tried) // 12)]]
        tried += [Member("a000", other, "core", text) for other in KS if other != k]
        yield (
            f"planted Latin (latin17) in the random order {' '.join(map(str, foreign.places))} (on the list: {(LATIN, foreign.classes, canonical(foreign.places)) in listed}), k {k}; "
            f"read by Latin orders of the list at k {k}, and by a000 at every other k"
        )
        for at, member in enumerate(tried):
            if only is None or at in only:
                yield described(judged(member, lines=plant), member.order, member.k)
        return

    for at, (key, k) in enumerate(check_orders()):
        if only is not None and at not in only:
            continue

        order = by_key()[key]
        rng = streams.np_rng(SEED, JOB, "check", key, k, text)
        places = plain_places(order, size)
        plant = reader.planted(own, kinds, places, k, rng)
        if which == "iii":
            plant = reader.shuffled(plant, rng)
            places = None
        found = judged(Member(key, k, "core", text), lines=plant, battery=which == "i", keep_places=places is not None)
        back = (
            float((np.concatenate(reader.flat(found.pop("places"), plant)) == places).mean())
            if places is not None
            else None
        )
        yield described(found, key, k, back) + f"\n      {order.source}"


def check_orders() -> list[tuple[str, int]]:
    """The orders the control plants, one of each kind that is not the alphabet in its order, with a k each."""
    wanted = [
        ("a", "h dropped"),
        ("b", "italian, its seventeen"),
        ("c", "latin, latin17, the vowels"),
        ("c", "latin, latin17, the commonest"),
        ("d", "Latin in pairs"),
        ("d", "the last five"),
        ("d", "the first five"),
        ("e", "the vowels on the special"),
    ]
    out = []
    for at, (axis, told_by) in enumerate(wanted):
        order = next(order for order in orders() if order.axis == axis and told_by in order.source)
        out.append((order.key, (3, 5, 7, 11, 13, 2, 9, 16)[at]))
    return out


def described(found: dict, key: str, k: int, back: float | None = None) -> str:
    line = f"  {key} k {k}: best {found['best']:.4f}, null {found['null']:.4f}, above the null {found['above_null']:+.4f}, at the best level {found['at_best']} of {found['starts']}; found {found['found']}"
    if back is not None:
        line += f"; letters back {back:.3f}"
    if found["battery"]:
        tests = found["battery"]
        line += f"\n      battery C z {tests['C_latin'][1]:+.1f}, d2 {tests['d2'][0]:.2f} (z {tests['d2'][1]:+.1f}), E {tests['E_covered'][0]:.2f} (z {tests['E_covered'][1]:+.1f}); test A {found['language']}"
        line += f"\n      reads {found['read'][:120]}\n      the solver {found['latin'][:120]}"
    return line + f"; {found['seconds']} s"


def describe_sample(args: argparse.Namespace) -> None:
    first, _, last = args.ks.partition("-")
    ks = range(int(first), int(last or first) + 1)
    for text in args.texts.split(","):
        for cut in args.cuts.split(","):
            for key in args.orders.split(","):
                for k in ks:
                    member = Member(key, k, cut, text)
                    found = judged(member, battery=args.battery)
                    print(f"{member.key}: {json.dumps(found)}", flush=True)


def describe_summary(files: list[Path]) -> str:
    """
    The members of finished jobs (module, Read).

    Raises:
        ValueError: The checkpoints are of more than one registration.
    """
    found: dict[str, dict] = {}
    planted: dict[str, dict] = {}
    registrations = set()
    unfinished = 0
    for path in files:
        record = json.loads(path.read_bytes())
        registrations.add(record["registration"])
        unfinished += not record["finished"]
        found.update(record["members"])
        planted.update({name: one["planted"] for name, one in record["members"].items() if "planted" in one})
    if len(registrations) > 1:
        raise ValueError(f"checkpoints of {len(registrations)} registrations")

    out = [
        f"{JOB} {FORMAT}: {len(found)} members of {len(members())} in {len(files)} checkpoints, {unfinished} unfinished"
    ]
    backs = [one["back"] for one in planted.values()]
    if backs:
        out.append(
            f"the planted texts of the jobs ({len(backs)}): found {sum(one['found'] for one in planted.values())}, letters back {min(backs):.2f} to {max(backs):.2f}, "
            f"above their nulls {min(one['above_null'] for one in planted.values()):+.3f} to {max(one['above_null'] for one in planted.values()):+.3f}"
        )
    out.append("\naxis text    members  found  above the null: median, most")
    groups: dict[tuple[str, str], list[float]] = collections.defaultdict(list)
    for name, one in found.items():
        member = Member.parsed(name)
        groups[(member.order[0], member.text)].append(one["above_null"])
    for (axis, text), gains in sorted(groups.items()):
        gains_array = np.array(gains)
        out.append(
            f"  {axis}  {text:6s} {len(gains):8d} {int((gains_array >= reader.MARGIN).sum()):6d}   {np.median(gains_array):+.4f}, {gains_array.max():+.4f}"
        )
    out.append(f"\nthe members by how far the best start stands above its null (found at {reader.MARGIN})")
    for name, one in sorted(found.items(), key=lambda item: -item[1]["above_null"])[:SHOWN]:
        order = by_key()[Member.parsed(name).order]
        line = f"  {name:34s} {one['above_null']:+.4f}  at the best level {one['at_best']}/{one['starts']}  {order.language}"
        if one["battery"]:
            tests = one["battery"]
            line += f"; C z {tests['C_latin'][1]:+.1f}, E {tests['E_covered'][0]:.2f} (z {tests['E_covered'][1]:+.1f}), test A {one['language']}\n      {one['read'][:160]}\n      {one['latin'][:160]}"
        out.append(line)
    return "\n".join(out)


def registration() -> str:
    code = (
        b"".join(Path(module.__file__).read_bytes() for module in (one_disc, disc_reader, sweep, untwist, reader))
        + Path(__file__).read_bytes()
    )
    return hashlib.sha256(
        json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()
    ).hexdigest()


@dataclass(frozen=True)
class Order:
    """An order of the alphabet on the row: the language, its classes (the letters one place carries), the place of every class, where it comes from."""

    key: str
    axis: str
    language: str
    classes: tuple[str, ...]
    places: tuple[int, ...]
    source: str


@dataclass(frozen=True)
class Member:
    """An order, the multiplier k on the place before, a cut of a word into symbols, a text."""

    order: str
    k: int
    cut: str
    text: str

    @property
    def key(self) -> str:
        return f"{self.order} k{self.k} {self.cut} {self.text}"

    @classmethod
    def parsed(cls, key: str) -> Member:
        order, k, cut, text = key.split(" ")
        return cls(order, int(k[1:]), cut, text)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
