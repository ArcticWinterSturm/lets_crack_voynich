"""
Step 3, one more control from the task: every ring with its groups of marks dealt anew among the gaps between
its words.

The words of a ring keep their order; its groups of marks (neighbouring marks are one group) are dealt among the
gaps (before the first word, between two words, after the last), at most one group a gap. The runs of three with
no mark between them change with it. Counted over DEALS deals, level loose, form clean: runs of three, runs with
a place in the book, places, places on the named pages; and how often the opening and the three found runs all
stay unbroken.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > ov_marks_run.txt
"""

from __future__ import annotations

import random
from collections import Counter
from collections import defaultdict

import ov_base as base

LEVEL = "loose"
DEALS = 5000
SEED = 20261013
FOUND = ("daiin otey ofchey", "daiir otey dshdy", "qokar okal okal", "daiin aiin otal")


def main() -> None:
    lines = [line for line in base.book("clean") if next(word for word in line if word is not None).page != "f57v"]
    index = defaultdict(list)
    for line in lines:
        for three in base.runs(line):
            index[tuple(base.key(word.text, LEVEL) for word in three)].append(three[0].page)
    rings = base.wheel()
    shapes = {}
    for ring, items in rings.items():
        words = [word.text for word in items if not word.mark]
        groups, gap, inside = [], 0, False
        for word in items:
            if word.mark:
                if not inside:
                    groups.append(gap)
                inside = True
            else:
                gap += 1
                inside = False
        shapes[ring] = (words, groups)
        print(f"{ring}: {len(words)} words, {len(groups)} groups of marks in {len(words) + 1} gaps; real gaps with a group: {groups}")

    found_rows = {tuple(base.key(word, LEVEL) for word in run.split()) for run in FOUND}
    print("real: " + shown(measured({ring: set(groups) for ring, (words, groups) in shapes.items()}, shapes, index, found_rows)))
    rng = random.Random(SEED)
    sums, counts = Counter(), Counter()
    for _ in range(DEALS):
        dealt = {ring: set(rng.sample(range(len(words) + 1), len(groups))) for ring, (words, groups) in shapes.items()}
        found = measured(dealt, shapes, index, found_rows)
        for key, value in found.items():
            sums[key] += value
        counts["all four found runs unbroken"] += found["of the four found runs unbroken"] == 4
        counts["at least 5 places on the named pages"] += found["places on the named pages"] >= 5
        counts["more than 5 places on the named pages"] += found["places on the named pages"] > 5
    print(f"dealt, {DEALS} deals, means: " + "; ".join(f"{key} {value / DEALS:.2f}" for key, value in sums.items()))
    for key, value in counts.items():
        print(f"   {key}: {value} of {DEALS} = {value / DEALS:.2%}")


def measured(broken: dict[str, set[int]], shapes: dict, index: dict, found_rows: set) -> dict[str, int]:
    out = Counter({"runs of three": 0, "runs with a place": 0, "places": 0, "places on the named pages": 0, "of the four found runs unbroken": 0})
    seen = set()
    for ring, (words, _) in shapes.items():
        for at in range(len(words) - 2):
            if at + 1 in broken[ring] or at + 2 in broken[ring]:
                continue

            out["runs of three"] += 1
            row = tuple(base.key(word, LEVEL) for word in words[at : at + 3])
            if row in seen:
                continue

            seen.add(row)
            places = index.get(row, [])
            out["runs with a place"] += bool(places)
            out["places"] += len(places)
            out["places on the named pages"] += sum(page in base.NAMED for page in places)
            out["of the four found runs unbroken"] += row in found_rows
    return dict(out)


def shown(found: dict[str, int]) -> str:
    return "; ".join(f"{key} {value}" for key, value in found.items())


if __name__ == "__main__":
    main()
