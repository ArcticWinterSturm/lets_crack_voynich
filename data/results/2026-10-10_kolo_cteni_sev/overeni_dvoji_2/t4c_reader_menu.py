"""
The control of t4_openings.py with the freedom cut down to the reader's own entries: place, start and the eight
classes his code defines (E D Y K P B A G). Any table of at most LARGEST of these ten.

Asked     In the real openings: pairs and triples that some such table makes one row; partners of ring 3.
Control   The openings dealt anew (first, second and third words each on its own), among all openings and among
          the openings of the same hand, DEALS deals; for the partners of ring 3 the ring keeps its words.
Counted   As in t4_openings.py.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t4c_reader_menu_run.txt
"""

from __future__ import annotations

import random
import statistics

import numpy

import menu
import strip
from t4_openings import ASKED
from t4_openings import WAYS
from t4_openings import asked
from t4_openings import deal
from t4_openings import grouped

LARGEST = 5
DEALS = 300
SEED = 20261108
OWN = frozenset(("place", "start", "E", "D", "Y", "K", "P", "B", "A", "G"))


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    openings = [(line, line.words[:3]) for line in lines if (line.kind == "P" and line.opens) or line.kind == "C"]
    openings = [(line, words) for line, words in openings if len(words) == 3 and all(word is not None and not word.mark for word in words)]
    ring = next(at for at, (line, _) in enumerate(openings) if line.where == "f57v.R3")
    vocabulary = sorted({(word.text, word.written) for _, words in openings for word in words})
    index = {word: at for at, word in enumerate(vocabulary)}
    tables = [table for table in menu.tables(LARGEST) if table <= OWN]
    names: dict[str, int] = {}
    keys = numpy.zeros((len(tables), len(vocabulary)), dtype=numpy.int64)
    for number, table in enumerate(tables):
        for at, (text, written) in enumerate(vocabulary):
            keys[number, at] = names.setdefault(menu.key(strip.Word(text, written), table), len(names))
    places = numpy.array([[index[word.text, word.written] for word in words] for _, words in openings])
    hands = [line.hand for line, _ in openings]

    real = asked(keys, places, ring)
    sufficient = [table for number, table in enumerate(tables) if any(ring in group and len(group) > 2 for group in grouped(keys[number], places))]
    minimal = [table for table in sufficient if not any(other < table for other in sufficient)]
    print(f"{len(tables)} tables of at most {LARGEST} of the reader's {len(OWN)} entries; {len(openings)} openings")
    print(f"tables under which ring 3 and the two pages are one row: {len(sufficient)}; minimal: {[' '.join(entry for entry in menu.ENTRIES if entry in table) for table in minimal]}")
    print("real: " + ", ".join(f"{name} {value}" for name, value in zip(ASKED, real)))
    for way in WAYS.values():
        counts: dict[str, list[int]] = {name: [] for name in ASKED}
        for _ in range(DEALS):
            found = asked(keys, deal(places, hands, way, rng, None), ring)
            kept = asked(keys, deal(places, hands, way, rng, ring), ring)
            for name, value in zip(ASKED[:3], found[:3]):
                counts[name].append(value)
            counts[ASKED[3]].append(kept[3])
        print(f"\ndealt {way}, {DEALS} deals:")
        for name, value in zip(ASKED, real):
            values = counts[name]
            print(f"   {name:44} real {value:4d} | {statistics.fmean(values):6.2f} ± {statistics.pstdev(values):5.2f}, largest {max(values):3d}, deals with at least the real count {sum(found >= value for found in values):4d}")
        spread = counts[ASKED[3]]
        print("   partners of ring 3 in the deals: " + ", ".join(f"{value}: {spread.count(value)}" for value in sorted(set(spread))))


if __name__ == "__main__":
    main()
