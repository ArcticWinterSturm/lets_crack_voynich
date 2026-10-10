"""
Three small checks of guesses about the mark groups.

1. Groups as units of a text (a pair of marks is one letter, a digraph sign): how many different units stand in
   the loop, against windows of the same length of period texts (letters of running text).
2. One step along the row: the pairs whose two signs both stand on the row (r and s read as the one hook of row
   place 4) are measured by their distance round the row of 17. Counted: the pairs at the commonest distance.
   Null: the 17 signs of the row dealt anew among its places.
3. All three rings together: do they bring the signs in the order of the row (sum of the three rank
   correlations of first standings)? Null: every ring's signs shuffled with their repeats.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import signs
import random
import textlike
import wheel_pairs
from collections import Counter

DEALS = 20000
SEED = 20261010
HOOK = {"s": "r"}


def main() -> None:
    rng = random.Random(SEED)
    units_of_a_text(rng)
    one_step(rng)
    all_rings(rng)


def units_of_a_text(rng: random.Random) -> None:
    units = [" ".join(group) for group in signs.RING3_GROUPS + signs.RING1_GROUPS]
    different, commonest, _ = textlike.profile(units)
    print(f"== 1. groups as units: {len(units)} units, {different} different, commonest {commonest} times ==")
    print("   " + " | ".join(units))
    for group in ("latin", "italian", "enhg", "oldczech"):
        letters, _ = textlike.streams_of(group)
        seen = [textlike.profile(textlike.window(letters, len(units), rng)) for _ in range(4000)]
        print(f"   {group:9s} windows of {len(units)} letters: different on average {sum(d for d, _, _ in seen) / 4000:.1f}, at least {different} in {sum(d >= different for d, _, _ in seen) / 4000:.4f}")


def one_step(rng: random.Random) -> None:
    print()
    print("== 2. pairs as one step along the row ==")
    pairs = []
    for group in signs.RING3_GROUPS + signs.RING1_GROUPS:
        spread = [HOOK.get(part, part) for sign in group for part in (("a", "r") if sign == "ar" else (sign,))]
        for first, second in zip(spread, spread[1:]):
            pair = frozenset((first, second))
            if len(pair) == 2 and pair not in pairs and first in signs.PLACE and second in signs.PLACE:
                pairs.append(pair)

    observed = steps(pairs, signs.PLACE)
    print("   pairs with both signs on the row: " + ", ".join("-".join(sorted(pair, key=signs.PLACE.get)) + f" {distance(pair, signs.PLACE)}" for pair in pairs))
    print(f"   commonest distance stands {observed} times among {len(pairs)} pairs")
    dealt = []
    for _ in range(DEALS):
        places = list(range(1, 18))
        rng.shuffle(places)
        dealt.append(steps(pairs, dict(zip(signs.ROW, places))))

    print(f"   row dealt anew: mean {sum(dealt) / DEALS:.2f}, at least {observed} in {sum(d >= observed for d in dealt) / DEALS:.4f}")


def distance(pair: frozenset[str], place: dict[str, int]) -> int:
    first, second = (place[sign] for sign in pair)
    apart = abs(first - second)

    return min(apart, 17 - apart)


def steps(pairs: list[frozenset[str]], place: dict[str, int]) -> int:
    return max(Counter(distance(pair, place) for pair in pairs).values())


def all_rings(rng: random.Random) -> None:
    print()
    print("== 3. the three rings together against the order of the row ==")
    rows = [signs.RING4_SINGLES, signs.RING3, signs.RING1]
    observed = sum(wheel_pairs.spearman(wheel_pairs.first_standings(row)) for row in rows)
    dealt = []
    for _ in range(DEALS // 4):
        total = 0.0
        for row in rows:
            mixed = row[:]
            rng.shuffle(mixed)
            total += wheel_pairs.spearman(wheel_pairs.first_standings(mixed))

        dealt.append(total)

    print(f"   sum of the three rank correlations {observed:+.2f}; rings shuffled with their repeats: mean {sum(dealt) / len(dealt):+.2f}, at least as high in {sum(d >= observed for d in dealt) / len(dealt):.4f}")


if __name__ == "__main__":
    main()
