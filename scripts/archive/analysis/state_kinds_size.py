"""
How much text would the test of both wheels at once need? (follows state_kinds.py, FAKTA I42)

A table that changes with the sheet and with the last glyph of the word before is seen inside the sheet by
only +2.2 to +3.7 spreads in the lines of hands 2 and 3, and the manuscript gives +0.1 to +2.1: undecided,
because nineteen sheets times five states times the word are too many cells for 18 thousand words. Is the
manuscript short by a little or by an order of magnitude?

Measure   That of state_kinds.py, the kinds "seam in sheet" and "seam": the difference from the same lines
          scrambled, in spreads of the scrambled.
Planted   A Latin text one letter per word, the table another for every pair of sheet and last glyph, in the
          lines of hands 2 and 3 taken SIZES times over (the same lines and sheets, new text in them); 0 and
          25 % of null words; DRAWS draws. And the same with the pages in four groups in the place of the
          nineteen sheets ("page by four"), the wheel of four settings of FAKTA I50.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_kinds_size.py > state_kinds_size_run.txt
"""

from __future__ import annotations

import numpy as np
import state_kinds
import state_groups
from table_cipher_bench import letters_of

SIZES = (1, 2, 4, 8)
DRAWS = 2
KINDS = ("seam in sheet", "seam")
WHEELS = ("sheet", "page by four")


def main() -> None:
    rng = np.random.default_rng(37)
    latin = letters_of(state_kinds.PLAIN)
    lines = state_groups.text(state_kinds.FORMS[0][1], "23")
    words = sum(len(line.words) for line in lines)
    print(f"a table by the wheel and the last glyph planted in the lines of hands 23 ({len(lines)} lines, {words} words) taken several times over: z of the difference from the same lines scrambled")
    for wheel in WHEELS:
        labels = state_groups.groups(lines, wheel)
        for nulls in state_kinds.NULL_SHARES:
            for size in SIZES:
                found = {kind: [] for kind in KINDS}
                for _ in range(DRAWS):
                    planted = state_kinds.planted(state_groups.labelled(lines, labels) * size, latin * size, nulls, "sheet and seam", rng)
                    pairs = state_kinds.Pairs.of(planted)
                    for kind in KINDS:
                        found[kind].append(seen(pairs, kind, rng))
                print(f"wheel by {wheel} ({len(set(labels))} settings), nulls {nulls}, {size} times the text ({size * words} words): " + "; ".join(f"{kind} " + " ".join(f"{value:+5.1f}" for value in values) for kind, values in found.items()), flush=True)


def seen(pairs: state_kinds.Pairs, kind: str, rng: np.random.Generator) -> float:
    true = pairs.told(kind, state_kinds.SHUFFLES, rng)[0]
    mixed = np.array([pairs.scrambled(rng).told(kind, state_kinds.REFERENCE_SHUFFLES, rng)[0] for _ in range(state_kinds.SCRAMBLES)])
    return float((true - mixed.mean()) / mixed.std(ddof=1))


if __name__ == "__main__":
    main()
