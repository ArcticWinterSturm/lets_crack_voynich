"""
The third place: f86v6.40 begins 'daiin ar qotal', ring 3 ends 'daiin aiin otal daro'; f86v6.36 begins 'dairal
daiin', 'dairal' stands outside the wheel and ring 3 begins 'daiin'. Does the table tie them, and how often does a
page do that by itself?

Asked     At which level are 'daiin ar qotal' and 'daiin aiin otal' one row (the entry that is needed), and in how
          many lines of the book that row stands.
Control   The words of page f86v6 dealt freely among the places of the page, and the words of f86v5 and f86v6
          together dealt among the places of both pages; DEALS deals. Counted: a line of f86v6 begins with the
          row; a line of f86v5 or f86v6 begins with it; a line begins with the pair (rest of dairal, rest of
          daiin); both. And without naming the run: a line of f86v5 or f86v6 begins with ANY of the runs of
          three of the wheel (the 18 runs with no mark inside) other than the opening.
Merged    Level loose (and strict beside it).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t8_third_place_run.txt
"""

from __future__ import annotations

import random

import strip

DEALS = 5000
SEED = 20261107


def main() -> None:
    rng = random.Random(SEED)
    lines = strip.book("clean", "computed")
    for level in ("strict", "loose"):
        ring_end = tuple(strip.rest(word, level) for word in ("daiin", "aiin", "otal"))
        page_start = tuple(strip.rest(word, level) for word in ("daiin", "ar", "qotal"))
        print(f"level {level}: ring 3 ends {' '.join(ring_end)}, f86v6.40 begins {' '.join(page_start)}: one row {ring_end == page_start}")

    rows = strip.keyed(lines, "loose")
    row = tuple(strip.rest(word, "loose") for word in ("daiin", "aiin", "otal"))
    pair = tuple(strip.rest(word, "loose") for word in ("dairal", "daiin"))
    places = strip.windows(rows)
    print(f"the row {' '.join(row)} stands in {len(places[row])} places of the book: {[lines[number].where + ' word ' + str(at + 1) for number, at in places[row]]}")
    wheel_runs = set()
    for number, line in enumerate(lines):
        if line.page == "f57v" and line.locus in strip.RINGS:
            for at in range(len(rows[number]) - 2):
                run = tuple(rows[number][at : at + 3])
                if None not in run:
                    wheel_runs.add(run)
    opening = tuple(strip.rest(word, "loose") for word in ("daiin", "otey", "ofchey"))
    others = wheel_runs - {opening}
    print(f"runs of three on the wheel: {len(wheel_runs)}; without the opening {len(others)}")

    pages = {name: [number for number, line in enumerate(lines) if line.page == name and line.kind == "P"] for name in ("f86v5", "f86v6")}
    for name, numbers in pages.items():
        begins = [tuple(key for key in rows[number] if key is not None)[:3] for number in numbers]
        print(f"real {name}: {len(numbers)} lines; begin with the row {sum(start == row for start in begins)}, with the pair {sum(start[:2] == pair for start in begins)}, with any other run of the wheel {sum(start in others for start in begins)}")

    for name, numbers in (("the words of f86v6 dealt inside the page", pages["f86v6"]), ("the words of f86v5 and f86v6 dealt among both pages", pages["f86v5"] + pages["f86v6"])):
        counts = {"a line of f86v6 begins with the row": 0, "a line of f86v6 begins with the pair": 0, "f86v6 has both": 0, "a line of the dealt pages begins with any other run of the wheel": 0, "two lines of the dealt pages begin with two different other runs of the wheel": 0}
        for _ in range(DEALS):
            words = [key for number in numbers for key in rows[number] if key is not None]
            rng.shuffle(words)
            dealt = iter(words)
            begins = {}
            for number in numbers:
                line = [next(dealt) for key in rows[number] if key is not None]
                begins[number] = tuple(line[:3])
            on_six = [begins[number] for number in pages["f86v6"]]
            has_row, has_pair = any(start == row for start in on_six), any(start[:2] == pair for start in on_six)
            found = {start for start in begins.values() if start in others}
            counts["a line of f86v6 begins with the row"] += has_row
            counts["a line of f86v6 begins with the pair"] += has_pair
            counts["f86v6 has both"] += has_row and has_pair
            counts["a line of the dealt pages begins with any other run of the wheel"] += bool(found)
            counts["two lines of the dealt pages begin with two different other runs of the wheel"] += len(found) > 1
        print(f"\n{name}, {DEALS} deals:")
        for label, times in counts.items():
            print(f"   {label:82} {times:5d} ({times / DEALS:6.2%})")


if __name__ == "__main__":
    main()
