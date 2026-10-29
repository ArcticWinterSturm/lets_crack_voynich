"""
Counts behind the observations of the cracker 'uzivatel'. Each is a look, with the null named next to it.

1. Word counts of neighbouring lines inside a block and across a block boundary (project reading).
2. 'Own sign over the next sign' as a turn of the wheel in the count geometry: how close are the turns
   of the lines of one block (modulo a quarter)? Null: signs dealt anew among the lines; ring 4 dealt anew.
3. A period inside the line: likeness of words 1, 2, 3, 4 and 5 places apart against the words of the
   line shuffled.
4. The margin as a ring-like text: block words that end with the first sign of their group of signs.
5. Ring 4 cut by count: words of the last quarter that hold the sign standing in the same cell of the
   quarter before (two conventions for the start bar).

Run: python3 observations.py
"""

from __future__ import annotations

import random
from common import PACK, glyphs
from wheel import Wheel, PLACE
from likeness import plain

AS_INNER = {"air": "aiin", "p": "f", "195": "172"}
AS_OUTER = {"195": "172"}


def word_counts() -> None:
    lines = [(block["column_word"], len(line["words"])) for block in PACK["leaf_project"] for line in block["lines"] if line["words"]]
    inside = [abs(one[1] - other[1]) for one, other in zip(lines, lines[1:]) if one[0] == other[0]]
    across = [abs(one[1] - other[1]) for one, other in zip(lines, lines[1:]) if one[0] != other[0]]
    full_inside = [abs(one[1] - other[1]) for one, other in zip(lines, lines[1:]) if one[0] == other[0] and min(one[1], other[1]) >= 7]
    full_across = [abs(one[1] - other[1]) for one, other in zip(lines, lines[1:]) if one[0] != other[0] and min(one[1], other[1]) >= 7]
    print(f"1. neighbouring lines with the same number of words: inside a block {sum(value == 0 for value in inside)} of {len(inside)}, across a block boundary {sum(value == 0 for value in across)} of {len(across)}")
    print(f"   only lines of 7 words and more: inside {sum(value == 0 for value in full_inside)} of {len(full_inside)}, across {sum(value == 0 for value in full_across)} of {len(full_across)}; mean |difference| inside {sum(full_inside) / len(full_inside):.2f}, across {sum(full_across) / len(full_across):.2f}")


def turns_of(wheel: Wheel, blocks: list[list[str]]) -> list[tuple[str, float]]:
    """
    For every pair of neighbouring lines of a block: how far apart, in row cells modulo a quarter, are
    their turns 'own sign over the first ring-4 item reading the sign of the next line' (cyclic).
    """
    out = []
    for block in blocks:
        count = len(block)
        if count < 2:
            continue

        turns = []
        for at, sign in enumerate(block):
            upper = AS_OUTER.get(sign, sign)
            lower = AS_INNER.get(block[(at + 1) % count], block[(at + 1) % count])
            item = wheel.first("ring4", lower)
            turns.append(None if upper not in PLACE or item is None else (PLACE[upper] + 0.5 - (item + 1.5) * 68 / 36) % 17)
        for at in range(count if count > 2 else 1):
            one, other = turns[at], turns[(at + 1) % count]
            if one is None or other is None or (block[at] == block[(at + 1) % count]):
                continue

            apart = abs((one - other + 8.5) % 17 - 8.5)
            out.append((f"{block[at]} over {block[(at + 1) % count]} / {block[(at + 1) % count]} over {block[(at + 2) % count]}", apart))
    return out


