"""
The controls on the side of the leaf f66r for the candidates of the direction "frame and fill": the groups
of signs dealt anew among the fifteen words of the column (the groups stay whole), and what is counted
exactly where it can be.

K1  loosened to the leaf: the first sign is the first glyph and the last sign the last glyph (sh taken as s)
K2  the middle with the sign: x with ol, sh with al, y and o together with ar; with the two signs of the
    task that do not stand on a line of the word (the y under saly, the o alone under fary) and without them
K4  the kinds of the nine one-legged gallows of rings 1, 3 and 4 dealt anew among their nine places

Nothing here is a test; it says "the real leaf k, dealt ones usually so many".

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import olib
import random
from math import comb
from collections import Counter

DEALS = 400
SEED = 20261009
OWN_LINES = dict(olib.T1) | {"saly": ("sh",), "fary": ("y",)}


def main() -> None:
    rng = random.Random(SEED)
    words = [word for word, _ in olib.T1]
    groups = [signs for _, signs in olib.T1]

    real = framed(olib.T1)
    dealt = Counter()
    for _ in range(DEALS):
        rng.shuffle(groups)
        dealt[len(framed(list(zip(words, groups))))] += 1
    print(f"K1 on the leaf, first sign in front and last sign at the end (sh as s): {len(real)} of {len(words)} ({' '.join(real)}); groups dealt anew ({DEALS} deals): fits -> deals {dict(sorted(dealt.items()))}")
    print()

    for said, column in (("signs as the task gives them", olib.T1), ("without the y under saly and the o alone under fary", [(word, OWN_LINES[word]) for word in words])):
        print(f"K2, the middle with the sign, {said}:")
        for wanted, middle in ((("x",), "ol"), (("sh",), "al"), (("y", "o"), "ar")):
            having = [word for word, signs in column if all(sign in signs for sign in wanted)]
            hits = [word for word in having if middle in word]
            carrying = sum(1 for word in words if middle in word)
            chance = sum(comb(carrying, k) * comb(len(words) - carrying, len(having) - k) for k in range(len(hits), len(having) + 1) if k <= carrying) / comb(len(words), len(having))
            print(f"  {' and '.join(wanted):<8} with {middle}: {len(hits)} of {len(having)} ({' '.join(having)}); {middle} is in {carrying} of the {len(words)} words; so many or more when the groups are dealt anew: {chance:.1%} of the deals")
        print()

    places = ["first"] * 7 + ["second"] * 2
    for said, kinds in (("by the transliteration (seven f, two p)", ["f"] * 7 + ["p"] * 2), ("pchchy taken by its shape (eight f, one p)", ["f"] * 8 + ["p"])):
        ways = comb(9, kinds.count("p"))
        best = max_agreeing(places, kinds)
        print(f"K4, the kinds dealt among the nine places, {said}: {ways} ways; the most that can agree is {best[0]} of 9, reached by {best[1]} of them")


def framed(column: list[tuple[str, tuple[str, ...]]]) -> list[str]:
    return [word for word, signs in column if same(signs[0], olib.glyphs(word)[0]) and same(signs[-1], olib.glyphs(word)[-1])]


def same(sign: str, glyph: str) -> bool:
    return sign == glyph or (sign == "sh" and glyph == "s")


def max_agreeing(places: list[str], kinds: list[str]) -> tuple[int, int]:
    """
    Over every way of putting the p among the nine places: the largest number of gallows that agree with
    their half (f in the first, p in the second), and how many ways reach it.
    """
    from itertools import combinations

    counts = Counter()
    for chosen in combinations(range(len(places)), kinds.count("p")):
        counts[sum(1 for place, half in enumerate(places) if (place in chosen) == (half == "second"))] += 1
    top = max(counts)
    return top, counts[top]


if __name__ == "__main__":
    main()
