"""
Does the test of state_line_cycle.py tell the true cycle of a planted schedule from a numbering with no meaning?

The control missing from FAKTA I51 (review of 7 Oct 2026). There the planted cycle was measured with its true
length and with other lengths, one draw each, and the manuscript with the lengths and with random numberings.
"The manuscript does not stand out of random numberings" says something only if the true numbering of a
planted cycle does stand out of random numberings of the same planted text; and the draws differ.

Measure   That of state_line_cycle.py: the place of the line in the cycle as the state (kind "sheet") and the
          seam inside the cycle (kind "seam in sheet"), as the difference from the same lines scrambled, in
          spreads of the scrambled.
Planted   A Latin text one letter per word in the lines of hands 2 and 3, the table another for every place of
          a cycle of six lines, alone and together with the last glyph of the word before; 0 and 25 % of null
          words; DRAWS draws of each.
Compared  The true numbering against RANDOM random numberings of the lines of every page (cycle of six) on
          the same planted text: the place of the true one among them.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_line_cycle_power.py > state_line_cycle_power_run.txt
"""

from __future__ import annotations

import numpy as np
import state_kinds
import state_line_cycle
from table_cipher_bench import letters_of

DRAWS = 3
RANDOM = 16
LENGTH = 6
KINDS = ("sheet", "seam in sheet")
HIDDEN = ("sheet", "sheet and seam")


def main() -> None:
    rng = np.random.default_rng(43)
    latin = letters_of(state_kinds.PLAIN)
    lines = state_line_cycle.text(state_kinds.FORMS[0][1], "23")
    truth = state_line_cycle.cycle(lines, LENGTH)
    print(f"a schedule of {LENGTH} lines planted in the lines of hands 23 ({len(lines)} lines): z of the difference from the same lines scrambled, the true numbering against {RANDOM} random numberings")
    for hidden in HIDDEN:
        for nulls in state_kinds.NULL_SHARES:
            for draw in range(DRAWS):
                planted = state_kinds.planted(state_line_cycle.labelled(lines, truth), latin, nulls, hidden, rng)
                true = seen(state_line_cycle.relabelled(planted, truth), rng)
                others = [seen(state_line_cycle.relabelled(planted, state_line_cycle.random_cycle(lines, LENGTH, rng)), rng) for _ in range(RANDOM)]
                parts = []
                for kind in KINDS:
                    dealt = sorted(other[kind] for other in others)
                    parts.append(f"{kind}: the true numbering {true[kind]:+5.1f}, random from {dealt[0]:+5.1f} to {dealt[-1]:+5.1f}, middle {dealt[RANDOM // 2]:+5.1f}, as high or higher {sum(1 for value in dealt if value >= true[kind])}")
                print(f"table by the cycle{' and the seam' if hidden != 'sheet' else ''}, nulls {nulls}, draw {draw + 1} | " + " | ".join(parts), flush=True)


def seen(lines: list[state_kinds.Line], rng: np.random.Generator) -> dict[str, float]:
    pairs = state_kinds.Pairs.of(lines)
    mixed = [pairs.scrambled(rng) for _ in range(state_kinds.SCRAMBLES)]
    out = {}
    for kind in KINDS:
        true = pairs.told(kind, state_kinds.SHUFFLES, rng)[0]
        dealt = np.array([other.told(kind, state_kinds.REFERENCE_SHUFFLES, rng)[0] for other in mixed])
        out[kind] = float((true - dealt.mean()) / dealt.std(ddof=1))
    return out


if __name__ == "__main__":
    main()
