"""
What the surplus of repeated runs is made of, and which repeated runs chance does not give.

1. Rows of three keys that stand in at least two different lines, split three ways, real against the null that
   keeps the seam (dvoji_count_runs.seam_shuffle):
   kind      all three keys different (ABC) or a key repeated (AAB, ABA, AAA)
   order     for ABC rows: the same three keys stand in another line in the same order, or only in another order
   distance  the nearest other place of the row: same page, same sheet (another page), same hand (another
             sheet), another hand
2. Every row with its expectation if keys stood independently: windows of that length in the book times the
   shares of its keys. Rows held in two lines, counted below thresholds of that expectation, real against
   null: the threshold under which the null gives few is where a repeated run is probably not chance.
3. The list: maximal runs (three words or more, extended while the keys agree) of the rows under THRESHOLD,
   both places as written.

Text      form clean (bucket for part 1 beside it), levels strict and loose (dvoji_base.py), S and raw for part 2.
Merged    only what the level says.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_surplus_run.txt
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from collections import defaultdict

import dvoji_base as base
from dvoji_count_runs import cached_key
from dvoji_count_runs import seam_shuffle

SHUFFLES = 20
SEED = 20261011
THRESHOLDS = (0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 1e9)
THRESHOLD = 0.03
DISTANCES = ("same page", "same sheet", "same hand", "other hand")

Places = dict[tuple[str, ...], list[tuple[int, int]]]


def main() -> None:
    rng = random.Random(SEED)
    for form in ("clean", "bucket"):
        lines = base.read(form)
        dealt = [seam_shuffle(lines, rng) for _ in range(SHUFFLES)]
        print(f"\n########## form {form}")
        for level in ("raw", "S", "strict", "loose"):
            real = split(lines, level)
            null = [split(deal, level) for deal in dealt]
            print(f"\n  level {level}: windows of three held in two lines, real | null mean ± sd | z | real / null")
            for name in real:
                values = [found[name] for found in null]
                mean, spread = statistics.fmean(values), statistics.pstdev(values)
                z = (real[name] - mean) / spread if spread else float("nan")
                print(f"     {name:42} {real[name]:6d} | {mean:8.1f} ± {spread:5.1f} | {z:+6.1f} | {real[name] / mean if mean else float('nan'):5.2f}")

        for level in ("raw", "S", "strict", "loose"):
            for length in (3, 4):
                real = below(lines, level, length)
                null = [below(deal, level, length) for deal in dealt]
                print(f"\n  level {level}, runs of {length}: rows held in two lines with expectation under the threshold, real | null mean | share that chance gives")
                for threshold in THRESHOLDS:
                    mean = statistics.fmean(found[threshold] for found in null)
                    print(f"     under {threshold:<8g} {real[threshold]:6d} | {mean:8.1f} | {mean / real[threshold] if real[threshold] else float('nan'):5.0%}")

    lines = base.read("clean")
    for level in ("raw", "S", "strict", "loose"):
        print(f"\n########## form clean, level {level}: maximal runs whose row of three has an expectation under {THRESHOLD}")
        listed(lines, level)


def windows(lines: list[base.Line], level: str, length: int) -> Places:
    places: Places = defaultdict(list)
    for number, line in enumerate(lines):
        keys = [None if unit is None or unit.mark else cached_key(unit.text, level) for unit in line]
        for at in range(len(keys) - length + 1):
            row = tuple(keys[at : at + length])
            if None not in row:
                places[row].append((number, at))
    return places


def in_two_lines(found: list[tuple[int, int]]) -> bool:
    return len({number for number, _ in found}) > 1


def split(lines: list[base.Line], level: str) -> dict[str, int]:
    places = windows(lines, level, 3)
    bags = defaultdict(set)
    for row, found in places.items():
        for number, _ in found:
            bags[tuple(sorted(row))].add((number, row))
    out = {name: 0 for name in ("all", "a key repeated", "three different keys", "   of these: same order elsewhere", "   of these: only another order elsewhere", *[f"   nearest other place: {distance}" for distance in DISTANCES])}
    for row, found in places.items():
        different = len(set(row)) == 3
        if in_two_lines(found):
            out["all"] += len(found)
            out["three different keys" if different else "a key repeated"] += len(found)
            if different:
                out["   of these: same order elsewhere"] += len(found)
                for number, at in found:
                    out[f"   nearest other place: {nearest(lines, number, [other for other, _ in found if other != number])}"] += 1
        elif different:
            elsewhere = {number for number, other in bags[tuple(sorted(row))] if other != row}
            out["   of these: only another order elsewhere"] += sum(1 for number, _ in found if elsewhere - {number})
    return out


def nearest(lines: list[base.Line], number: int, others: list[int]) -> str:
    here = first_unit(lines[number])
    best = len(DISTANCES) - 1
    for other in others:
        there = first_unit(lines[other])
        rank = 0 if there.page == here.page else 1 if there.sheet == here.sheet else 2 if there.hand == here.hand else 3
        best = min(best, rank)
    return DISTANCES[best]


def first_unit(line: base.Line) -> base.Unit:
    return next(unit for unit in line if unit is not None)


def expectation(lines: list[base.Line], level: str, length: int):
    counts = Counter(cached_key(unit.text, level) for line in lines for unit in line if unit is not None and not unit.mark)
    total = sum(counts.values())
    spans = sum(1 for found in windows(lines, level, length).values() for _ in found)

    def expected(row: tuple[str, ...]) -> float:
        return spans * math.prod(counts[key] / total for key in row)

    return expected


def below(lines: list[base.Line], level: str, length: int) -> dict[float, int]:
    expected = expectation(lines, level, length)
    out = {threshold: 0 for threshold in THRESHOLDS}
    for row, found in windows(lines, level, length).items():
        if in_two_lines(found):
            value = expected(row)
            for threshold in THRESHOLDS:
                out[threshold] += value < threshold
    return out


def listed(lines: list[base.Line], level: str) -> None:
    expected = expectation(lines, level, 3)
    places = windows(lines, level, 3)
    seeds = {row: found for row, found in places.items() if in_two_lines(found) and expected(row) < THRESHOLD}
    runs = set()
    for row, found in seeds.items():
        for one in range(len(found)):
            for two in range(one + 1, len(found)):
                if found[one][0] != found[two][0]:
                    runs.add(grown(lines, level, found[one], found[two]))
    shown = sorted(runs, key=lambda run: (-run[4], run[0], run[1]))
    covered = set()
    for line_one, at_one, line_two, at_two, size in shown:
        if (line_one, at_one, line_two, at_two) in covered:
            continue

        covered.add((line_one, at_one, line_two, at_two))
        first = [unit for unit in lines[line_one][at_one : at_one + size]]
        second = [unit for unit in lines[line_two][at_two : at_two + size]]
        row = tuple(cached_key(unit.text, level) for unit in first)
        least = min(expected(row[at : at + 3]) for at in range(size - 2))
        print(f"   {size} words, expectation {least:7.4f}  {' '.join(row)}")
        for units, at in ((first, at_one), (second, at_two)):
            unit = units[0]
            print(f"        {unit.where:12} hand {unit.hand} sheet {unit.sheet:3} {unit.kind} place {at + 1:2}: {' '.join(piece.written for piece in units)}")
    print(f"   {len(shown)} maximal runs from {len(seeds)} rows of three")


def grown(lines: list[base.Line], level: str, one: tuple[int, int], two: tuple[int, int]) -> tuple[int, int, int, int, int]:
    """
    The two places extended to both sides while the keys agree; lines, starts and the length of the run.
    """
    first, second = lines[one[0]], lines[two[0]]
    start_one, start_two, size = one[1], two[1], 3

    def same(at_one: int, at_two: int) -> bool:
        if not (0 <= at_one < len(first) and 0 <= at_two < len(second)):
            return False

        a, b = first[at_one], second[at_two]
        return a is not None and b is not None and not a.mark and not b.mark and cached_key(a.text, level) == cached_key(b.text, level)

    while same(start_one - 1, start_two - 1):
        start_one, start_two, size = start_one - 1, start_two - 1, size + 1
    while same(start_one + size, start_two + size):
        size += 1
    return one[0], start_one, two[0], start_two, size


if __name__ == "__main__":
    main()
