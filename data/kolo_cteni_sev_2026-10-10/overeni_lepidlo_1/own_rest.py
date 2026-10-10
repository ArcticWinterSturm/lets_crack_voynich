"""
The kill condition of the proposal 'lepidlo' measured out of sample: does a start go with particular rests?

The proposal drops every start as glue because 'inside one cell the start says +0.031 to +0.100 bit about the
whole rest of its word' (plug-in bits minus starts dealt anew, free forms merged). Here the same question as
prediction: how uncertain is the start of a word that follows a word, in bits a word, when the predictor knows
    nothing | F the first glyph of its rest | E, F the cell of the table | R its whole rest | E, R (rest and cell)
counted on every other page of a hand and scored on the pages between (both ways, summed). The table's own
gain is H(F) - H(E, F): what the word before says. The rest's gain is H(E, F) - H(E, R): what the word itself
says beyond its first glyph. If the start were glue only, the second would be nothing next to the first.

Parts    1 bits and share of right guesses, free forms merged (as the table) and as written (t and k, f and p,
           sh and ch, cth and ckh, aiin and ain kept apart; the cell stays the merged one)
         2 inside one cell: which written variant of the first glyph goes with which start
         3 rests whose own commonest start is not the named one of the cell, found on one half of the pages and
           looked up on the other half; and the same count with the starts dealt anew inside the cell
Text     Bucket form of the paragraph text, hands 1, 2, 3; pairs inside a line, both words longer than one glyph.
Model    counts with a backoff: p(s | context) = (n(context, s) + PRIOR * p(s | wider context)) / (n(context) + PRIOR);
         R backs off to F, (E, F) to F, (E, R) is p(s | E, F) * p(s | R) / p(s | F) made to sum to one.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > own_rest_run.txt
"""

from __future__ import annotations

import own
import math
import corpus
import random
import metrics
from collections import Counter
from dataclasses import dataclass

HANDS = ("1", "2", "3")
PRIOR = 2.0
STARTS = (own.NONE, "o", "qo", "d", "y", "s", "q")
DEALS = 200
SEED = 20261010
MIN_REST = 8
SHOWN = 16
VARIANTS = (("k", "t", "first"), ("p", "f", "first"), ("ch", "sh", "first"), ("ckh", "cth", "first"), ("ain", "aiin", "rest"), ("air", "aiir", "rest"))


def main() -> None:
    rng = random.Random(SEED)
    halves = {hand: page_halves(hand) for hand in HANDS}

    print("########## 1. uncertainty of the start out of sample, bits a word (share of right guesses)")
    for label, raw in (("free forms merged, as in the table", False), ("rest as written (cell still merged)", True)):
        print(f"\n   {label}")
        print(f"   {'hand':5} {'words':>6} | {'nothing':>13} | {'F':>13} | {'E, F (table)':>13} | {'R':>13} | {'E, R':>13} | word before adds | own rest adds | own rest / word before")
        for hand in HANDS:
            first, second = halves[hand]
            scores = [score(train, test, raw) for train, test in ((first, second), (second, first))]
            words = sum(one.words for one in scores)
            bits = [sum(one.bits[name] for one in scores) / words for name in ("0", "F", "EF", "R", "ER")]
            right = [sum(one.right[name] for one in scores) / words for name in ("0", "F", "EF", "R", "ER")]
            before, itself = bits[1] - bits[2], bits[2] - bits[4]
            print(f"   {hand:5} {words:6} | " + " | ".join(f"{bit:6.3f} ({share:4.0%})" for bit, share in zip(bits, right)) + f" | {before:16.3f} | {itself:13.3f} | {itself / before:.2f}")

    print("\n########## 2. inside one cell of the table: the written variant of the first glyph of the rest against the start")
    print("   bits the start says about the variant inside a cell, minus the same with starts dealt anew in the cell; and the share of the second variant under every start")
    for hand in HANDS:
        rows = [row for half in halves[hand] for row in half]
        for one, other, where in VARIANTS:
            variant = (lambda row: row.written_first) if where == "first" else (lambda row: row.written_rest)
            here = [row for row in rows if variant(row) in (one, other)]
            real = inside(here, variant)
            dealt = [inside(deal(here, rng), variant) for _ in range(20)]
            shares = Counter()
            totals = Counter()
            for row in here:
                totals[row.start] += 1
                shares[row.start] += variant(row) == other
            print(f"   hand {hand}  {one:>4} / {other:<4} {len(here):6} words  {real - sum(dealt) / len(dealt):+.3f} bit   share of {other}: " + "  ".join(f"{start} {shares[start] / totals[start]:.0%} of {totals[start]}" for start in STARTS if totals[start] >= 20))

    print(f"\n########## 3. rests that go with a start the table does not name: found on one half of the pages, looked up on the other (rests met at least {MIN_REST} times in a cell on each half)")
    table = own.seam_table()
    for hand in HANDS:
        replication(hand, halves[hand], table, rng)


