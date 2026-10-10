"""
The frozen variant on the two parts of the held-out text apart: the blocks of the transcript of RemoteFox (sals,
dary, ykeol, saly; his columns) and the blocks that only the project reading holds (salf, qotesy, ykaly, saiin,
qokal, qolsa; words paired from the left). Design blocks kept as known text in both.
Shown: the frozen SA:front0:D1, the variant named beforehand SA:back:D1, and the two with a free shift (D0), which
is the only form that can count blocks whose signs are not on the wheel (s, sh, air).

Run: python3 split_heldout.py (through the project environment, needs numpy)
"""

from __future__ import annotations

import random
import kusy_engine as ke
import run_pipeline as rp

NAMES = ("SA:front0:D1", "SA:back:D1", "SA:front0:D0", "SA:back:D0")
DRAWS = 20000


def main() -> None:
    wheel = ke.Wheel()
    leaf = ke.real_leaf()
    transcript = {"sals", "dary", "ykeol", "saly"}
    parts = {
        "held-out blocks of the transcript (sals, dary, ykeol, saly)": [block for block in leaf if block[1] or block[0] in transcript],
        "held-out blocks of the project reading only": [block for block in leaf if block[1] or block[0] not in transcript],
    }
    for title, part in parts.items():
        pairs = ke.pairs_of(part)
        print(f"\n{title}: {sum(not row[0] for row in pairs)} columns of pairs of lines; under D1 usable {sum(1 for row in pairs if not row[0] and wheel.shift('D1', row[2], row[3]) is not None)}")
        for name in NAMES:
            result = rp.frozen(part, wheel, random.Random(12), name, DRAWS, quiet=True)
            told = "  ".join(f"null ({kind}) mean {result[kind + ' mean']:.2f} share {result[kind]:.4f}" for kind in "abc" if result[kind] is not None)
            print(f"   {name:<14} score {result['score']:>3}   {told}")


if __name__ == "__main__":
    main()
