"""
The lead of the wheel (the loop of the tall sign holds over one arc of a ring) tried on the other texts of
the book written in a circle.

For every locus written round a circle (kind C in the transliteration) and, apart, for long lines of
paragraphs taken as if they were rings: the free tall signs in order (k, f = one loop; t, p = two loops; a
sign after l, r, d, s, sh, after the start qo, after che or she, or first after a word ending in l is left
out), the number of changes of the loop going round (the last sign is followed by the first), and how often
as few changes come with the same signs dealt anew among their places (DEALS times).

Printed: every circle with ENOUGH free signs or more, both kinds of loop present; then how many of them have
as few changes as the deal gives in at most 1 of 20; the same for lines of paragraphs joined into runs of
free signs as long as ring 1 of f57v (15 signs), hands 1, 2, 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import random
import label_pages
from collections import Counter

ENOUGH = 8
DEALS = 2000
LOOPS = {"k": 1, "f": 1, "t": 2, "p": 2}
FORCING = ("l", "r", "d", "s", "sh")
RING = 15

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(1)
    pages = label_pages.read()
    print("circles with 8 or more free tall signs (both kinds of loop):")
    print("locus          hand  signs  two loops  changes  as few when dealt anew   the signs in order")
    low = total = 0
    for page in pages.values():
        for line in page.lines:
            if not line.kind.startswith("C"):
                continue

            states = free(line.words)
            if len(states) < ENOUGH or len(set(states)) < 2:
                continue

            changed = changes([LOOPS[sign] for sign in states])
            fewer = dealt(states, changed, rng)
            total += 1
            low += fewer <= DEALS / 20
            print(f"{line.locus:<14} {page.hand:<5} {len(states):5}  {sum(1 for sign in states if LOOPS[sign] == 2):9}  {changed:7}  {fewer:5} of {DEALS}          {''.join(states)}")
    print(f"circles with as few changes as 1 deal in 20 or rarer: {low} of {total}")

    for hand in ("1", "2", "3", "4"):
        stream = []
        for page in pages.values():
            if page.hand != hand:
                continue

            for line in page.lines:
                if line.kind.startswith("P"):
                    stream += free(line.words)
        pieces = [stream[start : start + RING] for start in range(0, len(stream) - RING + 1, RING)]
        pieces = [piece for piece in pieces if len({LOOPS[sign] for sign in piece}) == 2]
        counts = Counter(changes([LOOPS[sign] for sign in piece]) for piece in pieces)
        two = sum(times for changed, times in counts.items() if changed <= 2)
        print(f"hand {hand}, paragraphs cut into runs of {RING} free signs: {len(pieces)} runs; changes round the run: " + "  ".join(f"{changed}: {times}" for changed, times in sorted(counts.items())) + f"; two changes or fewer: {two} ({two / len(pieces) if pieces else 0:.3f})")


def free(words: list[Word]) -> list[str]:
    found = []
    for number, word in enumerate(words):
        for place, glyph in enumerate(word):
            if glyph not in LOOPS:
                continue

            if LOOPS[glyph] and glyph in ("k", "t"):
                before = word[:place]
                if place == 0 and number and words[number - 1] and words[number - 1][-1] == "l":
                    continue

                if place and (word[place - 1] in FORCING or before == ("q", "o") or before[-2:] in (("ch", "e"), ("sh", "e"))):
                    continue
            found.append(glyph)
    return found


def changes(states: list[int]) -> int:
    return sum(1 for number, state in enumerate(states) if state != states[number - 1])


def dealt(signs: list[str], seen: int, rng: random.Random) -> int:
    states = [LOOPS[sign] for sign in signs]
    return sum(1 for _ in range(DEALS) if changes(rng.sample(states, len(states))) <= seen)


if __name__ == "__main__":
    main()
