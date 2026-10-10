"""
The openings under four single tables, dealt anew many times: how rare is a group of three openings that are one
row, when no opening is a writing of another?

Tables    reader, used   place start E D P        (the five entries the built-on part needs)
          reader, strict place start E D K P
          reader, loose  strict + B A Y
          start kept     place qo=o E D P         (the finest table of the menu under which the three writings are
                                                  one row: the start is not struck, qo reads as o)
Openings  As in t4_openings.py: the first three words of every paragraph and circle text and of ring 3.
Control   The first, second and third words dealt among the openings, each column on its own; among all openings
          and among the openings of the same hand; DEALS deals each.
Counted   Deals with at least one pair of openings that are one row, with a group of three or more.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t4b_fixed_run.txt
"""

from __future__ import annotations

import random

import numpy

import menu
import strip
from t4_openings import deal
from t4_openings import grouped

DEALS = 5000
SEED = 20261106
TABLES = {
    "reader, used (place start E D P)": menu.READER_USED,
    "reader, strict": menu.READER_STRICT,
    "reader, loose": menu.READER_LOOSE,
    "start kept (place qo=o E D P)": frozenset(("place", "qo=o", "E", "D", "P")),
}


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    openings = [(line, line.words[:3]) for line in lines if (line.kind == "P" and line.opens) or line.kind == "C"]
    openings = [(line, words) for line, words in openings if len(words) == 3 and all(word is not None and not word.mark for word in words)]
    vocabulary = sorted({(word.text, word.written) for _, words in openings for word in words})
    index = {word: at for at, word in enumerate(vocabulary)}
    places = numpy.array([[index[word.text, word.written] for word in words] for _, words in openings])
    hands = [line.hand for line, _ in openings]
    names: dict[str, int] = {}
    keys = {name: numpy.array([names.setdefault(menu.key(strip.Word(text, written), table), len(names)) for text, written in vocabulary], dtype=numpy.int64) for name, table in TABLES.items()}

    print(f"{len(openings)} openings; real groups of openings that are one row:")
    for name in TABLES:
        groups = grouped(keys[name], places)
        print(f"   {name:34} {[[openings[at][0].where for at in group] for group in groups]}")
    for way in ("among all openings", "among the openings of the same hand"):
        counts = {name: [0, 0] for name in TABLES}
        for _ in range(DEALS):
            dealt = deal(places, hands, way, rng, None)
            for name in TABLES:
                groups = grouped(keys[name], dealt)
                counts[name][0] += bool(groups)
                counts[name][1] += any(len(group) > 2 for group in groups)
        print(f"\ndealt {way}, {DEALS} deals:")
        for name, (pair, triple) in counts.items():
            print(f"   {name:34} deals with a pair {pair:5d} ({pair / DEALS:6.2%}), with a group of three or more {triple:4d} ({triple / DEALS:6.2%})")


if __name__ == "__main__":
    main()
