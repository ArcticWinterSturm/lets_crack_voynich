"""
Step 3 of the check, the built-on part: the same kind of statement, with the same freedom, on openings that are
NOT writings of one thing.

Statement The proposal took three openings of three words (ring 3, f66r.50, f86v5.7) and a table of five entries
          under which they are one row. The same freedom: any table of at most LARGEST entries of the menu
          (menu.py, 14 entries of the same kind).
Openings  The first three words of every paragraph (P locus that opens one) and of every circle text (C locus),
          and of ring 3 as the project reads it; an opening with a word dropped as noise among its three is left
          out.
Counted   under one table: openings that share their row with another opening ('in a pair')
          under ANY table of at most LARGEST entries: openings that some such table makes one row with another
          opening; different pairs (two openings that stand next to each other when the rows of a table are
          sorted, so a group of three counts as two pairs); different triples
          partners of ring 3: openings that some such table makes one row with the opening of ring 3
Control   The openings dealt anew: the first words dealt among the openings, the second words, the third words,
          each on its own (so no opening is a writing of another, and every place keeps its words). Two ways,
          chosen by the argument: 'all' among all openings, 'hand' among the openings of the same hand. For
          the partners of ring 3 the ring keeps its three words and only the other openings are dealt.
          DEALS_FIXED deals for the single tables, DEALS deals for 'any table'.
Merged    Only what the table says.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> all > t4_openings_all_run.txt
                (and the same with hand > t4_openings_hand_run.txt)
"""

from __future__ import annotations

import sys
import random
import statistics

import numpy

import menu
import strip

LARGEST = 5
DEALS = 150
DEALS_FIXED = 2000
WAYS = {"all": "among all openings", "hand": "among the openings of the same hand"}
SEED = 20261103
FIXED = {
    "place only": frozenset(("place",)),
    "S (place, start)": frozenset(("place", "start")),
    "strict": menu.READER_STRICT,
    "loose": menu.READER_LOOSE,
    "whole menu": frozenset(menu.ENTRIES),
}
ASKED = ("in a pair, any table", "pairs, any table", "triples, any table", "partners of ring 3, any table (ring kept)")


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    openings = [(line, line.words[:3]) for line in lines if (line.kind == "P" and line.opens) or line.kind == "C"]
    openings = [(line, words) for line, words in openings if len(words) == 3 and all(word is not None and not word.mark for word in words)]
    ring = next(at for at, (line, _) in enumerate(openings) if line.where == "f57v.R3")
    kinds: dict[tuple[str, str], int] = {}
    for line, _ in openings:
        kinds[line.kind, line.hand] = kinds.get((line.kind, line.hand), 0) + 1
    print(f"openings of three words: {len(openings)} ({sum(1 for line, _ in openings if line.kind == 'P')} paragraphs, {sum(1 for line, _ in openings if line.kind == 'C')} circle texts); by kind and hand {dict(sorted(kinds.items()))}")

    vocabulary = sorted({(word.text, word.written) for _, words in openings for word in words})
    index = {word: at for at, word in enumerate(vocabulary)}
    tables = list(menu.tables(LARGEST)) + [table for table in FIXED.values() if len(table) > LARGEST]
    names: dict[str, int] = {}
    keys = numpy.zeros((len(tables), len(vocabulary)), dtype=numpy.int64)
    for number, table in enumerate(tables):
        for at, (text, written) in enumerate(vocabulary):
            keys[number, at] = names.setdefault(menu.key(strip.Word(text, written), table), len(names))
    places = numpy.array([[index[word.text, word.written] for word in words] for _, words in openings])
    small = numpy.array([len(table) <= LARGEST for table in tables])
    fixed = {name: tables.index(table) for name, table in FIXED.items()}
    print(f"{len(tables)} tables ({int(small.sum())} of at most {LARGEST} entries), {len(vocabulary)} different words in the openings, {len(names)} different keys")

    print("\n########## the real openings")
    for name, number in fixed.items():
        groups = grouped(keys[number], places)
        print(f"   table {name:18}: openings in a pair {sum(map(len, groups))}, groups {len(groups)}, groups of three or more {sum(1 for group in groups if len(group) > 2)}")
        if name != "whole menu":
            for group in sorted(groups, key=len, reverse=True)[:14]:
                print(f"        {' '.join(menu.key(word, FIXED[name]) for word in openings[group[0]][1]):26} " + " | ".join(f"{openings[at][0].where} h{openings[at][0].hand} {' '.join(word.written for word in openings[at][1])}" for at in group))
    real = asked(keys[small], places, ring)
    print(f"   ANY table of at most {LARGEST} entries: " + ", ".join(f"{name} {value}" for name, value in zip(ASKED, real)))
    least: dict[tuple[int, ...], frozenset[str]] = {}
    for number, table in enumerate(tables):
        if len(table) > LARGEST:
            continue

        for group in grouped(keys[number], places):
            for one in range(len(group)):
                for two in range(one + 1, len(group)):
                    least.setdefault((group[one], group[two]), table)
    print(f"   every pair of openings that some table of at most {LARGEST} entries makes one row ({len(least)} pairs), with the first smallest table that does:")
    for pair, table in sorted(least.items(), key=lambda item: (len(item[1]), item[0])):
        print(f"        {len(table)} ({' '.join(entry for entry in menu.ENTRIES if entry in table):24}) " + " | ".join(f"{openings[at][0].where} h{openings[at][0].hand} {' '.join(word.written for word in openings[at][1])}" for at in pair))

    hands = [line.hand for line, _ in openings]
    way = WAYS[sys.argv[1]]
    truth = {name: sum(map(len, grouped(keys[number], places))) for name, number in fixed.items()}
    truth.update(zip(ASKED, real))
    print(f"\n########## control: the words of the openings dealt anew {way}")
    counts: dict[str, list[int]] = {name: [] for name in list(fixed) + list(ASKED)}
    triple_deals = {name: 0 for name in fixed}
    for _ in range(DEALS_FIXED):
        dealt = deal(places, hands, way, rng, None)
        for name, number in fixed.items():
            groups = grouped(keys[number], dealt)
            counts[name].append(sum(map(len, groups)))
            triple_deals[name] += any(len(group) > 2 for group in groups)
    for _ in range(DEALS):
        found = asked(keys[small], deal(places, hands, way, rng, None), ring)
        kept = asked(keys[small], deal(places, hands, way, rng, ring), ring)
        for name, value in zip(ASKED[:3], found[:3]):
            counts[name].append(value)
        counts[ASKED[3]].append(kept[3])
    for name, values in counts.items():
        label = f"openings in a pair, table {name}" if name in fixed else name
        more = f"; deals with a group of three or more {triple_deals[name]}" if name in fixed else ""
        print(f"   {label:48} real {truth[name]:4d} | {len(values)} deals: {statistics.fmean(values):7.2f} ± {statistics.pstdev(values):5.2f}, largest {max(values):3d}, deals with at least the real count {sum(value >= truth[name] for value in values):4d}{more}")
    spread = sorted(counts[ASKED[3]])
    print(f"   partners of ring 3 in the deals: " + ", ".join(f"{value}: {spread.count(value)}" for value in sorted(set(spread))))


