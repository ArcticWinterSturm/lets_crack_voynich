"""
Where on the wheel each line of f66r takes its pieces, next to the sign of the column beside it.

Question  Does "where on the wheel a line takes" jump on the lines with a special sign (169, x, 172, 195), at the
          boundaries of the blocks of the column of words or at the paragraph boundaries, more than between
          neighbouring lines inside a block?
Measure   Every word through box.wheel.envelope (mode wheel, rings 1 to 4), EVERY decomposition of every variant,
          counted without listing them (forward and backward counts over the lattice): each letter of a piece
          spreads its weight evenly over every place the piece stands at. A word is a distribution over ring (1, 2
          = the row, 3, 4) and, for rings 1, 3, 4, over the quarter of the row the place lies over in the drawn
          position (12 cells); a line is the mean of its decomposable words. The jump into line L is the total
          variation distance between the 12-cell profiles of lines L-1 and L. As a contrast only: the same with the
          decompositions of fewest pieces.
Freedom   A word whose profile lies within 0.1 (TV) of the mean word of the page says nothing about where: it can
          be taken from anywhere; counted per line.
Null      The 31 jumps are relabelled: the mean jump of a class against the mean of 20000 random sets of the same
          number of jumps (p larger and p smaller). A jump between two short lines is larger by noise alone (line 7
          has 3 words, line 32 has 4), so the classes are also tested on the excess of each jump over the jump
          expected when the words are shuffled between the lines, the sizes of the lines kept.
Axes      both assignments of sign to line (column_common: order, height), each with its own special lines and blocks.
Source    his reading (remotefox/cteni/f66r.txt through box.sources.f66r.lines), the wheel through box.sources.wheel.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/column_where.py
"""

from __future__ import annotations

import random
import statistics

import column_common as common
from box.wheel import envelope

CELLS = tuple((ring, quarter) for ring in common.OUTPUT_RINGS for quarter in (1, 2, 3, 4))
RINGS = (1, 2, 3, 4)
DRAWS = 20000
SHUFFLES = 2000
FREE = 0.1
PARAGRAPH_STARTS = frozenset(
    line for line in range(2, common.LINES + 1) if common.paragraph_of()[line - 1] != common.paragraph_of()[line - 2]
)


def main() -> None:
    profiles = {
        mode: [[word_profile(env, mode) for env in line] for line in common.envelopes()] for mode in ("all", "fewest")
    }
    page_mean = {mode: mean_profile([p for line in profiles[mode] for p in line if p is not None]) for mode in profiles}

    for mode in ("all", "fewest"):
        print(f"\n######## decompositions: {mode}")
        line_profiles = [mean_profile([p for p in line if p is not None]) for line in profiles[mode]]
        jumps = {
            line: tv(cells(line_profiles[line - 2]), cells(line_profiles[line - 1]))
            for line in range(2, common.LINES + 1)
        }
        free = [
            sum(p is not None and tv(cells(p), cells(page_mean[mode])) < FREE for p in line) for line in profiles[mode]
        ]
        decomposable = [sum(p is not None for p in line) for line in profiles[mode]]
        print(
            f"words that say nothing about where (TV to the mean word < {FREE}): {sum(free)} of {sum(decomposable)} decomposable words"
        )
        expected = shuffled_jumps(profiles[mode])
        excess = {line: jumps[line] - expected[line] for line in jumps}
        for assignment in ("order", "height"):
            print_table(assignment, line_profiles, jumps, free, decomposable)
            print("raw jumps:")
            print_classes(assignment, jumps)
            print(
                f"jumps minus the jump expected from the sizes of the two lines (words shuffled between lines, {SHUFFLES} times):"
            )
            print_classes(assignment, excess)
            touching = PARAGRAPH_STARTS | {line + 1 for line in PARAGRAPH_STARTS}
            print(
                f"the same excess, transitions touching a first line of a paragraph left out (H3; into lines {sorted(touching)}):"
            )
            print_classes(assignment, {line: value for line, value in excess.items() if line not in touching})


def shuffled_jumps(by_line: list[list[dict | None]]) -> dict[int, float]:
    """The mean jump into every line when the decomposable words are shuffled between lines, sizes kept."""
    rng = random.Random(2411)
    pool = [p for line in by_line for p in line if p is not None]
    sizes = [sum(p is not None for p in line) for line in by_line]
    total = {line: 0.0 for line in range(2, common.LINES + 1)}
    for _ in range(SHUFFLES):
        rng.shuffle(pool)
        at, line_profiles = 0, []
        for size in sizes:
            line_profiles.append(cells(mean_profile(pool[at : at + size])))
            at += size
        for line in total:
            total[line] += tv(line_profiles[line - 2], line_profiles[line - 1])
    return {line: value / SHUFFLES for line, value in total.items()}


def word_profile(env: envelope.Envelope, mode: str) -> dict | None:
    """The distribution of a word over ring and ring x quarter (see the module); None when it has no decomposition."""
    mass: dict = {}
    for variant in env.variants:
        add_variant(variant, mode, mass)
    total = sum(value for key, value in mass.items() if key[0] == "ring")
    if total == 0:
        return None
    return {key: value / total for key, value in mass.items()}


