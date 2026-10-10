"""
Control for dvoji_wheel_places.py: does any other text of the book find its runs gathered on a few pages the way
the wheel does?

Sources   (a) every circle text of the book (locus kind C) with at least WORDS words, other than the wheel;
          (b) every paragraph of hand 1 and every paragraph of hands 2 and 3 with at least WORDS words.
          Of each source the first RUNS different runs of three neighbouring words (inside a line, level loose)
          are taken, as many as the wheel has.
Counted   Places of those runs on other pages than the source's own. For every source: the number of different
          runs with a place elsewhere; the largest number of different runs on one page; on two pages that
          follow each other in the book; and the number of pages that hold at least two different runs.
          Beside it the wheel (18 runs). Texts of hands 2 and 3 write rows of the commonest rests, which stand on
          dozens of pages, so the comparison that counts is with sources whose runs stand on about as many
          pages in all as the wheel's do (page times run, the wheel: 10).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_other_sources_run.txt
"""

from __future__ import annotations

from collections import Counter
from collections import defaultdict

import dvoji_base as base
from dvoji_count_runs import cached_key

WORDS = 30
RUNS = 18
LIKE_THE_WHEEL = ((6, 14), (8, 12), (10, 20))


def main() -> None:
    lines = base.read("clean")
    order = list(dict.fromkeys(next(unit for unit in line if unit is not None).page for line in lines))
    index = defaultdict(set)
    for line in lines:
        keys = [None if unit is None or unit.mark else cached_key(unit.text, "loose") for unit in line]
        for at in range(len(keys) - 2):
            row = tuple(keys[at : at + 3])
            if None not in row:
                index[row].add(line[at].page)

    sources = defaultdict(list)
    for line in lines:
        first = next(unit for unit in line if unit is not None)
        if first.page == "f57v":
            kind = "the wheel f57v"
        elif first.kind == "C":
            kind = "circle texts"
        elif first.kind == "P" and first.hand == "1":
            kind = "paragraphs of hand 1"
        elif first.kind == "P" and first.hand in "23":
            kind = "paragraphs of hands 2 and 3"
        else:
            continue

        name = (first.page, "wheel") if first.page == "f57v" else (first.page, first.locus) if first.kind == "C" else (first.page, first.paragraph)
        sources[kind, name].append(line)

    table = defaultdict(list)
    for (kind, name), text in sources.items():
        rows = []
        for line in text:
            keys = [None if unit is None or unit.mark else cached_key(unit.text, "loose") for unit in line]
            for at in range(len(keys) - 2):
                row = tuple(keys[at : at + 3])
                if None not in row and row not in rows:
                    rows.append(row)
        words = sum(1 for line in text for unit in line if unit is not None and not unit.mark)
        if words < WORDS or len(rows) < RUNS:
            continue

        rows = rows[:RUNS]
        pages = defaultdict(set)
        for row in rows:
            for page in index[row]:
                if page != name[0]:
                    pages[page].add(row)
        elsewhere = len({row for found in pages.values() for row in found})
        best = max((len(found) for found in pages.values()), default=0)
        neighbours = max((len(pages.get(one, set()) | pages.get(two, set())) for one, two in zip(order, order[1:])), default=0)
        doubles = sum(len(found) >= 2 for found in pages.values())
        incidences = sum(len(found) for found in pages.values())
        table[kind].append((name, elsewhere, best, neighbours, doubles, incidences))

    for kind, found in table.items():
        print(f"\n{kind}: {len(found)} sources of {RUNS} runs each")
        if kind == "the wheel f57v":
            print(f"   runs with a place elsewhere {found[0][1]}, most on one page {found[0][2]}, most on two neighbouring pages {found[0][3]}, pages with at least two different runs {found[0][4]}, pages times runs {found[0][5]}")
            continue

        for label, at in (("runs with a place elsewhere", 1), ("most different runs on one page", 2), ("most on two neighbouring pages", 3), ("pages with at least two different runs", 4)):
            counts = Counter(row[at] for row in found)
            print(f"   {label:40} " + ", ".join(f"{value}: {times}" for value, times in sorted(counts.items())))
        for low, high in LIKE_THE_WHEEL:
            few = [row for row in found if low <= row[5] <= high]
            print(f"   sources whose runs stand on {low} to {high} pages in all (the wheel: 10): {len(few)}; of these with two pages of at least two runs: {sum(row[4] >= 2 for row in few)}; with three or more on two neighbouring pages: {sum(row[3] >= 3 for row in few)}; with both: {sum(row[4] >= 2 and row[3] >= 3 for row in few)}")


if __name__ == "__main__":
    main()
