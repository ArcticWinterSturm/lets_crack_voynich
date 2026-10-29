"""
Counts behind the observations of the cracker 'baleni'; none of them is a test.

1. Words of f66r built like cholpchd (the first sign that stands on ring4 is o, the last sign is d)
   and words that hold o and later d anywhere; all words that end in d, with their places.
2. The same sign after the run of e in the same column of two lines of a block, on all twelve blocks,
   against the column shuffle.
3. Column pairs whose two groups are anagrams or exchange o and y both ways (okyd / ykol).
4. The signs before the lines: which stand on the row, which on ring4.

Words are those of the project's reading of all 32 lines; blocks and columns as in heldout.py.

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> > observations_run.txt
"""

from __future__ import annotations

import numpy as np
import packing

DRAWS = 20000
SEED = 1


def main() -> None:
    words_like_cholpchd()
    same_sign_after_e()
    exchanged_groups()
    signs_of_lines()


def words_like_cholpchd() -> None:
    member = packing.members("R4", 0)
    words = [packing.glyphs(word) for block in packing.PACK["leaf_project"] for line in block["lines"] for word in line["words"]]
    alike = [word for word in words if packing.carried(word, "first_in", member) == "o" and packing.carried(word, "last", member) == "d"]
    holding = sum(holds_in_order(word, ("o", "d")) for word in words)
    print(f"1. words of f66r in the project reading: {len(words)}")
    print(f"   first sign that stands on ring4 is o and last sign is d (as cholpchd): {len(alike)} of {len(words)} = {len(alike) / len(words):.3f}: {' '.join(''.join(word) for word in alike)}")
    print(f"   hold o and later d anywhere: {holding} of {len(words)} = {holding / len(words):.3f}")
    print("   words that end in d (block, sign, locus, word number / words of the line):")
    ending = 0
    for block in packing.PACK["leaf_project"]:
        for line in block["lines"]:
            for at, word in enumerate(line["words"], start=1):
                if packing.glyphs(word)[-1] != "d":
                    continue

                ending += 1
                print(f"      {block['column_word']:7s} {line['sign']:4s} {line['locus']:8s} {at}/{len(line['words'])}  {word}")

    print(f"   {ending} of {len(words)} words end in d; items that end in d on ring3: {ending_in_d('ring3')}, on ring1: {ending_in_d('ring1')}")


def holds_in_order(word: tuple[str, ...], signs: tuple[str, ...]) -> bool:
    rest = iter(word)
    return all(sign in rest for sign in signs)


def ending_in_d(ring: str) -> list[str]:
    return [item["text"] for item in packing.PACK[ring] if packing.glyphs(item["text"])[-1] == "d"]


def same_sign_after_e() -> None:
    blocks = all_blocks()
    variant = (("ZERO",), "after_e", 0, 0)
    drawn = packing.shuffled_scores(blocks, packing.REAL, DRAWS, np.random.default_rng(SEED), {variant})[variant]
    pairs = sum(min(len(one.units), len(two.units)) for block in blocks for at, one in enumerate(block.lines) for two in block.lines[at + 1 :])
    print(f"\n2. same sign after the run of e in the same column of two lines of a block, all twelve blocks: {int(drawn[0])} of {pairs} column pairs; shuffle mean {drawn[1:].mean():.2f}; share {packing.share(drawn[0], drawn[1:]):.4f} (one look, not corrected)")


def all_blocks() -> list[packing.Block]:
    return packing.transcript_blocks(packing.DESIGN) + packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()


def exchanged_groups() -> None:
    same_length = 0
    exchanged = []
    for block in all_blocks():
        for at, one in enumerate(block.lines):
            for two in block.lines[at + 1 :]:
                for first, second in zip(one.units, two.units):
                    if len(first) != len(second) or first == second:
                        continue

                    same_length += 1
                    changes = {(here, there) for here, there in zip(first, second) if here != there}
                    if sorted(first) == sorted(second) or {("o", "y"), ("y", "o")} <= changes:
                        exchanged.append((block.name, "".join(first), "".join(second)))

    print(f"\n3. column pairs of different groups with the same number of glyphs: {same_length}; of them anagrams or pairs with o and y exchanged both ways: {exchanged}")


def signs_of_lines() -> None:
    signs = [line["sign"] for block in packing.PACK["leaf_project"] for line in block["lines"]]
    row = set(packing.REAL.row) | {"p"}
    ring4 = set(packing.REAL.ring4) | {"p"}
    off_row = [sign for sign in signs if packing.sign_token(sign) not in row]
    off_ring4 = [sign for sign in signs if packing.sign_token(sign) not in ring4]
    off_both = [sign for sign in signs if packing.sign_token(sign) not in row | ring4]
    print(f"\n4. signs before the lines (project reading, {len(signs)} signs, two of them without a line): {signs}")
    print(f"   not on the row: {len(off_row)} {off_row}; not on ring4 (air read as ar): {len(off_ring4)} {off_ring4}; on neither: {len(off_both)} {off_both}")


if __name__ == "__main__":
    main()
