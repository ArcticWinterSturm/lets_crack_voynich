"""
Step 3 of the check, the book: is 'a row of three rests held in two lines' a statement a text makes that cannot
carry it, and does the reader's table find more such rows than a table of the same coarseness made of nothing?

Counted   Rows of three neighbouring keys inside a line that stand in at least two different lines, per level
          (raw, S, strict, loose; strip.py), form clean.
Texts     real   the book
          S      the seam kept: the words of every page dealt among places of the same first and last glyph
                 (the reader's null, written anew)
          P      the words of every page dealt freely among the places of the page
          L      the same lines with their words in shuffled order (every line keeps its own words)
          DEALS deals each; mean and standard deviation; the share of the real count that the text gives.
Tables    For every level a table of the same coarseness made of nothing: the written words keep their number
          of places, but which words read as one is dealt anew among words of about the same number of places
          (words with up to SAME places among words with exactly as many, commoner ones in blocks of BLOCK
          neighbours by rank). TABLES such tables; for each the real count and the count on DEALS_PER_TABLE
          deals of null S under the same table. If the reader's table shows more rows over its null than these
          do over theirs, words it reads as one stand for each other in repeated rows; if not, its count is what
          any merging of that coarseness gives.
Merged    Only what the level says.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t3_rows_run.txt
"""

from __future__ import annotations

import random
import statistics
from collections import Counter

import strip

DEALS = 20
TABLES = 40
DEALS_PER_TABLE = 3
SAME = 5
BLOCK = 4
SEED = 20261101

Text = list[tuple[str, list[str | None]]]


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    text: Text = [(line.page, line.texts()) for line in lines]
    words = [word for _, row in text for word in row if word is not None]
    tables = {level: {word: strip.rest(word, level) for word in set(words)} for level in strip.LEVELS}

    dealt = {name: [deal(text, name, rng) for _ in range(DEALS)] for name in ("S", "P", "L")}
    print(f"########## rows of three held in two lines: real | text S (seam kept) | text P (free in the page) | text L (words of every line shuffled); {DEALS} deals, mean ± sd, share of the real count")
    for level in strip.LEVELS:
        real = rows_held(text, tables[level])
        cells = []
        for name in ("S", "P", "L"):
            values = [rows_held(found, tables[level]) for found in dealt[name]]
            mean, spread = statistics.fmean(values), statistics.pstdev(values)
            cells.append(f"{name} {mean:7.1f} ± {spread:5.1f} ({mean / real:4.0%}, real is {(real - mean) / spread if spread else float('nan'):+5.1f} sd)")
        print(f"   {level:6} real {real:5d} | " + " | ".join(cells))

    counts = Counter(words)
    print(f"\n########## tables of the same coarseness made of nothing ({TABLES} tables, {DEALS_PER_TABLE} deals of text S each)")
    print("   level  | reader's table: keys, real, null S, real - null, real / null | tables of nothing: keys, real mean ± sd, null mean, real - null mean ± sd, real / null mean | reader's surplus in sd of theirs")
    for level in ("S", "strict", "loose"):
        mine = tables[level]
        real = rows_held(text, mine)
        null = statistics.fmean(rows_held(found, mine) for found in dealt["S"])
        rows = []
        for _ in range(TABLES):
            other = of_nothing(mine, counts, rng)
            other_real = rows_held(text, other)
            other_null = statistics.fmean(rows_held(found, other) for found in rng.sample(dealt["S"], DEALS_PER_TABLE))
            rows.append((len(set(other.values())), other_real, other_null))
        surplus = [found - null_of for _, found, null_of in rows]
        mean_surplus, spread_surplus = statistics.fmean(surplus), statistics.pstdev(surplus)
        print(
            f"   {level:6} | {len(set(mine.values())):5d} {real:5d} {null:7.1f} {real - null:+7.1f} {real / null:5.2f}"
            f" | {statistics.fmean(keys for keys, _, _ in rows):7.1f} {statistics.fmean(found for _, found, _ in rows):7.1f} ± {statistics.pstdev([found for _, found, _ in rows]):5.1f}"
            f" {statistics.fmean(null_of for _, _, null_of in rows):7.1f} {mean_surplus:+7.1f} ± {spread_surplus:5.1f} {statistics.fmean(found / null_of for _, found, null_of in rows):5.2f}"
            f" | {(real - null - mean_surplus) / spread_surplus if spread_surplus else float('nan'):+5.1f}"
        )
        ratios = [found / null_of for _, found, null_of in rows]
        print(
            f"            tables of nothing with a surplus at least the reader's: {sum(value >= real - null for value in surplus)} of {TABLES} (largest {max(surplus):+.1f});"
            f" with real / null at least the reader's: {sum(value >= real / null for value in ratios)} of {TABLES} (real / null {statistics.fmean(ratios):.3f} ± {statistics.pstdev(ratios):.3f}, largest {max(ratios):.3f})"
        )


def rows_held(text: Text, table: dict[str, str]) -> int:
    rows = [[None if word is None else table[word] for word in row] for _, row in text]
    return len(strip.held(strip.windows(rows)))


def deal(text: Text, name: str, rng: random.Random) -> Text:
    """
    The same places with the words dealt anew: inside the page among places of the same first and last glyph
    (S), inside the page (P), inside the line (L).
    """
    pools: dict[tuple, list[str]] = {}
    for number, (page, row) in enumerate(text):
        for word in row:
            if word is not None:
                pools.setdefault(pool_of(name, page, number, word), []).append(word)
    for pool in pools.values():
        rng.shuffle(pool)
    return [(page, [None if word is None else pools[pool_of(name, page, number, word)].pop() for word in row]) for number, (page, row) in enumerate(text)]


def pool_of(name: str, page: str, number: int, word: str) -> tuple:
    if name == "S":
        signs = strip.glyphs(word)
        return page, signs[0], signs[-1]
    return (page,) if name == "P" else (number,)


def of_nothing(table: dict[str, str], counts: Counter, rng: random.Random) -> dict[str, str]:
    """
    The same keys handed to other words: every word gets the key of a word with about as many places.
    """
    ranked = sorted(table, key=lambda word: (-counts[word], rng.random()))
    out: dict[str, str] = {}
    at = 0
    while at < len(ranked):
        times = counts[ranked[at]]
        if times <= SAME:
            end = at
            while end < len(ranked) and counts[ranked[end]] == times:
                end += 1
        else:
            end = min(at + BLOCK, len(ranked))
        block = ranked[at:end]
        keys = [table[word] for word in block]
        rng.shuffle(keys)
        out.update(zip(block, keys))
        at = end
    return out


if __name__ == "__main__":
    main()