def add_variant(variant: envelope.Variant, mode: str, mass: dict) -> None:
    size = len(variant.letters)
    edges = variant.edges
    least = [None] * (size + 1)
    least[size] = 0
    back = [0] * (size + 1)
    back[size] = 1
    for start in range(size - 1, -1, -1):
        for end in edges[start]:
            if least[end] is None:
                continue
            if mode == "all":
                back[start] += back[end]
                continue
            cost = least[end] + 1
            if least[start] is None or cost < least[start]:
                least[start], back[start] = cost, back[end]
            elif cost == least[start]:
                back[start] += back[end]
        if mode == "all" and back[start]:
            least[start] = 0
    if back[0] == 0:
        return

    front = [0] * (size + 1)
    front[0] = 1
    depth = [None] * (size + 1)
    depth[0] = 0
    for start in range(size):
        if not front[start]:
            continue
        for end in edges[start]:
            if least[end] is None:
                continue
            if mode == "fewest" and depth[start] + 1 + least[end] != least[0]:
                continue
            front[end] += front[start]
            depth[end] = depth[start] + 1
            weight = front[start] * back[end] * (end - start)
            locations = variant.piece(start, end).locations
            share = weight / len(locations)
            for location in locations:
                mass[("ring", location.ring)] = mass.get(("ring", location.ring), 0) + share
                if location.ring in common.OUTPUT_RINGS:
                    mass[(location.ring, location.quarter)] = mass.get((location.ring, location.quarter), 0) + share


def mean_profile(found: list[dict]) -> dict:
    keys = {key for p in found for key in p}
    return {key: sum(p.get(key, 0) for p in found) / len(found) for key in keys}


def cells(profile: dict) -> list[float]:
    raw = [profile.get(cell, 0.0) for cell in CELLS]
    total = sum(raw)
    return [value / total for value in raw]


def tv(a: list[float], b: list[float]) -> float:
    return sum(abs(x - y) for x, y in zip(a, b)) / 2


def special_lines(assignment: str) -> frozenset[int]:
    return frozenset(
        line
        for line, signs in common.signs_of_line(assignment).items()
        if any(sign.text in common.SPECIAL for sign in signs)
    )


def print_table(
    assignment: str, line_profiles: list[dict], jumps: dict, free: list[int], decomposable: list[int]
) -> None:
    signs = common.signs_of_line(assignment)
    blocks = common.block_starts(assignment)
    special = special_lines(assignment)
    print(
        f"\n== assignment {assignment}: special lines {sorted(special)}, blocks open at {sorted(blocks)}, paragraphs open at {sorted(PARAGRAPH_STARTS)}"
    )
    print(
        "line sign  mark  words free | r1   r2   r3   r4  | quarters of rings 1,3,4: q1   q2   q3   q4  | top cells            | jump"
    )
    for line in range(1, common.LINES + 1):
        p = line_profiles[line - 1]
        c = cells(p)
        quarters = [sum(c[k] for k, cell in enumerate(CELLS) if cell[1] == q) for q in (1, 2, 3, 4)]
        top = sorted(range(len(CELLS)), key=lambda k: -c[k])[:3]
        mark = "".join(
            flag for flag, on in (("S", line in special), ("B", line in blocks), ("P", line in PARAGRAPH_STARTS)) if on
        )
        sign = ",".join(s.text.replace("@", "").replace(";", "") for s in signs[line]) or "-"
        jump = f"{jumps[line]:.3f}" if line in jumps else "  -  "
        print(
            f"{line:>3}  {sign:<6}{mark:<5}{decomposable[line - 1]:>4} {free[line - 1]:>4} | "
            + " ".join(f"{p.get(('ring', r), 0):.2f}" for r in RINGS)
            + " | "
            + " " * 25
            + " ".join(f"{q:.2f}" for q in quarters)
            + " | "
            + " ".join(f"r{CELLS[k][0]}q{CELLS[k][1]}={c[k]:.2f}" for k in top)
            + f" | {jump}"
        )


def print_classes(assignment: str, jumps: dict) -> None:
    rng = random.Random(1124)
    all_jumps = list(jumps.values())
    blocks = common.block_starts(assignment) - {1}
    special = special_lines(assignment)
    classes = {
        "special-sign lines": special,
        "block boundaries": blocks,
        "paragraph boundaries": PARAGRAPH_STARTS,
        "special or block": special | blocks,
        "inside a block, no special, no paragraph": frozenset(jumps) - special - blocks - PARAGRAPH_STARTS,
    }
    print(f"mean jump over all {len(all_jumps)}: {statistics.mean(all_jumps):.3f}")
    for name, members in classes.items():
        chosen = [jumps[line] for line in sorted(members) if line in jumps]
        if not chosen:
            continue
        observed = statistics.mean(chosen)
        draws = [statistics.mean(rng.sample(all_jumps, len(chosen))) for _ in range(DRAWS)]
        larger = (1 + sum(d >= observed for d in draws)) / (DRAWS + 1)
        smaller = (1 + sum(d <= observed for d in draws)) / (DRAWS + 1)
        print(
            f"  {name:<42} n={len(chosen):>2} mean {observed:+.3f}  null {statistics.mean(draws):+.3f}  p(larger) {larger:.3f}  p(smaller) {smaller:.3f}"
        )


if __name__ == "__main__":
    main()
