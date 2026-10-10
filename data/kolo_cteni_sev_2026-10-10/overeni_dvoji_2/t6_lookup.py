"""
Step 5 of the proposal (look the run of three rests up in the lists of the book) on the parts it names and on a
part of my choice, against the same lines with their words in shuffled order.

Parts     named: rings 1, 3 and 4 of f57v, f66r.50, f66r.51, f86v5.7, f86v6.36, f86v6.40
          mine:  every other line of text of leaf f66r (the leaf the seam rule was shown on), taken together
Counted   For every part: its runs of three neighbouring rests (no mark and no dropped word inside) and how many
          of them stand in another line of the book ('found'), level strict and level loose; whether the part
          OPENS with a run that stands elsewhere.
Control   The same part with its words in shuffled order (marks and dropped words stay where they are; for my
          part every line is shuffled in itself). SHUFFLES orders: mean number found, the share of orders with
          at least as many found as the real order, the share of orders that open with a run found elsewhere.
          The book the runs are looked up in is the real book without the part's own lines.
Beside    The rest of the three lines after their first three words: rests two of them share at the same place
          and anywhere, and the same for ring 3 against the two pages.
Merged    Only what the level says.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t6_lookup_run.txt
"""

from __future__ import annotations

import random

import strip

SHUFFLES = 2000
SEED = 20261104
NAMED = ("f57v.R1", "f57v.R3", "f57v.R4", "f66r.50", "f66r.51", "f86v5.7", "f86v6.36", "f86v6.40")
THREE = ("f57v.R3", "f66r.50", "f86v5.7")


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    numbers = {line.where: number for number, line in enumerate(lines)}
    mine = [number for number, line in enumerate(lines) if line.page == "f66r" and line.kind == "P" and line.where not in ("f66r.50", "f66r.51")]
    parts = [(name, [numbers[name]]) for name in NAMED] + [(f"f66r, its other {len(mine)} lines of text", mine)]

    for level in ("strict", "loose"):
        rows = strip.keyed(lines, level)
        places = strip.windows(rows)
        print(f"\n########## level {level}: runs of three of the part that stand in another line of the book | the same part with its words in shuffled order ({SHUFFLES} orders)")
        for name, own in parts:
            real, runs, opens, shown = found(rows, places, own, [rows[number] for number in own])
            counts, opening = [], 0
            for _ in range(SHUFFLES):
                dealt = [shuffled(rows[number], rng) for number in own]
                count, _, opened, _ = found(rows, places, own, dealt)
                counts.append(count)
                opening += opened
            mean = sum(counts) / len(counts)
            print(f"   {name:34} runs {runs:3d}, found {real:2d}, lines that open with a found run {opens} of {len(own)} | shuffled: found {mean:5.2f} on average, at least {real} in {sum(count >= real for count in counts) / SHUFFLES:5.1%} of the orders, lines that open with a found run {opening / SHUFFLES:5.3f} on average")
            for row, others in shown:
                print(f"        {' '.join(row):26} in {len(others)} other lines: {', '.join(lines[number].where for number in sorted(others)[:6])}")

    print("\n########## the three lines after their first three words")
    for level in ("strict", "loose"):
        rows = strip.keyed(lines, level)
        tails = {name: [key for key in rows[numbers[name]] if key is not None][3:] for name in THREE}
        for one, two in (("f66r.50", "f86v5.7"), ("f57v.R3", "f66r.50"), ("f57v.R3", "f86v5.7")):
            aligned = sum(a == b for a, b in zip(tails[one], tails[two]))
            common = sorted(set(tails[one]) & set(tails[two]))
            print(f"   level {level:6} {one} against {two}: words after the third {len(tails[one])} and {len(tails[two])}; the same rest at the same place {aligned} of {min(len(tails[one]), len(tails[two]))}; rests in both anywhere: {common or 'none'}")


def found(rows: list[list[str | None]], places: dict, own: list[int], given: list[list[str | None]]) -> tuple[int, int, int, list]:
    """
    The runs of three of the given lines, how many stand in a line of the book that is not one of `own`, and
    how many of the given lines open with such a run.
    """
    count = runs = opens = 0
    shown = []
    for row in given:
        first = next((at for at, key in enumerate(row) if key is not None), None)
        for at in range(len(row) - 2):
            run = tuple(row[at : at + 3])
            if None in run:
                continue

            runs += 1
            others = {number for number, _ in places.get(run, ()) if number not in own}
            if others:
                count += 1
                shown.append((run, others))
                opens += at == first
    return count, runs, opens, shown


def shuffled(row: list[str | None], rng: random.Random) -> list[str | None]:
    words = [key for key in row if key is not None]
    rng.shuffle(words)
    dealt = iter(words)
    return [None if key is None else next(dealt) for key in row]


if __name__ == "__main__":
    main()
