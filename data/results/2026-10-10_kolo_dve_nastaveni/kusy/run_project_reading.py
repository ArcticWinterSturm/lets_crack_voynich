"""
The second reading of the leaf: every block as the project reads it (block ykeol with three lines x, air, d; block
saly with lines sh, y, the second being f66r.63; word breaks of the project; words paired from the left). The same
design step, the frozen variant SA:front0:D1 and the table of all variants as in run_pipeline.py.

Run: python3 run_project_reading.py (through the project environment, needs numpy)
"""

from __future__ import annotations

import random
import dataclasses
import kusy_common as kc
import kusy_engine as ke
import run_pipeline as rp

FROZEN = "SA:front0:D1"


def main() -> None:
    blocks = [dataclasses.replace(block, source="transcript" if block.word in kc.DESIGN else "project") for block in kc.project_blocks(all_blocks=True)]
    leaf = ke.leaf_of(blocks)
    wheel = ke.Wheel()
    rng = random.Random(81)
    print("PROJECT READING of the whole leaf; design blocks rary and qor")
    rp.describe(leaf, wheel)
    chosen, _ = rp.design(leaf, wheel, rng)
    print(f"\n(the design step on this reading would choose {chosen}; the frozen variant stays {FROZEN})")
    rp.frozen(leaf, wheel, rng, FROZEN)
    if chosen != FROZEN:
        rp.frozen(leaf, wheel, rng, chosen)
    rp.heldout(leaf, wheel, rng)


if __name__ == "__main__":
    main()
