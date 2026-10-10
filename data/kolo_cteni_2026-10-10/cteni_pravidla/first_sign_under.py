"""
Check of one look: at the turn of block rary the f/p cells of the row stand over d and aiin of ring 4,
the two signs that follow p in pdaiin. As a procedure: the first sign of a word is found in the row, and
the rest of the word should be what stands under its four copies. For every word of the twelve lines with
a measured block turn: how many of its other signs stand under a copy of its first sign. The sum at the
block turns against the same sum with every block set to each of 720 turns.

Usage (from data/): first_sign_under.py <folder of this script>
"""

import sys

sys.path.insert(0, sys.argv[1])
import wheel


def under(sign: str, turn: float) -> set[str]:
    cells = [c for c in wheel.ROW if c["sign"] == sign or (sign == "f" and c["sign"] == "p")]
    return {item["text"] for item in (wheel.ring4_under(c, turn) for c in cells) if item}


def hits(words: list[str], turn: float, show: bool = False) -> tuple[int, int]:
    got = total = 0
    for word in words:
        cut = [s for s, _ in wheel.signs(word) if s]
        if len(cut) < 2:
            continue
        have = under(cut[0], turn)
        if not have:
            continue
        n = sum(s in have for s in cut[1:])
        got += n
        total += len(cut) - 1
        if show and n:
            print(f"      {word}: under {cut[0]} stand {sorted(have)}; of {cut[1:]} it has {n}")
    return got, total


blocks = {}
for column, sign, locus, words in wheel.leaf_lines():
    if column in wheel.BLOCK_TURN:
        blocks.setdefault(column, []).extend(words)
real = 0
for column, words in blocks.items():
    got, total = hits(words, wheel.BLOCK_TURN[column])
    real += got
    print(f"  {column} at {wheel.BLOCK_TURN[column]}: {got} of {total} signs")
    hits(words, wheel.BLOCK_TURN[column], show=column == "rary")
sums = []
for step in range(720):
    sums.append(sum(hits(words, step / 2)[0] for words in blocks.values()))
print(f"all blocks at their own turn: {real}; every block at one common turn: mean {sum(sums) / len(sums):.1f}, max {max(sums)}, share of turns with as many: {sum(s >= real for s in sums) / len(sums):.3f}")
for column, words in blocks.items():
    own = hits(words, wheel.BLOCK_TURN[column])[0]
    others = [hits(words, step / 2)[0] for step in range(720)]
    print(f"  {column}: own turn {own}; other turns mean {sum(others) / 720:.1f}; as many in {sum(o >= own for o in others) / 720:.3f}")