def rows_of(keys: numpy.ndarray, places: numpy.ndarray) -> numpy.ndarray:
    size = int(keys.max()) + 1
    return (keys[..., places[:, 0]] * size + keys[..., places[:, 1]]) * size + keys[..., places[:, 2]]


def grouped(keys: numpy.ndarray, places: numpy.ndarray) -> list[list[int]]:
    """
    The groups of openings that are one row under one table.
    """
    found: dict[int, list[int]] = {}
    for at, row in enumerate(rows_of(keys, places).tolist()):
        found.setdefault(row, []).append(at)
    return [group for group in found.values() if len(group) > 1]


def asked(keys: numpy.ndarray, places: numpy.ndarray, ring: int) -> tuple[int, int, int, int]:
    """
    Over all the tables given: openings in a pair under some table, different pairs, different triples, and the
    openings that some table makes one row with the opening `ring`.
    """
    rows = rows_of(keys, places)
    count = rows.shape[1]
    order = numpy.argsort(rows, axis=1, kind="stable")
    ranked = numpy.take_along_axis(rows, order, axis=1)
    same = ranked[:, 1:] == ranked[:, :-1]
    first, second = order[:, :-1][same], order[:, 1:][same]
    in_pair = numpy.union1d(first, second).size
    pairs = numpy.unique(first * count + second).size
    both = same[:, 1:] & same[:, :-1]
    triples = numpy.unique((order[:, :-2][both] * count + order[:, 1:-1][both]) * count + order[:, 2:][both]).size
    with_ring = int((rows == rows[:, ring : ring + 1]).any(axis=0).sum()) - 1
    return int(in_pair), int(pairs), int(triples), with_ring


def deal(places: numpy.ndarray, hands: list[str], way: str, rng: random.Random, kept: int | None) -> numpy.ndarray:
    """
    The first, second and third words dealt among the openings, each column on its own; `kept` stays as it is.
    """
    out = places.copy()
    groups: dict[str, list[int]] = {}
    for at, hand in enumerate(hands):
        if at != kept:
            groups.setdefault(hand if way.endswith("same hand") else "", []).append(at)
    for group in groups.values():
        for column in range(3):
            values = [int(places[at, column]) for at in group]
            rng.shuffle(values)
            out[group, column] = values
    return out


if __name__ == "__main__":
    main()