def page_halves(hand: str) -> tuple[list[Row], list[Row]]:
    """
    The words of a hand that follow a word, cut into two halves by taking the pages in turn.
    """
    layers = metrics.LAYERS["bucket"]
    order: dict[str, int] = {}
    halves: tuple[list[Row], list[Row]] = ([], [])
    for paragraph in corpus.paragraph_tokens(hands=hand):
        for tokens in paragraph:
            page = tokens[0].page
            half = halves[order.setdefault(page, len(order)) % 2]
            line = [word for token in tokens for word in corpus.words_of(token, layers)]
            for before, word in zip(line, line[1:]):
                if len(before) < 2 or len(word) < 2:
                    continue

                merged_before = corpus.glyphs_of("".join(before), True)
                merged = corpus.glyphs_of("".join(word), True)
                start, first, rest = own.shape(merged)
                _, written_first, written_rest = own.shape(word)
                half.append(Row(merged_before[-1], first, start, "".join(rest), written_first, "".join(written_rest)))
    return halves


def score(train: list[Row], test: list[Row], raw: bool) -> Score:
    rest_of = (lambda row: row.written_rest) if raw else (lambda row: row.rest)
    all_starts = Counter(row.start for row in train)
    by_first, by_cell, by_rest = {}, {}, {}
    for row in train:
        by_first.setdefault(row.first, Counter())[row.start] += 1
        by_cell.setdefault((row.end, row.first), Counter())[row.start] += 1
        by_rest.setdefault(rest_of(row), Counter())[row.start] += 1

    total = sum(all_starts.values())
    nothing = {start: (all_starts[start] + 0.5) / (total + 0.5 * len(STARTS)) for start in STARTS}
    out = Score(len(test), Counter(), Counter())
    for row in test:
        p_first = smoothed(by_first.get(row.first), nothing)
        p_cell = smoothed(by_cell.get((row.end, row.first)), p_first)
        p_rest = smoothed(by_rest.get(rest_of(row)), p_first)
        both = {start: p_cell[start] * p_rest[start] / p_first[start] for start in STARTS}
        norm = sum(both.values())
        p_both = {start: value / norm for start, value in both.items()}
        for name, model in (("0", nothing), ("F", p_first), ("EF", p_cell), ("R", p_rest), ("ER", p_both)):
            out.bits[name] -= math.log2(model[row.start])
            out.right[name] += max(model, key=model.get) == row.start
    return out


def smoothed(seen: Counter | None, wider: dict[str, float]) -> dict[str, float]:
    if not seen:
        return wider

    total = sum(seen.values())
    return {start: (seen[start] + PRIOR * wider[start]) / (total + PRIOR) for start in STARTS}


def inside(rows: list[Row], variant) -> float:
    """
    Bits the start says about the written variant inside a cell, weighted over the cells.
    """
    by_cell: dict[tuple[str, str], Counter] = {}
    for row in rows:
        by_cell.setdefault((row.end, row.first), Counter())[row.start, variant(row)] += 1
    return sum(sum(seen.values()) / len(rows) * mutual(seen) for seen in by_cell.values())


def deal(rows: list[Row], rng: random.Random) -> list[Row]:
    """
    The same rows with the starts dealt anew among the rows of one cell.
    """
    by_cell: dict[tuple[str, str], list[str]] = {}
    for row in rows:
        by_cell.setdefault((row.end, row.first), []).append(row.start)
    for starts in by_cell.values():
        rng.shuffle(starts)
    taken: Counter = Counter()
    out = []
    for row in rows:
        cell = (row.end, row.first)
        out.append(Row(row.end, row.first, by_cell[cell][taken[cell]], row.rest, row.written_first, row.written_rest))
        taken[cell] += 1
    return out


