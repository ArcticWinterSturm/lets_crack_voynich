"""
A sample of the plants the readers of 5 and 7 Dec 2026 did not read, read again with the staged search with a hot
start (fact I431): the same plant (the same seed of the plant, the same text), the same reader, only the search
exchanged (staged_common.py). A check of the tool, nothing about the manuscript.

Question  were those plants unread because the search of 6 bits did not find the key (the found key scores under the
          planted one), or because the text does not hold it (the found key scores above the planted one)?
Measure   per plant and search: letters back (the reader's own count on the held-out part), C and E of the battery
          on the held-out part, and on the learning part the score of the found key beside the score of the planted
          key (staged_common, Planted) with the share of learning words the found key reads as planted. The old
          search with seed 1 must give the stored row again (`stored`): the plant is the same.
Null      none here (staged_gate.py runs the nulls).
Control   the plants are the control; `consistent` says how much of the plant is one letter per class of the stream.
Merged    what each reader merges.

Run from data/ (W=../workbench/b0):
    X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_skupiny:$W/2026-12-07_kotva:$W/2026-12-07_usek:$W/2026-12-07_spoj:$W/2026-12-08_hledani"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_sample.py --fact I422 > results/2026-12-08_undecided_views_staged_search/sample_I422_run.txt
"""

from __future__ import annotations

import time
import argparse

import inventory
import staged_common as staged
import staged_readers as readers
from box import sources

TAIL = " | latin | plant errors 0.0 seed 1"
FREE = " | latin | plant free errors 0.0 seed 1"
SAMPLE = {
    "I419": (
        "gate | hand 2 3 pages | K48 pair drop" + FREE,
        "gate | hand 3 3 pages | K48 pair drop" + FREE,
        "probe | hand 3 6 pages | K64 pair drop" + FREE,
        "probe | hand 2 12 pages | K64 pair class" + FREE,
        "probe | hand 3 12 pages | K48 pair class" + FREE,
        "gate | f57r+f66r 2 pages | K48 pair drop" + FREE,
        "probe | f57r+f66r 2 pages | K48 pair class" + FREE,
    ),
    "I421": (
        "gate | hand 2 12 pages | k2s8 page | plant words errors 0.0 seed 1 | carriers",
        "gate | hand 3 12 pages | k3sum page | plant words errors 0.0 seed 1 | carriers",
        "gate | hand 3 12 pages | k4e page | plant words errors 0.0 seed 1 | carriers",
    ),
    "I422": (
        "hand 2 12 pages | whole near" + TAIL,
        "hand 3 12 pages | sum free" + TAIL,
        "hand 3 12 pages | whole free" + TAIL,
        "hand 3 6 pages | sum near" + TAIL,
        "hand 2 3 pages | whole free" + TAIL,
        "f57r+f66r 2 pages | whole near anchor tall bare common" + TAIL,
        "f57r+f66r 2 pages | sum near anchor first bare common" + TAIL,
        "f57r+f66r 2 pages | sum near anchor tall bare common" + TAIL,
    ),
    "I423": (
        "hand 2 12 pages | sum near anchor tall bare common | shift by line" + TAIL,
        "hand 2 12 pages | whole near anchor tall bare common | shift by paragraph" + TAIL,
        "hand 3 12 pages | sum near anchor tall bare common | regime4 by paragraph" + TAIL,
        "hand 3 6 pages | sum near anchor tall bare common | shift by paragraph" + TAIL,
        "special 3 pages | sum near anchor tall bare common | shift by paragraph" + TAIL,
        "special 3 pages | sum near anchor tall bare common | sign_shift char by paragraph" + TAIL,
    ),
    "I428": (
        "hand 2 12 pages | B k3sum line anchors sum rule tall" + TAIL,
        "hand 3 12 pages | B k2s8 line anchors sum rule tall" + TAIL,
        "hand 3 6 pages | B k3e line anchors first rule tall" + TAIL,
        "hand 3 12 pages | C ring by e rule first" + TAIL,
        "f57r+f66r 2 pages | C ring by e rule tall" + TAIL,
        "f57r+f66r 2 pages | B k2s4 line anchors first rule tall" + TAIL,
    ),
    "I428+": (
        "hand 3 12 pages | Q ring by prefix quarter by e rule tall" + TAIL,
        "hand 2 12 pages | S k2s6 line anchors sum keys own rule tall" + TAIL,
        "hand 2 12 pages | A digits_e paragraph streams 2 keys shared rule last" + TAIL,
        "hand 3 12 pages | R ring by e rule last" + TAIL,
        "f57r+f66r 2 pages | A first line streams 1 keys shared rule tall" + TAIL,
    ),
}
SEEDS = (1, 2)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--fact", required=True, choices=tuple(SAMPLE))
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    args = parser.parse_args()

    print(sources.banner(sources.pages(language="B")))
    print(
        "back = held-out letters read as planted; C, E = the battery on the held-out part; found / planted = bits per"
        " letter of the learning part (staged_common, Planted); as planted = learning words the found key reads as"
        " planted; consistent = learning words written as the letter of their class\n"
    )
    reader = readers.READERS[args.fact]
    stored = stored_backs(args.fact)
    for name in SAMPLE[args.fact]:
        if args.only not in name:
            continue

        cell = reader.cell(name)
        truth = reader.truth(cell)
        print(f"== {args.fact} | {name} | stored back {stored.get(name)}", flush=True)
        for kind, seed in (("old", 1), *((kind, seed) for kind in staged.KINDS[1:] for seed in SEEDS)):
            began = time.monotonic()
            with staged.searching(kind, seed) as record:
                row = reader.text_row(cell)
                planted = staged.best_planted(record, truth, reader.model(cell))
            print(line_of(kind, seed, row, planted, time.monotonic() - began), flush=True)
        print(flush=True)


def stored_backs(fact: str) -> dict[str, float | None]:
    """Per plant of the finished result the letters back it wrote; the gate's row over the probe's."""
    out = {}
    for known, folder, files in inventory.SOURCES:
        if known == fact.rstrip("+"):
            for name in files:
                for plant in inventory.plants_of(known, inventory.RESULTS / folder / name):
                    out[plant.cell] = plant.back
    return out


def line_of(kind: str, seed: int, row: dict, planted: staged.Planted | None, seconds: float) -> str:
    scores = "found - planted - as planted - consistent -"
    if planted is not None:
        scores = (
            f"found {planted.found:.3f} planted {planted.planted:.3f} ({planted.found - planted.planted:+.3f})"
            f" as planted {planted.as_planted:.2f} consistent {planted.consistent:.2f}"
        )
    return (
        f"   {kind:<6} seed {seed} | back {row['back']:.3f} | C {row['c']:.3f} E {row['e']:.3f} | {scores}"
        f" | letters {row['learned_letters']} / {row['held_letters']} | {seconds:.0f} s"
    )


if __name__ == "__main__":
    main()
