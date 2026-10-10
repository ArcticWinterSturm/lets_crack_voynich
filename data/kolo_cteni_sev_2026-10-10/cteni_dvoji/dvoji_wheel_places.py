"""
Where does the book write the runs of the wheel again, and do those places gather on f66r and on f86v5 / f86v6?

Source    Every run of three neighbouring words of rings 1, 3 and 4 of f57v with no mark between them (11 + 4 + 3
          = 18 runs), as rows of loose keys.
Counted   For every page of the book (f57v left out): how many different runs of the wheel have a place on it
          and how many places. Real: which pages, with the places as written.
Nulls     S  the seam kept: the words of every page dealt among places of the same first and last glyph
          P  the words of every page dealt freely among the places of that page
          H  the words of every hand dealt freely among all places of that hand
          DEALS deals each. Asked of every deal:
             f66r has places of at least two different runs; f86v6 has; f86v5 and f86v6 together have places
             of at least three; the three pages together hold at least four different runs; and, without naming
             a page, SOME page of the book has at least two different runs / some two neighbouring pages (in
             the order of the book) have at least three.
          The last two pay for having looked at these pages because something was seen there.

Text      form clean, level loose. The wheel itself is never dealt.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_wheel_places_run.txt
"""

from __future__ import annotations

import random
from collections import Counter
from collections import defaultdict

import dvoji_base as base
from dvoji_count_runs import cached_key
from dvoji_count_runs import seam_shuffle

DEALS = 300
SEED = 20261020
NAMED = ("f66r", "f86v5", "f86v6")


def main() -> None:
    lines = base.read("clean")
    wheel = [line for line in lines if line[0] is not None and line[0].page == "f57v" and line[0].locus in ("R1", "R3", "R4")]
    book = [line for line in lines if next(unit for unit in line if unit is not None).page != "f57v"]
    rows = set()
    for line in wheel:
        for at in range(len(line) - 2):
            three = line[at : at + 3]
            if not any(unit.mark for unit in three):
                rows.add(tuple(cached_key(unit.text, "loose") for unit in three))
    order = list(dict.fromkeys(next(unit for unit in line if unit is not None).page for line in book))
    print(f"{len(rows)} different runs of three on the wheel; {len(order)} pages in the book")

    real = found(book, rows)
    print("\nreal: pages with a place of a run of the wheel")
    for page, places in sorted(real.items(), key=lambda item: order.index(item[0])):
        print(f"   {page:8} {len({row for row, _ in places})} runs, {len(places)} places: " + "; ".join(f"{' '.join(row)} = {written}" for row, written in places))
    print("   " + "; ".join(f"{name}: {value}" for name, value in asked(real, order).items()))

    rng = random.Random(SEED)
    for name, deal in (("S, the seam kept", lambda: seam_shuffle(book, rng)), ("P, free inside the page", lambda: free(book, rng, lambda unit: unit.page)), ("H, free inside the hand", lambda: free(book, rng, lambda unit: unit.hand))):
        counts = Counter()
        places = 0
        for _ in range(DEALS):
            dealt = found(deal(), rows)
            places += sum(len(found_here) for found_here in dealt.values())
            counts.update(question for question, value in asked(dealt, order).items() if value)
        print(f"\nnull {name}, {DEALS} deals: places of wheel runs in the book {places / DEALS:.1f} a deal (real {sum(len(places_here) for places_here in real.values())})")
        for question in asked(real, order):
            print(f"   {question}: {counts[question]} of {DEALS}")


def found(lines: list[base.Line], rows: set[tuple[str, ...]]) -> dict[str, list[tuple[tuple[str, ...], str]]]:
    out = defaultdict(list)
    for line in lines:
        keys = [None if unit is None or unit.mark else cached_key(unit.text, "loose") for unit in line]
        for at in range(len(keys) - 2):
            row = tuple(keys[at : at + 3])
            if row in rows:
                out[line[at].page].append((row, f"{line[at].where} {' '.join(unit.text for unit in line[at : at + 3])}"))
    return out


def asked(places: dict[str, list], order: list[str]) -> dict[str, bool]:
    runs = {page: {row for row, _ in found_here} for page, found_here in places.items()}

    def on(*pages: str) -> set:
        return set().union(*(runs.get(page, set()) for page in pages))

    neighbours = max((len(on(one, two)) for one, two in zip(order, order[1:])), default=0)
    return {
        "f66r has at least two different runs": len(on("f66r")) >= 2,
        "f86v6 has at least two different runs": len(on("f86v6")) >= 2,
        "f86v5 and f86v6 together have at least three": len(on("f86v5", "f86v6")) >= 3,
        "the three pages together have at least four": len(on(*NAMED)) >= 4,
        "SOME page has at least two different runs": max((len(found_here) for found_here in runs.values()), default=0) >= 2,
        "SOME two neighbouring pages have at least three": neighbours >= 3,
    }


def free(lines: list[base.Line], rng: random.Random, pool_of) -> list[base.Line]:
    pools = defaultdict(list)
    for line in lines:
        for unit in line:
            if unit is not None and not unit.mark:
                pools[pool_of(unit)].append(unit.text)
    for pool in pools.values():
        rng.shuffle(pool)
    return [[unit if unit is None or unit.mark else base.Unit(pools[pool_of(unit)].pop(), unit.page, unit.locus, unit.kind, unit.hand, unit.language, unit.quire, unit.sheet, unit.paragraph, unit.line_in_paragraph, unit.place, unit.letter, unit.written, unit.mark) for unit in line] for line in lines]


if __name__ == "__main__":
    main()
