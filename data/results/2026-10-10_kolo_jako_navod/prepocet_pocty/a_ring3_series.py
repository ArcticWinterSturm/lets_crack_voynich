"""
Second count, claim (a): ring 3 says the run 3 3 2 2 1 0 twice.

Prints every ring item by item with its angles (virtual wheel of the project), the curves of every word
under three ways of counting a bench (0, 1, 2 curves) and the steps between neighbouring words (marks
skipped). Then the two series under each way, under the readings in doubt (kedar / tedar, lkeeol with two or
three curves, eeety with three or four), and the same count on words dealt anew: (1) the counts of the words
of the ring in a new order, (2) the same, but a word after a mark stays after a mark and a word after a word
after a word.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import wheel_common as common
from collections import Counter

DEALS = 20000
SERIES = (("ofchey", "shes", "okeeod", "lkeeol", "dkedar", "aros"), ("chedaiin", "eeety", "deeodal", "tchor", "kedar", "dal"))
DOUBTS = {"as transcribed": {}, "lkeeol with one curve more": {"lkeeol": 1}, "eeety with one curve more": {"eeety": 1}, "both": {"lkeeol": 1, "eeety": 1}}


def main() -> None:
    rings = {name: common.items_of(name) for name in ("prstenec1", "prstenec3", "prstenec4")}
    for name, items in rings.items():
        print(f"## {name}: {len(items)} items, {sum(i.word for i in items)} words")
        for item in items:
            kind = "word" if item.word else "mark"
            told = f"e-run {common.run_of_e(item.glyphs)}  curves bench0/1/2 {common.curves(item.glyphs, 0)}/{common.curves(item.glyphs, 1)}/{common.curves(item.glyphs, 2)}  tall {common.tall_of(item.glyphs) or '-'}" if item.word else ""
            print(f"  {item.place:>2} {item.text:<10} {kind} {item.start:6.1f}-{item.end:6.1f} mid {item.middle:6.1f}  {told}")
        print()

    rng = random.Random(57)
    for name, items in rings.items():
        words = [item for item in items if item.word]
        after_mark = [not items[item.place - 1].word if item.place else False for item in words]
        print(f"## {name}: counts of the words in order, steps, and deals")
        for bench in (2, 1, 0):
            counts = [common.curves(item.glyphs, bench) for item in words]
            down, up, rises = steps(counts)
            print(f"  bench = {bench} curves: {' '.join(map(str, counts))}")
            print(f"    steps between neighbours {len(counts) - 1}: one down {down}, one up {up}, rises of any size {rises}, falls of any size {sum(b < a for a, b in zip(counts, counts[1:]))}")
            free = dealt(counts, None, rng)
            kept = dealt(counts, after_mark, rng)
            for label, deals in (("counts in a new order", free), ("word after a mark stays after a mark", kept)):
                as_far = sum(d - u >= down - up for d, u, _ in deals)
                as_few = sum(r <= rises for _, _, r in deals)
                print(f"    {label}: down minus up >= {down - up} in {as_far} of {DEALS} ({as_far / DEALS:.2%}); rises <= {rises} in {as_few} of {DEALS} ({as_few / DEALS:.2%})")
        print()

    ring3 = [item for item in rings["prstenec3"] if item.word]
    print("## the two series of ring 3 under each way of counting and each reading in doubt")
    for label, changed in DOUBTS.items():
        for bench in (2, 1, 0):
            told = []
            for series in SERIES:
                counts = []
                for text in series:
                    item = next(i for i in ring3 if i.text == text)
                    counts.append(common.curves(item.glyphs, bench) + changed.get(text, 0))
                never_up = all(b <= a for a, b in zip(counts, counts[1:]))
                told.append(f"{' '.join(map(str, counts))} ({'never up' if never_up else 'goes up'}; equals 3 3 2 2 1 0: {counts == [3, 3, 2, 2, 1, 0]})")
            print(f"  {label}, bench = {bench}: " + " | ".join(told))
    print()

    print("## tall sign of the words of the two series")
    for series in SERIES:
        print("  " + ", ".join(f"{text}: {common.tall_of(common.glyphs(text)) or '-'}" for text in series))
    print()

    print("## in how many of the deals of ring 3 (bench = 2) do two series of six stand anywhere")
    counts = [common.curves(item.glyphs, 2) for item in ring3]
    print(f"  as drawn: {twice(counts)} place(s) where the six counts 3 3 2 2 1 0 stand in a row")
    found = Counter(twice(rng.sample(counts, len(counts))) for _ in range(DEALS))
    print(f"  dealt anew ({DEALS} deals): the row 3 3 2 2 1 0 once in {found[1]}, twice in {found[2]}")
    weak = Counter(never_rising_rows(rng.sample(counts, len(counts))) for _ in range(DEALS))
    print(f"  as drawn: {never_rising_rows(counts)} stretches of six words that never go up and go from 3 to 0")
    print(f"  dealt anew: two such stretches in {sum(v for k, v in weak.items() if k >= 2)} of {DEALS}, one in {weak[1]}")


def steps(counts: list[int]) -> tuple[int, int, int]:
    pairs = list(zip(counts, counts[1:]))
    return sum(b - a == -1 for a, b in pairs), sum(b - a == 1 for a, b in pairs), sum(b > a for a, b in pairs)


def dealt(counts: list[int], after_mark: list[bool] | None, rng: random.Random) -> list[tuple[int, int, int]]:
    out = []
    for _ in range(DEALS):
        if after_mark is None:
            order = rng.sample(counts, len(counts))
        else:
            order = list(counts)
            for kind in (True, False):
                places = [place for place, mark in enumerate(after_mark) if mark == kind]
                values = [counts[place] for place in places]
                rng.shuffle(values)
                for place, value in zip(places, values):
                    order[place] = value
        out.append(steps(order))
    return out


def twice(counts: list[int]) -> int:
    wanted = [3, 3, 2, 2, 1, 0]
    return sum(counts[place : place + 6] == wanted for place in range(len(counts) - 5))


def never_rising_rows(counts: list[int]) -> int:
    """
    Stretches of six neighbouring words that start with 3, end with 0 and never go up; not overlapping.
    """
    found, place = 0, 0
    while place <= len(counts) - 6:
        row = counts[place : place + 6]
        if row[0] == 3 and row[-1] == 0 and all(b <= a for a, b in zip(row, row[1:])):
            found += 1
            place += 6
            continue

        place += 1
    return found


if __name__ == "__main__":
    main()
