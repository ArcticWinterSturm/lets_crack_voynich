"""
Does the test of state_groups.py tell the true grouping of a planted wheel from a grouping with no meaning?

The control missing from FAKTA I50. There the planted wheel was measured with its true grouping and with the
eight named groupings, and the manuscript with the named groupings and with RANDOM random ones. The claim
"no grouping of the manuscript stands out of the random ones" says something only if the true grouping of a
planted wheel does stand out of random groupings of the same planted text. That was not measured.

Measure   That of state_groups.py, the kind "seam in sheet": what the last glyph of the word before tells of
          the next word once the word is known, inside the strata made of the group and the word, as the
          difference from the same lines scrambled, in spreads of the scrambled.
Planted   A Latin text one letter per word in the lines of hands 2 and 3, the table another for every pair of
          group and last glyph; the group hidden as "page by four" and as a random grouping of the sheets
          into four; 0 and 25 % of null words; DRAWS draws of each.
Compared  The true grouping against RANDOM random groupings of the sheets into four on the same planted text:
          the place of the true one among them.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_groups_power.py > state_groups_power_run.txt
"""

from __future__ import annotations

import numpy as np
import state_kinds
import state_groups
from table_cipher_bench import letters_of

DRAWS = 3
RANDOM = 16
SHUFFLES = 200
HIDDEN = ("page by four", "random")


def main() -> None:
    rng = np.random.default_rng(29)
    latin = letters_of(state_kinds.PLAIN)
    lines = state_groups.text(state_kinds.FORMS[0][1], "23")
    print(f"the seam inside the group, z of the difference from the same lines scrambled; planted in the lines of hands 23: {len(lines)} lines")
    for hidden in HIDDEN:
        for nulls in state_kinds.NULL_SHARES:
            for draw in range(DRAWS):
                truth = state_groups.random_groups(lines, rng) if hidden == "random" else state_groups.groups(lines, hidden)
                planted = state_kinds.planted(state_groups.labelled(lines, truth), latin, nulls, "sheet and seam", rng)
                true = seen(state_groups.relabelled(planted, truth), rng)
                others = sorted(seen(state_groups.relabelled(planted, state_groups.random_groups(lines, rng)), rng) for _ in range(RANDOM))
                above = sum(1 for other in others if other >= true)
                print(f"hidden {hidden}, nulls {nulls}, draw {draw + 1}: the true grouping {true:+5.1f} | {RANDOM} random groupings from {others[0]:+5.1f} to {others[-1]:+5.1f}, middle {others[RANDOM // 2]:+5.1f} | as high or higher than the true one: {above}", flush=True)


def seen(lines: list[state_kinds.Line], rng: np.random.Generator) -> float:
    pairs = state_kinds.Pairs.of(lines)
    true = pairs.told("seam in sheet", SHUFFLES, rng)[0]
    mixed = np.array([pairs.scrambled(rng).told("seam in sheet", state_kinds.REFERENCE_SHUFFLES, rng)[0] for _ in range(state_kinds.SCRAMBLES)])
    return float((true - mixed.mean()) / mixed.std(ddof=1))


if __name__ == "__main__":
    main()