def mutual(pairs: Counter) -> float:
    total = sum(pairs.values())
    ones, others = Counter(), Counter()
    for (one, other), times in pairs.items():
        ones[one] += times
        others[other] += times
    return sum(times / total * math.log2(times * total / (ones[one] * others[other])) for (one, other), times in pairs.items())


def replication(hand: str, halves: tuple[list[Row], list[Row]], table: own.Table, rng: random.Random) -> None:
    """
    On the first half: every (cell, rest) whose commonest start is not the one the cell names. On the second
    half: how often those rests carry that same start, next to how often the other rests of the same cells do.
    """
    found = deviants(halves[0], table)
    real = looked_up(found, halves[1])
    null = []
    for _ in range(DEALS):
        dealt = deal(halves[0], rng), deal(halves[1], rng)
        again = deviants(dealt[0], table)
        null.append(looked_up(again, dealt[1]) + (len(again),))

    print(f"\n   hand {hand}: {len(found)} rests with a start of their own on the first half; on the second half they carry it {real[0]} times of {real[1]} ({share(real[0], real[1]):.0%}), the other rests of the same cells carry that start {real[2]} of {real[3]} ({share(real[2], real[3]):.0%})")
    lift = share(real[0], real[1]) - share(real[2], real[3])
    lifts = [share(one[0], one[1]) - share(one[2], one[3]) for one in null]
    print(f"      starts dealt anew in the cell, {DEALS} times: rests found {sum(one[4] for one in null) / DEALS:.1f} on average; the same difference {sum(lifts) / DEALS:+.0%} on average, at least the real {lift:+.0%} in {sum(one >= lift for one in lifts)} deals")
    second = {}
    for row in halves[1]:
        second.setdefault((row.end, row.first, row.rest), Counter())[row.start] += 1
    shown = sorted(found.items(), key=lambda item: -item[1][1])[:SHOWN]
    for (end, first, rest), (start, times, total, named) in shown:
        again = second.get((end, first, rest), Counter())
        print(f"      after -{end:3} {rest:10} table names {named:3}; first half {start} {times} of {total}; second half {start} {again[start]} of {sum(again.values())}, {named} {again[named]}")


def deviants(rows: list[Row], table: own.Table) -> dict[tuple[str, str, str], tuple[str, int, int, str]]:
    by_rest: dict[tuple[str, str, str], Counter] = {}
    for row in rows:
        by_rest.setdefault((row.end, row.first, row.rest), Counter())[row.start] += 1
    out = {}
    for (end, first, rest), seen in by_rest.items():
        names = own.named_by_cells(table, end, first)
        total = sum(seen.values())
        if names is None or total < MIN_REST:
            continue

        start, times = seen.most_common(1)[0]
        if start != names[0]:
            out[end, first, rest] = (start, times, total, names[0])
    return out


def looked_up(found: dict[tuple[str, str, str], tuple[str, int, int, str]], rows: list[Row]) -> tuple[int, int, int, int]:
    """
    On other rows: how often the found rests carry their own start, and how often the other rests of the same
    cells carry the start that a found rest of that cell carries (weighted by the found rests of the cell).
    """
    own_start: dict[tuple[str, str], Counter] = {}
    for (end, first, _), (start, _, total, _) in found.items():
        own_start.setdefault((end, first), Counter())[start] += total
    carried = met = others_carried = others_met = 0.0
    for row in rows:
        key = (row.end, row.first, row.rest)
        if key in found:
            met += 1
            carried += row.start == found[key][0]
        elif (row.end, row.first) in own_start:
            weights = own_start[row.end, row.first]
            others_met += 1
            others_carried += weights[row.start] / sum(weights.values())
    return round(carried), round(met), round(others_carried), round(others_met)


def share(part: float, whole: float) -> float:
    return part / whole if whole else 0.0


@dataclass
class Row:
    end: str
    first: str
    start: str
    rest: str
    written_first: str
    written_rest: str


@dataclass
class Score:
    words: int
    bits: Counter
    right: Counter


if __name__ == "__main__":
    main()
