"""
Two questions the undoing by hand has to settle before a start may be thrown away.

1. Is the whole seam in the start? The last glyph of a word against three things of the word after it: its
   start, its first glyph as written, and the first glyph of its REST (start taken off). If the start is all
   the glue there is, the end of a word says nothing about the first glyph of the next rest.
2. Is a start only glue? Inside one cell of the seam table (same end before, same first glyph of the rest)
   the written start against the rest of the word: the whole rest, its run of e, its tail. If the start is
   set by the cell alone, it says nothing about the rest of its own word.

Measure  mutual information in bits, plug-in, minus the same with the tie cut:
         for 1 the words of every line in shuffled order (the line keeps its words, the seam is cut)
         for 2 the starts dealt anew among the words of the same cell (the cell keeps its starts)
         SHUFFLES times; printed are the real value, the mean of the shuffles and the difference.
Text     Every hand in every one of the six forms of the corpus, free variants merged (t as k, f as p, sh as
         ch, a run of strokes as one stroke). Pairs of words inside a line, both longer than one glyph, as in
         the seam table.
Beside   For the commonest rests on k after -y and after -n: how often qo, o, y or nothing is written. That
         is question 2 for the eye.
Not done No planted control: both measures are differences to a dealt text, and their size is to be read next
         to the seam itself (question 1, first column).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > seam_left_run.txt
"""

from __future__ import annotations

import math
import glue
import corpus
import random
import metrics
import word_parts
from collections import Counter

HANDS = ("1", "2", "3")
SHUFFLES = 20
SEED = 20261010
SHOWN = 14
CELLS = (("y", "k"), ("n", "k"), ("r", "k"), ("l", "k"), ("y", "a"), ("n", "a"), ("l", "a"))

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(SEED)
    print("########## 1. where the seam is: bits the last glyph of a word says about the next word (real, shuffled lines, difference)")
    print(f"{'corpus':9} {'hand':4} {'pairs':>6} | {'start':>22} | {'first glyph as written':>22} | {'first glyph of the rest':>23}")
    for stack, layers in metrics.STACKS.items():
        for hand in HANDS:
            lines = [line for paragraph in corpus.paragraphs(layers + ("merged",), hands=hand) for line in paragraph]
            real = seam(lines)
            dealt = [seam([rng.sample(line, len(line)) for line in lines]) for _ in range(SHUFFLES)]
            means = [sum(values) / SHUFFLES for values in zip(*dealt)]
            pairs = sum(1 for line in lines for a, b in zip(line, line[1:]) if len(a) > 1 and len(b) > 1)
            print(f"{stack:9} {hand:4} {pairs:6} | " + " | ".join(f"{value:6.3f} {mean:6.3f} {value - mean:+7.3f}" for value, mean in zip(real, means)))

    print("\n########## 2. is a start only glue: bits the written start says about the rest of its own word inside one cell of the table (real, dealt, difference)")
    print(f"{'corpus':9} {'hand':4} {'words':>6} | {'whole rest':>22} | {'run of e':>22} | {'tail':>22} | {'head':>22}")
    for stack, layers in metrics.STACKS.items():
        for hand in HANDS:
            lines = [line for paragraph in corpus.paragraphs(layers + ("merged",), hands=hand) for line in paragraph]
            rows = cell_rows(lines)
            real = inside_cells(rows)
            dealt = [inside_cells(dealt_starts(rows, rng)) for _ in range(SHUFFLES)]
            means = [sum(values) / SHUFFLES for values in zip(*dealt)]
            print(f"{stack:9} {hand:4} {len(rows):6} | " + " | ".join(f"{value:6.3f} {mean:6.3f} {value - mean:+7.3f}" for value, mean in zip(real, means)))

    print("\n########## for the eye: the written start of the commonest rests in one cell (form 'clean', hands 2 and 3 together, then hand 1)")
    for hands in ("23", "1"):
        lines = [line for paragraph in corpus.paragraphs(metrics.STACKS["clean"] + ("merged",), hands=hands) for line in paragraph]
        rows = cell_rows(lines)
        for end, first in CELLS:
            here = [(start, rest) for cell, start, rest in rows if cell == (end, first)]
            starts = Counter(start for start, _ in here)
            names = [name for name, _ in starts.most_common(4)]
            print(f"\n   hands {hands}, after -{end} before {first}: {len(here)} words; all: " + "  ".join(f"{name} {starts[name] / len(here):.0%}" for name in names))
            by_rest: dict[str, Counter] = {}
            for start, rest in here:
                by_rest.setdefault(rest, Counter())[start] += 1
            for rest, seen in sorted(by_rest.items(), key=lambda item: -sum(item[1].values()))[:SHOWN]:
                total = sum(seen.values())
                print(f"      {rest:9} {total:5}  " + "  ".join(f"{name} {seen[name] / total:4.0%}" for name in names))


def seam(lines: list[list[Word]]) -> tuple[float, float, float]:
    starts, written, rests = Counter(), Counter(), Counter()
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            start, first = glue.shape(word)
            starts[before[-1], start] += 1
            written[before[-1], word[0]] += 1
            rests[before[-1], first] += 1
    return mutual(starts), mutual(written), mutual(rests)


def cell_rows(lines: list[list[Word]]) -> list[tuple[tuple[str, str], str, str]]:
    """
    One row for every word that follows a word: its cell (end before, first glyph of its rest), its start
    and its rest.
    """
    rows = []
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            start, core, ending = word_parts.split(word)
            rest = core + ending
            rows.append(((before[-1], rest[0] if rest else "-"), "".join(start) or glue.BARE, "".join(rest)))
    return rows


def inside_cells(rows: list[tuple[tuple[str, str], str, str]]) -> tuple[float, float, float, float]:
    whole, runs, tails, heads = {}, {}, {}, {}
    for cell, start, rest in rows:
        cut = glue.cut_rest(rest)
        whole.setdefault(cell, Counter())[start, rest] += 1
        if cut is None:
            continue

        head, run, tail = cut
        runs.setdefault(cell, Counter())[start, len(run)] += 1
        tails.setdefault(cell, Counter())[start, tail] += 1
        heads.setdefault(cell, Counter())[start, head] += 1
    return tuple(weighted(by_cell) for by_cell in (whole, runs, tails, heads))


def weighted(by_cell: dict[tuple[str, str], Counter]) -> float:
    total = sum(sum(seen.values()) for seen in by_cell.values())
    return sum(sum(seen.values()) / total * mutual(seen) for seen in by_cell.values())


def dealt_starts(rows: list[tuple[tuple[str, str], str, str]], rng: random.Random) -> list[tuple[tuple[str, str], str, str]]:
    by_cell: dict[tuple[str, str], list[str]] = {}
    for cell, start, _ in rows:
        by_cell.setdefault(cell, []).append(start)
    for starts in by_cell.values():
        rng.shuffle(starts)
    taken = Counter()
    out = []
    for cell, _, rest in rows:
        out.append((cell, by_cell[cell][taken[cell]], rest))
        taken[cell] += 1
    return out


def mutual(pairs: Counter) -> float:
    total = sum(pairs.values())
    if not total:
        return 0.0

    ones, others = Counter(), Counter()
    for (one, other), times in pairs.items():
        ones[one] += times
        others[other] += times
    return sum(times / total * math.log2(times * total / (ones[one] * others[other])) for (one, other), times in pairs.items())


if __name__ == "__main__":
    main()
