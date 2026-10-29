"""
Two gaps of the test of a wheel set by the page (state_groups.py, FAKTA I50; review of 7 Oct 2026).

1. The power was measured for a wheel of four settings only. "Side" has two groups, "kind of page" five,
   "quire" nine: does the test tell a planted wheel with that many settings from a grouping with no meaning?
2. The null of the manuscript was random groupings of the sheets into four. For groupings made of pages
   (page by two and four, side, kind of page) that is not the same null, a sheet holding four pages
   together. Here the named groupings of pages stand against random groupings of the pages with the same
   number of groups.

Measure   That of state_groups.py, the kind "seam in sheet": the difference from the same lines scrambled, in
          spreads of the scrambled.
Planted   A Latin text one letter per word in the lines of hands 2 and 3, the table another for every pair
          of group and last glyph; the group hidden as each of WHEELS; 0 and 25 % of null words; DRAWS draws.
          The true grouping against RANDOM random groupings of the same unit (page or sheet) into as many
          groups.
Text      The manuscript, hands 2 and 3, the forms of FORMS: the named groupings of pages against RANDOM
          random groupings of the pages into two, four and five groups.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_groups_power2.py > state_groups_power2_run.txt
"""

from __future__ import annotations

import numpy as np
import state_kinds
import state_groups
from table_cipher_bench import letters_of

DRAWS = 2
RANDOM = 16
WHEELS = (("side", "page"), ("kind of page", "page"), ("quire", "sheet"))
PAGE_GROUPINGS = ("page by two", "side", "page by four", "kind of page")
FORMS = ("as written", "cleaned", "standing words")


def main() -> None:
    rng = np.random.default_rng(47)
    latin = letters_of(state_kinds.PLAIN)
    lines = state_groups.text(state_kinds.FORMS[0][1], "23")
    print(f"the seam inside the group, z of the difference from the same lines scrambled; hands 23, {len(lines)} lines")
    for wheel, unit in WHEELS:
        truth = state_groups.groups(lines, wheel)
        size = len(set(truth))
        for nulls in state_kinds.NULL_SHARES:
            for draw in range(DRAWS):
                planted = state_kinds.planted(state_groups.labelled(lines, truth), latin, nulls, "sheet and seam", rng)
                true = seen(state_groups.relabelled(planted, truth), rng)
                others = sorted(seen(state_groups.relabelled(planted, dealt(lines, unit, size, rng)), rng) for _ in range(RANDOM))
                print(f"planted wheel by {wheel} ({size} settings), nulls {nulls}, draw {draw + 1}: the true grouping {true:+5.1f} | {RANDOM} random groupings of the {unit}s from {others[0]:+5.1f} to {others[-1]:+5.1f}, middle {others[RANDOM // 2]:+5.1f} | as high or higher: {sum(1 for other in others if other >= true)}", flush=True)

    for form, layers in state_kinds.FORMS:
        if form not in FORMS:
            continue

        lines = state_groups.text(layers, "23")
        print(f"\n##### manuscript, {form}")
        random = {}
        for name in PAGE_GROUPINGS:
            labels = state_groups.groups(lines, name)
            size = len(set(labels))
            if size not in random:
                random[size] = sorted(seen(state_groups.labelled(lines, dealt(lines, "page", size, rng)), rng) for _ in range(RANDOM))
            true = seen(state_groups.labelled(lines, labels), rng)
            others = random[size]
            print(f"  {name} ({size}): {true:+5.1f} | {RANDOM} random groupings of the pages into {size} from {others[0]:+5.1f} to {others[-1]:+5.1f}, middle {others[RANDOM // 2]:+5.1f} | as high or higher: {sum(1 for other in others if other >= true)}", flush=True)


def dealt(lines: list[state_groups.Placed], unit: str, size: int, rng: np.random.Generator) -> list[str]:
    units = list(dict.fromkeys(getattr(line, unit) for line in lines))
    groups = dict(zip(units, rng.permutation(len(units)) % size))
    return [str(groups[getattr(line, unit)]) for line in lines]


def seen(lines: list[state_kinds.Line], rng: np.random.Generator) -> float:
    pairs = state_kinds.Pairs.of(lines)
    true = pairs.told("seam in sheet", state_kinds.SHUFFLES, rng)[0]
    mixed = np.array([pairs.scrambled(rng).told("seam in sheet", state_kinds.REFERENCE_SHUFFLES, rng)[0] for _ in range(state_kinds.SCRAMBLES)])
    return float((true - mixed.mean()) / mixed.std(ddof=1))


if __name__ == "__main__":
    main()
