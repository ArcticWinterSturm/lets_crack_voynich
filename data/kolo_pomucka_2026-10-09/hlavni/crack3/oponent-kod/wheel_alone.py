"""
Point 5 of the opponent, taken apart: what of trial 7 is a property of the wheel by itself (how many single
signs stand under 171) and what joins the wheel to the leaf (which signs they are).

Crowd     How many single signs of rings 1, 3 and 4 stand under the four cells of 171, against the same four
          cells carried round the wheel and against rings 1, 3 and 4 turned at random; the same for the strict
          meaning of under (the four rays through the middles of the cells).
Which     The leaf as it is and the same places under 171 as drawn, but the texts of the single signs of the
          wheel dealt again among their places: how many of the letters of the column stand under 171, whether
          y, o, s and sh all do, how many words and pairs the rule counts.
Given     Rings turned at random, only the settings where as many places stand under the cells as on the wheel
          as drawn: the words of the rule there.
Best      The signs of the leaf dealt again among its lines, and the best of all seventeen kinds of signs of
          the row taken each time (the place was found by looking at all of them).

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/wheel_alone.py
"""

from __future__ import annotations

import kolo
import places
import random
from collections import Counter

NUMBER = "171"
STEP = 0.25
TURNS = 4000
DEALS = 1000
SEED = 6171
CORE = ("y", "o", "s", "sh")


def main() -> None:
    wheel = kolo.drawn_wheel()
    signs = kolo.single_signs(wheel)
    blocks = kolo.leaf_blocks()
    windows = kolo.places_of(wheel, NUMBER)
    letters = Counter(text for block in blocks for text in block.letters)

    print("== how many single signs stand under the four cells of 171 ==")
    for said, under in (("as trial 7 has it", kolo.either_middle), ("on the four rays through the middles", kolo.ray_crosses_ink)):
        real = len(kolo.standing_under(windows, signs, under))
        slid = [len(kolo.standing_under([(quarter, window.moved(step * STEP)) for quarter, window in windows], signs, under)) for step in range(-int(45 / STEP), int(45 / STEP)) if abs(step * STEP) > 3]
        print(f"  {said}: {kolo.as_many_or_more(real, slid)}   (the cells carried round the wheel, more than 3 degrees from where they are)")
    rng = random.Random(SEED)
    turned = []
    for _ in range(TURNS):
        again = kolo.single_signs(places.turned(wheel, {name: rng.uniform(0, 360) for name in kolo.SIGN_RINGS}))
        turned.append((len(kolo.standing_under(windows, again, kolo.either_middle)), places.measured(blocks, windows, again)))
    real_places = len(kolo.standing_under(windows, signs, kolo.either_middle))
    print(f"  as trial 7 has it: {kolo.as_many_or_more(real_places, [size for size, _ in turned])}   (rings 1, 3 and 4 turned at random)\n")

    print("== rings turned at random: the words of the rule by how many places stand under the cells ==")
    for size in sorted({size for size, _ in turned}):
        words = sorted(found.words for found_size, found in turned if found_size == size)
        print(f"  {size:>2} places: {len(words):>4} settings, words usually {words[len(words) // 2]}, six or more {sum(count >= 6 for count in words)}")
    crowded = [found.words for size, found in turned if size >= real_places]
    print(f"  with {real_places} places or more: {kolo.as_many_or_more(6, crowded) if crowded else 'none'}\n")

    print("== the same places under 171, other signs of the wheel in them (texts dealt again among the single signs of each ring) ==")
    rng = random.Random(SEED + 1)
    real_quarters = kolo.quarters_under(windows, signs, kolo.either_middle)
    covered, has_core, words, pairs, opposite = [], 0, [], [], []
    for _ in range(TURNS):
        again = places.labels_dealt(signs, rng, by_ring=True)
        quarters = kolo.quarters_under(windows, again, kolo.either_middle)
        covered.append(sum(count for text, count in letters.items() if text in quarters))
        has_core += all(text in quarters for text in CORE)
        words.append(kolo.count_words(blocks, quarters))
        pairs.append(kolo.count_pairs(blocks, quarters))
        opposite.append(kolo.count_words(blocks, quarters, kolo.OPPOSITE))
    real_covered = sum(count for text, count in letters.items() if text in real_quarters)
    print(f"  letters of the column that stand under 171 (of {sum(letters.values())}): {kolo.as_many_or_more(real_covered, covered)}")
    print(f"  y, o, s and sh all under 171: real yes; dealt again {has_core} of {TURNS}")
    print(f"  words of the rule: {kolo.as_many_or_more(kolo.count_words(blocks, real_quarters), words)}")
    print(f"  opposite: {kolo.as_many_or_more(kolo.count_words(blocks, real_quarters, kolo.OPPOSITE), opposite)}")
    print(f"  pairs of signs: {kolo.as_many_or_more(kolo.count_pairs(blocks, real_quarters), pairs)}\n")

    print("== the signs of the leaf dealt again, the best of the seventeen kinds of signs of the row each time ==")
    kinds = list(dict.fromkeys(item.text for _, item in kolo.row_by_quarters(wheel)))
    by_kind = {kind: kolo.quarters_under(kolo.places_of(wheel, kind), signs, kolo.either_middle) for kind in kinds}
    for said, inside in (("over the leaf", False), ("inside paragraphs", True)):
        best_words, best_pairs = [], []
        for number in range(DEALS):
            again = kolo.dealt(blocks, random.Random(SEED + 2 + number), inside_paragraphs=inside)
            best_words.append(max(kolo.count_words(again, quarters) for quarters in by_kind.values()))
            best_pairs.append(max(kolo.count_pairs(again, quarters) for quarters in by_kind.values()))
        print(f"  {said}: words {kolo.as_many_or_more(6, best_words)}")
        print(f"  {said}: pairs {kolo.as_many_or_more(4, best_pairs)}")


if __name__ == "__main__":
    main()
