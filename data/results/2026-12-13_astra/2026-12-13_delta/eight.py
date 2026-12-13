"""Probe the alternative offset selected by the more permissive blind scan."""

import sys
from pathlib import Path

from fixed_data import Mirror, edges, save
from fixed_report import summarize
from fixed_words import Split, copies, relative
from flow_data import corpus
from flow_report import split
from opposite_data import states
from opposite_heads import form, slots


def main():
    directory = Path(sys.argv[1])
    rings = Mirror(False).rings
    if sys.argv[2] == "make":
        data = list(split(directory / "free-32"))
        save(directory / "free-8", edges(8, rings), data)
        save(directory / "opp-real-8", states(rings, 8), data)
        save(directory / "opp-pairs-8", states(rings, 8), split(directory / "pairs-free"))
        return
    summarize(directory, "free-8", None)
    r = Split(rings, (8, 8))
    legal = {relative(z) for s, t, z in copies(r.walk, "qokeedy", r.start, 3)}
    print("qokeedy x3", len(legal), sorted(legal)[:4])
    heads = {form(rings, 8, k) for k in (3, 4)}
    print("same ring", sorted(heads), *map(sum, zip(*(slots("".join(z), heads) for l, b, z in corpus()))))


if __name__ == "__main__":
    main()
