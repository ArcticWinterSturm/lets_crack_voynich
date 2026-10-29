"""
Is the start of ring 3 a formula the book writes elsewhere, or do only the two lines of f66r copy the ring?

Every line of the book (all loci but f57v itself) against ring 3 and ring 1 with the measure of the earlier
run 'zdroj' (form L1: t as k, f as p, sh as ch, cth as ckh, cfh as cph, runs of i and of e as one, final edy
as ey; a ring word lies in a word of the line with at most length // 4 changes and weighs length - 1.5 *
changes; a skipped word costs 0.75; best local run, the ring a circle). Printed: the best lines of the book,
where f66r.50 and f66r.63 stand among them, and the same with the words of the ring dealt anew (how many
lines of the book reach the run of f66r.50 on a dealt ring).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import csv
import sys
import random
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent.parent / "zdroj"))

from zdroj_common import text_likeness  # noqa: E402

RING3 = "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal daiin aiin otal daro".split()
RING1 = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin".split()
SKIP = 0.75
DEALS = 200


def main() -> None:
    lines = read()
    print(f"{len(lines)} lines of the book (all loci, f57v left out)")
    for name, ring in (("ring 3", RING3), ("ring 1", RING1)):
        print()
        print(f"== {name}: {' '.join(ring)}")
        for direction in (1, -1):
            scored = sorted(((run(ring, words, direction), key, words) for key, words in lines), key=lambda item: -item[0][0])
            print(f"-- {'clockwise' if direction == 1 else 'anticlockwise'}: the 25 best lines")
            for (score, pairs), key, words in scored[:25]:
                shown = ", ".join(f"{ring[a]}>{words[b]}" for a, b in pairs)
                print(f"   {score:5.1f} {key:12s} {len(words):2d} words  {shown}")
            for locus in ("f66r.50", "f66r.63"):
                at = next(i for i, item in enumerate(scored) if item[1] == locus)
                print(f"   {locus}: run {scored[at][0][0]:.1f}, place {at + 1} of {len(scored)}; lines with at least that run: {sum(1 for item in scored if item[0][0] >= scored[at][0][0])}")
            levels = (8, 10, 12, 14, 16)
            print("   lines of the book reaching a run of " + ", ".join(f"{level}: {sum(1 for item in scored if item[0][0] >= level)}" for level in levels))
        dealt(name, ring, lines)


def read() -> list[tuple[str, list[str]]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    for row in rows:
        if row["page"] != "f57v" and "?" not in row["written"]:
            lines[f"{row['page']}.{row['locus']}"].append(row["written"])
    return list(lines.items())


def run(ring: list[str], words: list[str], direction: int) -> tuple[float, list[tuple[int, int]]]:
    order = list(range(len(ring)))[::direction]
    best: tuple[float, list[tuple[int, int]]] = (0.0, [])
    above: list[tuple[float, list]] = [(0.0, [])] * (len(words) + 1)
    for place in order * 2:
        row: list[tuple[float, list]] = [(0.0, [])] * (len(words) + 1)
        for at in range(1, len(words) + 1):
            options = [(0.0, []), (above[at][0] - SKIP, above[at][1]), (row[at - 1][0] - SKIP, row[at - 1][1])]
            gain = text_likeness(ring[place], words[at - 1], "L1", "strict")
            if gain > 0:
                options.append((above[at - 1][0] + gain, above[at - 1][1] + [(place, at - 1)]))
            row[at] = max(options, key=lambda option: option[0])
            if row[at][0] > best[0]:
                best = row[at]
        above = row
    return best


def dealt(name: str, ring: list[str], lines: list[tuple[str, list[str]]]) -> None:
    """
    The same scan with the words of the ring dealt anew among its places: how often does the best line of the
    whole book reach what f66r.50 reaches, and how many lines reach 10.
    """
    rng = random.Random(1)
    tops = []
    tens = []
    sample = [item for item in lines if len(item[1]) >= 4]
    sample = rng.sample(sample, 1500)
    for _ in range(DEALS // 10):
        mixed = ring[:]
        rng.shuffle(mixed)
        scores = [run(mixed, words, 1)[0] for _, words in sample]
        tops.append(max(scores))
        tens.append(sum(1 for score in scores if score >= 10))
    real = [run(ring, words, 1)[0] for _, words in sample]
    print(f"-- {name} dealt anew {DEALS // 10} times, clockwise, on 1500 lines of four words or more drawn from the book:")
    print(f"   real ring: best {max(real):.1f}, lines at 10 or more {sum(1 for score in real if score >= 10)}")
    print(f"   dealt rings: best line {min(tops):.1f} to {max(tops):.1f} (mean {sum(tops) / len(tops):.1f}); lines at 10 or more {min(tens)} to {max(tens)} (mean {sum(tens) / len(tens):.1f})")


if __name__ == "__main__":
    sys.exit(main())
