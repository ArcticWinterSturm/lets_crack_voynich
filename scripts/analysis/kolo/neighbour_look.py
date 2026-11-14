"""
A look, not a measurement: where on the wheel does the difference between two near neighbouring words lie?

Question: when two neighbouring words of a page differ a little (the near pairs table of `small_steps.py pairs`),
is the piece that differs something that lies right beside on the wheel f57v?

What is shown, per pair: for a swap of one sign for another, whether the two signs stand next to each other along
a ring (rings 1 to 4, read sign by sign with `box.wheel.cut`), whether the border of an item runs between them
("border") or both are inside one item ("inside"), and their places in the row of seventeen (counted from 1).
A swap where one side is more than one sign prints "bench against sign". For an added or dropped piece, whether
the piece together with the sign beside it (both signs beside it when it is inside the word) stands consecutively
along a ring, again across an item border or inside one item. The last line counts the pairs of each grade.

Null: the same listing counted over the table of the same pages dealt anew (`small_steps.py pairs --deals`), one
line of counts per deal. There is no verdict and no planted text: with 64 pairs the count has no power, the
listing is there for the words.

Nothing is merged; the words come as the pairs table has them (alphabet of the wheel, `ch` and `sh` signs of the
wheel, a bench with a gallows one unit). Pairs of kind "same" are skipped. The source of every page is in the
header of the pairs table; pages not among f66r, f58r, f49v, f85r1 are marked (ZL).

Run from data/:
    PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/neighbour_look.py \
        results/2026-11-14_neighbour_look/near_pairs_six_pages.tsv \
        results/2026-11-14_neighbour_look/near_pairs_six_pages_dealt20.tsv
"""

from __future__ import annotations

import sys
import csv
from pathlib import Path
from collections import Counter

from box.wheel import cut

BENCHES = ("cth", "ckh", "cph", "cfh", "ch", "sh")
HIS_PAGES = ("f66r", "f58r", "f49v", "f85r1")
ROW = 17


def main() -> None:
    table = Path(sys.argv[1])
    dealt = Path(sys.argv[2])
    rings = {ring: flat_ring(ring) for ring in cut.ROUND_RINGS}

    rows = read(table)
    print("== text ==")
    seen = Counter()
    for row in rows:
        verdict = laid(row, rings)
        if verdict is None:
            continue

        seen[(row["kind"] == "swap", grade(verdict))] += 1
        mark = "" if row["line"].split(".")[0] in HIS_PAGES else " (ZL)"
        print(
            f"{row['line']:9} {row['first']:>9} -> {row['second']:<9} {row['kind']:4} {row['where']:6} {verdict}{mark}"
        )
    print(tally(seen))

    print("== dealt, per deal ==")
    per_deal: dict[str, Counter] = {}
    for row in read(dealt):
        verdict = laid(row, rings)
        if verdict is None:
            continue

        per_deal.setdefault(row["deal"], Counter())[
            (row["kind"] == "swap", grade(verdict))
        ] += 1
    for deal, counted in sorted(per_deal.items(), key=lambda pair: int(pair[0])):
        print(deal, tally(counted))


def laid(row: dict[str, str], rings: dict[int, list[tuple[str, int]]]) -> str | None:
    if row["kind"] == "same":
        return None

    dropped = signs_of(row["dropped"])
    added = signs_of(row["added"])
    if row["kind"] == "swap":
        if len(dropped) != 1 or len(added) != 1:
            return "bench against sign"
        return swap_on_wheel(dropped[0], added[0], rings)

    longer = row["second"] if row["kind"] == "add" else row["first"]
    return run_on_wheel(tokens(longer), added or dropped, row["where"], rings)


def swap_on_wheel(one: str, other: str, rings: dict[int, list[tuple[str, int]]]) -> str:
    beside = []
    for ring, flat in rings.items():
        for at, (sign, item) in enumerate(flat):
            after, after_item = flat[(at + 1) % len(flat)]
            if {sign, after} == {one, other}:
                border = "border" if item != after_item else "inside"
                beside.append(f"r{ring}:{item} {sign} {after} ({border})")

    row = [sign for sign, _ in rings[2]][:ROW]
    apart = ""
    if one in row and other in row:
        apart = f" row {row.index(one) + 1}>{row.index(other) + 1}"
    if beside:
        return "ring neighbours " + ", ".join(beside) + apart
    return "not neighbours" + apart


def run_on_wheel(
    word: list[str], run: list[str], where: str, rings: dict[int, list[tuple[str, int]]]
) -> str:
    size = len(run)
    if where == "front":
        wanted = word[: size + 1]
    elif where == "end":
        wanted = word[len(word) - size - 1 :]
    else:
        inside = [
            at for at in range(1, len(word) - size) if word[at : at + size] == run
        ]
        if not inside:
            return "no run (not found in the word)"

        wanted = word[inside[0] - 1 : inside[0] + size + 1]

    found = []
    for ring, flat in rings.items():
        for at in range(len(flat)):
            window = [flat[(at + step) % len(flat)] for step in range(len(wanted))]
            if [sign for sign, _ in window] == wanted:
                items = sorted({item for _, item in window})
                border = "border" if len(items) > 1 else "inside"
                found.append(f"r{ring}:{items[0]} ({border})")
    if found:
        return f"ring run {' '.join(wanted)} at " + ", ".join(found)
    return f"no run {' '.join(wanted)}"


def grade(verdict: str) -> str:
    if "(border)" in verdict:
        return "border"
    if "(inside)" in verdict:
        return "inside"
    return "none"


def tally(seen: Counter) -> str:
    swaps = sum(count for (swap, _), count in seen.items() if swap)
    runs = sum(count for (swap, _), count in seen.items() if not swap)
    return (
        f"swaps {swaps}: border {seen[(True, 'border')]}, inside only {seen[(True, 'inside')]} | "
        f"runs {runs}: border {seen[(False, 'border')]}, inside only {seen[(False, 'inside')]}"
    )


def flat_ring(ring: int) -> list[tuple[str, int]]:
    return [
        (atom.text, place)
        for place, item in enumerate(cut.ring_atoms(ring, cut.SIGN))
        for atom in item
    ]


def read(path: Path) -> list[dict[str, str]]:
    lines = [line for line in path.read_text().splitlines() if not line.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def signs_of(cell: str) -> list[str]:
    return [] if cell == "-" else cell.split()


def tokens(word: str) -> list[str]:
    out = []
    at = 0
    while at < len(word):
        bench = next((bench for bench in BENCHES if word.startswith(bench, at)), None)
        out.append(bench or word[at])
        at += len(out[-1])
    return out


if __name__ == "__main__":
    main()