def settings() -> None:
    wheel = Wheel()
    blocks = [[line["sign"] for line in block["lines"]] for block in PACK["leaf_project"]]
    words = [block["column_word"] for block in PACK["leaf_project"]]
    real = turns_of(wheel, blocks)
    print("2. turns of neighbouring lines of one block, count geometry, row cells apart modulo a quarter (a quarter is 17 cells, the largest distance 8.5):")
    at = 0
    for word, block in zip(words, blocks):
        mine = turns_of(wheel, [block])
        if mine:
            print(f"     {word:7s} " + "; ".join(f"{label}: {apart:.2f}" for label, apart in mine))
    close = sum(apart <= 1.0 for _, apart in real)
    rng = random.Random(8)
    flat = [sign for block in blocks for sign in block]
    draws = 5000
    beaten_b = beaten_c = 0
    for _ in range(draws):
        mixed = flat[:]
        rng.shuffle(mixed)
        dealt, start = [], 0
        for block in blocks:
            dealt.append(mixed[start:start + len(block)])
            start += len(block)
        beaten_b += sum(apart <= 1.0 for _, apart in turns_of(wheel, dealt)) >= close
        beaten_c += sum(apart <= 1.0 for _, apart in turns_of(wheel.dealt(rng, ("ring4",)), blocks)) >= close
    print(f"   pairs within one row cell: {close} of {len(real)}; signs dealt anew: share {beaten_b / draws:.3f}; ring 4 dealt anew: share {beaten_c / draws:.3f}")


def period() -> None:
    lines = [line["words"] for block in PACK["leaf_project"] for line in block["lines"] if len(line["words"]) >= 7]
    rng = random.Random(3)
    print(f"3. likeness of words some places apart inside a line, {len(lines)} lines of 7 words and more:")
    for lag in range(1, 6):
        real = sum(plain(words[at], words[at + lag]) for words in lines for at in range(len(words) - lag))
        count = sum(len(words) - lag for words in lines)
        draws = 2000
        beaten = 0
        mean = 0.0
        for _ in range(draws):
            total = 0.0
            for words in lines:
                mixed = words[:]
                rng.shuffle(mixed)
                total += sum(plain(mixed[at], mixed[at + lag]) for at in range(len(mixed) - lag))
            beaten += total >= real - 1e-9
            mean += total / draws
        print(f"     {lag} apart: mean likeness {real / count:.3f}, shuffled {mean / count:.3f}, share at least as high {beaten / draws:.3f}")


def margin() -> None:
    blocks = [(block["column_word"], [line["sign"] for line in block["lines"]]) for block in PACK["leaf_project"]]
    hits = [(word, signs[0]) for word, signs in blocks if glyphs(word)[-1] == signs[0]]
    rng = random.Random(4)
    firsts = [signs[0] for _, signs in blocks]
    draws = 20000
    beaten = 0
    for _ in range(draws):
        rng.shuffle(firsts)
        beaten += sum(glyphs(word)[-1] == sign for (word, _), sign in zip(blocks, firsts)) >= len(hits)
    print(f"4. block words that end with the first sign of their own group: {len(hits)} of {len(blocks)} ({', '.join(word + ' ' + sign for word, sign in hits)}); groups dealt anew among the words: share {beaten / draws:.3f}")
    print("   the margin read as one text: " + " ".join(f"{word} [{' '.join(signs)}]" for word, signs in blocks))


def ring4_cells() -> None:
    texts = [item["text"] for item in PACK["ring4"]]
    kinds = [item["kind"] for item in PACK["ring4"]]
    rng = random.Random(9)
    for label, cells in (("no cell for the start bar (quarters 9/9/9/8)", texts + ["-"]), ("the start bar a cell (quarters 8+bar/9/9/9)", ["|"] + texts)):
        quarters = [cells[at * 9:(at + 1) * 9] for at in range(4)]

        def held(third: list[str], fourth: list[str]) -> int:
            return sum(len(glyphs(word)) >= 3 and sign not in ("-", "|") and "".join(glyphs(sign)) in word and word != sign for sign, word in zip(third, fourth))

        real = held(quarters[2], quarters[3])
        draws = 20000
        beaten = 0
        for _ in range(draws):
            third = quarters[2][:]
            rng.shuffle(third)
            beaten += held(third, quarters[3]) >= real
        print(f"5. ring 4, {label}:")
        for quarter in quarters:
            print("     " + " ".join(f"{cell:8s}" for cell in quarter))
        print(f"   words of the last quarter that hold the sign of the same cell of the third quarter: {real}; the signs of the third quarter dealt anew among its cells: share {beaten / draws:.3f}")


if __name__ == "__main__":
    word_counts()
    settings()
    period()
    margin()
    ring4_cells()
