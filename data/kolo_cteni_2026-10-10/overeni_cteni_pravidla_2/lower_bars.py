"""
The two weaker lines of the proposal (f66r.54: six of eight, f66r.68: five of nine) against the same texts.

The proposal counts three lines of the leaf, but compares only the strongest bar (seven of nine) with the texts
of the period. Question: how often do the texts of its four languages give six of eight and five of nine, and
what stands there? The reader's own choice of texts: Latin, Italian, German, Czech, texts of 5000 words and
more, the first 60 000 words; a start is the first two letters.

For every bar: windows that reach it, places (hits more than a window apart), the same on the words of every
stretch of 170 dealt anew (one deal), and SHOWN places drawn at random, to be read.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
import random
from pathlib import Path
from starts import places
from starts import ids_of
from lm_gain import read_text
from starts import alike_in_windows

GROUPS = ("latin", "italian", "enhg", "mhg", "oldczech")
BARS = ((9, 7), (8, 6), (9, 5))
CUT = 60000
FLOOR = 5000
BLOCK = 170
SHOWN = 14
SEED = 54


def main() -> None:
    rng = numpy.random.default_rng(SEED)
    picker = random.Random(SEED)
    found: dict[tuple[int, int], list[tuple[str, str]]] = {bar: [] for bar in BARS}
    totals = {bar: [0, 0, 0, 0, 0] for bar in BARS}
    texts = 0
    for group in GROUPS:
        for name in sorted(path.stem for path in Path("period").glob(f"{group}_*.txt")):
            words = read_text(name)[:CUT]
            if len(words) < FLOOR:
                continue
            texts += 1
            ids = ids_of([word[:2] if len(word) >= 2 else None for word in words])
            blocks = numpy.arange(len(ids)) // BLOCK
            dealt = deal_inside(ids, blocks, rng)
            for window, needed in BARS:
                hits = alike_in_windows(ids, window) >= needed
                dealt_hits = alike_in_windows(dealt, window) >= needed
                where = places(hits, window)
                tally = totals[window, needed]
                tally[0] += len(hits)
                tally[1] += int(hits.sum())
                tally[2] += len(where)
                tally[3] += int(dealt_hits.sum())
                tally[4] += len(places(dealt_hits, window))
                found[window, needed].extend((name, " ".join(words[max(0, p - 3) : p]) + " [ " + " ".join(words[p : p + window]) + " ] " + " ".join(words[p + window : p + window + 3])) for p in where)

    print(f"{texts} texts")
    for (window, needed), tally in totals.items():
        print(f"=== {needed} of {window}: {tally[1]} windows of {tally[0]} ({1e6 * tally[1] / tally[0]:.0f} per million), {tally[2]} places | words dealt anew: {tally[3]} windows, {tally[4]} places")
        for name, text in picker.sample(found[window, needed], min(SHOWN, len(found[window, needed]))):
            print(f"    {name}: {text}")


def deal_inside(ids: numpy.ndarray, groups: numpy.ndarray, rng: numpy.random.Generator) -> numpy.ndarray:
    home = numpy.argsort(groups, kind="stable")
    drawn = numpy.lexsort((rng.random(len(ids)), groups))
    out = numpy.empty_like(ids)
    out[home] = ids[drawn]
    return out


if __name__ == "__main__":
    main()
