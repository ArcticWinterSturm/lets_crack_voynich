"""
The mark groups under a set that was not picked on the wheel.

For two neighbouring signs inside a word the text itself gives the set o a y (control.py: in every form of
the corpus it is the best set of three, and 95 to 98 % of such pairs hold exactly one of them). Read with
that set: the fifteen groups, and the twelve that hold no v (v is not written in the text). Beside them, in
all six forms of the corpus, hand 1 and whole book: samples of twelve pairs of neighbouring signs inside a
word and of twelve joins across a word boundary (signs of the marks' inventory, t as k, p as f), share of
samples with eleven or more pairs holding exactly one of o a y. The same for the proposal's set o r s with
ten or more, which is what the twelve groups give under it.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import sys
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import corpus
from marks import HUB
from marks import PACK
from marks import counted
from marks import VOWEL_LIKE
from marks import dealt_share
from marks import exactly_one
from marks import mark_groups
from metrics import STACKS
from control import text_pairs

DEALS = 20000
SAMPLES = 5000


def main() -> None:
    rng = random.Random(4)
    groups = counted(mark_groups(PACK["ring1"])) + counted(mark_groups(PACK["ring3"]))
    without_v = [g for g in groups if "v" not in g]
    for name, part in (("fifteen groups", groups), ("twelve groups without v", without_v)):
        for label, signs in (("o a y", VOWEL_LIKE), ("o r s", HUB)):
            print(f"{name}, {label}: exactly one in {exactly_one(part, signs)} of {len(part)}; dealt anew as many in {dealt_share(part, signs, DEALS, rng):.4f}, with no sign twice in a group {dealt_share(part, signs, DEALS, rng, distinct=True):.4f}")

    vowel = exactly_one(without_v, VOWEL_LIKE)
    hub = exactly_one(without_v, HUB)
    print(f"\nsamples of {len(without_v)} pairs of the text: share with {vowel} or more under o a y | with {hub} or more under o r s")
    for form, layers in STACKS.items():
        for hands, hand in (("1", "hand 1"), (None, "whole book")):
            inside, joins = text_pairs(corpus.lines(layers, kind="P", hands=hands))
            for kind, pool in (("inside a word", inside), ("across a word boundary", joins)):
                as_vowel = as_hub = 0
                for _ in range(SAMPLES):
                    sample = rng.choices(pool, k=len(without_v))
                    as_vowel += exactly_one(sample, VOWEL_LIKE) >= vowel
                    as_hub += exactly_one(sample, HUB) >= hub

                print(f"  {form:9s} {hand:10s} {kind:22s} | {as_vowel / SAMPLES:.3f} | {as_hub / SAMPLES:.3f}")


if __name__ == "__main__":
    main()
