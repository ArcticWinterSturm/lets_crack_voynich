"""
Leaf f66r, the column of words and the signs standing next to each word, read as the seam: a sign is the END of
what stands already, the column word is what follows such an end.

For every pair (sign of the block, column word): how many times more often than by the shares of both the FIRST
GLYPH of the column word follows a word ending in the sign, across a word boundary inside a line of the text
(lift). And the model way: does the column word carry the commonest START after that end before the first glyph of
its rest. Signs that are no end of words in the text (x, c, 169, 172, 195) are left out; air is taken as r, f as p,
sh as ch, t as k (the merging of the model). Blocks as the project has them (and RemoteFox's first six).
Dealt anew: the signs shuffled among the blocks, block sizes kept, DEALS times: strong seams minus weak ones.

Run: python3 column_seam.py
"""

from __future__ import annotations

import random
from collections import Counter

import seamlib as s

OFTEN, SELDOM = 1.5, 0.67
DEALS = 20000
SEED = 20261010
PROJECT = [("rary", ["y", "o"]), ("sals", ["s", "sh"]), ("qor", ["y", "d", "o"]), ("dary", ["f", "169"]), ("ykeol", ["x", "air", "d"]), ("saly", ["sh", "y"]), ("salf", ["f", "f"]), ("fary", ["y", "o"]), ("qotesy", ["d", "s", "f"]), ("ykaly", ["c", "172"]), ("doly", ["x", "t"]), ("saiin", ["o", "195", "l"]), ("qokal", ["r", "t"]), ("qolsa", ["o", "x", "p"]), ("raral", ["d"])]
REMOTEFOX = [("rary", ["y", "o"]), ("sals", ["s", "sh"]), ("qor", ["y", "d", "o"]), ("dary", ["f", "169"]), ("ykeol", ["x", "air"]), ("saly", ["d", "sh"]), ("salf", ["y", "f"]), ("fary", ["f", "y", "o"]), ("qotesy", ["d", "s", "f"]), ("ykaly", ["c", "172"]), ("doly", ["x", "t"]), ("saiin", ["o", "195", "l"]), ("qokal", ["r", "t"]), ("qolsa", ["o", "x"]), ("raral", ["p", "d"])]
AS_END = {"y": "y", "o": "o", "s": "s", "sh": "ch", "d": "d", "f": "p", "p": "p", "l": "l", "r": "r", "t": "k", "air": "r"}


def main() -> None:
    lines = s.text_lines()
    for hands in ("123", "5", "1235"):
        starts = s.starts_table(lines, hands)
        pairs = Counter()
        for before, word, _, _ in s.seam_pairs(lines, hands):
            pairs[before[-1], word[0]] += 1
        total = sum(pairs.values())
        ends, firsts = Counter(), Counter()
        for (end, first), times in pairs.items():
            ends[end] += times
            firsts[first] += times

        def lift(end: str, first: str):
            if ends[end] < 20 or firsts[first] < 20:
                return None
            return pairs[end, first] * total / (ends[end] * firsts[first])

        def score(blocks) -> tuple[int, int, int, list[str]]:
            often = seldom = judged = 0
            shown = []
            for word, signs in blocks:
                first = s.glyphs(word)[0]
                for sign in signs:
                    end = AS_END.get(sign)
                    if end is None:
                        continue
                    value = lift(end, first)
                    if value is None:
                        continue
                    judged += 1
                    often += value >= OFTEN
                    seldom += value <= SELDOM
                    shown.append(f"{sign}>{word} {value:.2f}x")
            return often, seldom, judged, shown

        print(f"\n########## text of hands {hands}: {total} pairs")
        for name, blocks in (("project blocks", PROJECT), ("RemoteFox's blocks", REMOTEFOX)):
            real = score(blocks)
            rng = random.Random(SEED)
            signs = [sign for _, block in blocks for sign in block]
            sizes = [len(block) for _, block in blocks]
            better = 0
            mean = 0.0
            for _ in range(DEALS):
                rng.shuffle(signs)
                dealt, place = [], 0
                for (word, _), size in zip(blocks, sizes):
                    dealt.append((word, signs[place : place + size]))
                    place += size
                got = score(dealt)
                mean += got[0] - got[1]
                better += got[0] - got[1] >= real[0] - real[1]
            print(f"  {name}: first glyph of the column word after the sign as an end: strong {real[0]}, weak {real[1]} of {real[2]} judged (difference {real[0] - real[1]:+d}); signs dealt anew: {mean / DEALS:+.2f} on average, at least the real difference in {better} of {DEALS}")
            print("     " + "  ".join(real[3]))
            fits = judged = 0
            shown = []
            for word, block in blocks:
                for sign in block:
                    end = AS_END.get(sign)
                    if end is None:
                        continue
                    ok, share, best, pairs_here = s.fits(starts, end, s.glyphs(word))
                    if ok is None:
                        continue
                    judged += 1
                    fits += ok
                    shown.append(f"{sign}>{word} {'ANO' if ok else 'ne'} {share:.0%} (top {best}, {pairs_here})")
            print(f"     the model way (commonest start in that place): {fits} of {judged}: " + "  ".join(shown))


if __name__ == "__main__":
    main()
