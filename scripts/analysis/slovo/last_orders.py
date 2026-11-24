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
Battery   where a member is found: its places through box.battery (untwist.judged_by_battery, the null `words`).
Merged    what state_sweep.written merges (a symbol in fewer than move_reader.RARE places is the `rest` of its
          kind); the classes of the order.
Assumed   by the agent: what state_sweep assumes of a rule; the mode `last`; one table for the whole text; the
          language a bigram; the margin; the rivals.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py rates --cut core --rule ends_y.last.line.5
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py check --which i --cuts core > results/2026-11-24_last_orders/check_i_core_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py sample --orders a000,c001 --rules ends_y.last.line.5 --cuts core
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py size
"""

from __future__ import annotations

import sys
import json
import time
import argparse
from dataclasses import dataclass

import numpy as np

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
NO_AUTOKEY = sweep.pair_of(0)
TURNED = (np.arange(PLACES)[None, :] + np.arange(PLACES)[:, None]) % PLACES


def main() -> None:
    args = parse_args()
    if args.command == "size":
        print(describe_size())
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
    turns = more.turns_of(text.words, rule)
    places = orders.plain_places(order, text.size)
    plant = text.with_lines(planted(text.lines, text.kinds, turns, places, rng))
    level = true_level(plant.lines, text.kinds, turns, places, *orders.order_language(order))
    if shuffled:
        plant = reordered(plant, rng)
    found = judged(plant, rule, order, rng)
    rivals = {rival.key: level_of(plant, rule, rival, rng) for rival in rivals_of(order)}
    above_rivals = found.best - float(np.median(list(rivals.values())))
    is_found = found.above_null >= MARGIN and above_rivals >= MARGIN
    out = (
        f"  {cut} {rule}, planted {order.key}{' (words in another order)' if shuffled else ''}: the true table {level:.4f}, best {found.best:.4f}, "
        f"null {found.null:.4f}, above the null {found.above_null:+.4f}; rivals {' '.join(f'{key} {value:.4f}' for key, value in rivals.items())}, "
        f"above their median {above_rivals:+.4f}; found {is_found}"
    )
    if not shuffled:
        hits = int((found.values >= level - SAME_LEVEL).sum())
        out += f"; starts at the level of the truth {hits} of {STARTS}; letters back {letters_back(found.places, plant.lines, places):.3f}"
    if battery:
        out += "\n" + described_battery(found.places, plant.lines, order)
    return out + f"; {time.time() - started:.0f} s\n      {order.source}"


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
                    yield described_battery(found.places, text.lines, order)


def describe_size() -> str:
    """The family the control allows: the rules of the mode `last` whose turn takes few places, every number of times, the cuts, the orders of the list."""
    rules = len(FAMILY_FEATURES) * (PLACES - 1)
    count = rules * len(CUTS) * len(orders.orders())
    return (
        f"{JOB}: {len(FAMILY_FEATURES)} features ({', '.join(FAMILY_FEATURES)}) x {PLACES - 1} numbers of times, the stretch `{FAMILY_STRETCH}` = {rules} rules; "
        f"x {len(CUTS)} cuts x {len(orders.orders())} orders = {count} members on the eight pages; {MEMBER_SECONDS} s a member on one core "
        f"({STARTS} starts for the text and {STARTS} for its null) = {count * MEMBER_SECONDS / 3600:.0f} core-hours; the rivals of a member are the other orders of its rule and cut"
    )


def described_battery(places: np.ndarray, lines: one_disc.Lines, order: orders.Order) -> str:
    judged_by = untwist.judged_by_battery(orders.first_places(reader.sections_of(places, lines)), seed=0)
    tests = judged_by["battery"]
    return (
        f"      battery C z {tests['C_latin'][1]:+.1f}, d2 {tests['d2'][0]:.2f} (z {tests['d2'][1]:+.1f}), E {tests['E_covered'][0]:.2f} (z {tests['E_covered'][1]:+.1f}); "
        f"test A {judged_by['language']}\n      reads {orders.spelled(places, lines, order)[:120]}\n      the solver {judged_by['latin'][:120]}"
    )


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
