"""
Does the search find the key a plant of family A (pair_common.py) was written with? The score of the planted key on
the learning pages beside the score of the key found by three searches: many_to_one.search with the budget of the
readers of 5 and 7 Dec 2026 (a start of 6 bits), the same search with a hot start, and the staged search the probe
uses. A check of the tool, nothing about the manuscript.

Question  when a search returns a key that scores under the planted one, the reader is blind for a reason that is
          not in the text: which budget finds the planted key?
Measure   bits per letter of the learning pages under the planted key and under the found key (language + channel of
          homophones per half), and the share of the learning letters the found key reads as planted; SEEDS seeds.
Null      none.
Control   the plant is the one of pair_run.py (the same seeds).
Merged    what pair_common says.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_search_check.py > results/2026-12-08_two_letters_per_word/search_check_run.txt
"""

from __future__ import annotations

import numpy as np

import pair_common as pair
import anchor_common as anchor
from box import sources
from box.battery import many_to_one
from box.battery import many_to_one_groups
from box.control import streams
from box.plaintext import folded17

AXIS = pair.Axis("A", "stem", "12")
UNITS = ("hand 2", "hand 3")
PAGES = 12
SEEDS = (1, 2, 3)
HOT = many_to_one.Budget(restarts=16, heats=300, moves=40, hot=300.0, cold=0.1, kicks=4)


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    print(
        f"axis {AXIS}, {PAGES} pages, plant latin; bits per letter of the learning pages, share of letters as planted"
    )
    for unit in UNITS:
        chains, size, groups, planted = learning_stream(unit)
        stream = many_to_one_groups.Stream(chains, size, groups)
        count = stream.letters
        print(
            f"\n== {unit}: {size} classes, {count} letters; the planted key {stream.score(planted, model) / count:.3f}"
        )
        searches = {
            "all classes at once, start 6 bits (budget of 5 and 7 Dec)": lambda rng: many_to_one.search(
                stream, model, anchor.BUDGET, rng
            ),
            "all classes at once, start 300 bits, 16 restarts": lambda rng: many_to_one.search(stream, model, HOT, rng),
            "staged: the 80 most frequent classes first (the probe)": lambda rng: many_to_one_groups.staged_search(
                chains, size, groups, model, pair.BUDGET, rng, pair.STAGED
            ),
        }
        for name, search in searches.items():
            found = [search(streams.np_rng(pair.SEED, "search check", unit, name, seed)) for seed in SEEDS]
            scores = " ".join(f"{one.score / count:.3f}" for one in found)
            agree = " ".join(f"{float(((one.key == planted) * stream.counts).sum() / count):.2f}" for one in found)
            print(f"   {name}: score {scores} | as planted {agree}")


def learning_stream(unit: str) -> tuple[list[np.ndarray], int, np.ndarray, np.ndarray]:
    """The stream of the learning pages of the plant as pair_common.read_free lays it, and the planted key over it."""
    shape = pair.manuscript(unit, PAGES, AXIS.cut, AXIS.merge)
    plant = pair.planted(shape, AXIS, "latin", 0.0, 1)
    text = pair.halved(plant.text, AXIS.split)
    seen = text.learning() & text.decomposed()
    first, firsts = pair.numbered_seen(text.first, seen)
    second, seconds = pair.numbered_seen(text.second, seen)
    symbols = np.column_stack([first, np.where(second >= 0, firsts + second, -1)])
    chains = [
        run.reshape(-1)
        for number in range(0, text.pages, 2)
        for run in pair.runs_of(np.where(seen[:, None], symbols, -1)[text.page == number])
    ]
    wrote = np.concatenate(plant.truth).reshape(-1, 2)
    planted = np.zeros(firsts + seconds, dtype=np.int64)
    planted[symbols[seen]] = wrote[seen]
    return chains, firsts + seconds, np.repeat([0, 1], [firsts, seconds]), planted


if __name__ == "__main__":
    main()
