"""
Can the signs under the rays carry a language when a second part of the edit names the quarter of the wheel?

Question  family Q of spoj_more.py: a word is the sign on the ray of its anchor, the ring and the quarter named by
          two parts of its edit, and a letter is a function of the sign. Is the entropy of those signs at least
          the entropy of the letters of Latin (ring_entropy_run.txt: 3.845 bits)?
Measure   per stretch and axis the entropy (bits per word) of the classes (place, value, value) and the highest
          entropy of the signs over the 24 x 24 pairs of tables. An axis is run only under a rule of the anchor
          whose every pair of parts reaches the letters of Latin in both hands; a variant of the anchor (spoj_more,
          Variant) only when it does so on its one axis.
Null      none: a bound, not a test.
Control   none.
Merged    what spoj_common says.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/ring_entropy_quarter.py > results/2026-12-07_anchor_over_words/ring_entropy_quarter_run.txt
"""

from __future__ import annotations

import spoj_text
import spoj_more as more
import spoj_common as spoj
from box import sources
from box.battery import stem_runs

LATIN_BITS = 3.845
STRETCHES = (("hand 2", 12), ("hand 3", 12))


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    print(f"letters of Latin: {LATIN_BITS} bits\n")
    print(
        "stretch | axis | bits of the classes (place, value, value) | highest bits of the signs over 576 | reaches Latin"
    )
    parts = list(spoj.RING_VALUES)
    for unit, pages in STRETCHES:
        text = spoj_text.manuscript(unit, pages)
        for rule in stem_runs.RULES:
            for part in parts:
                for quarter in parts:
                    if part == quarter:
                        continue

                    axis = more.Axis("Q", rule, part=part, quarter=quarter)
                    classes, highest = more.sign_bits(text, axis)
                    print(f"{text.name} | {axis} | {classes:.3f} | {highest:.3f} | {highest >= LATIN_BITS}")
        for variant in more.VARIANTS:
            axis = more.Axis("Q", "tall", part="prefix", quarter="e", variant=variant)
            classes, highest = more.sign_bits(more.varied(text, variant), axis)
            print(f"{text.name} | {axis} | {classes:.3f} | {highest:.3f} | {highest >= LATIN_BITS}")


if __name__ == "__main__":
    main()
