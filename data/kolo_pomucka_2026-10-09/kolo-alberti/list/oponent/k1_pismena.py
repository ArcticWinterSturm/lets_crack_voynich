"""
Opponent's third look at candidate K1, from the side of the words: ring 4 stays as drawn and the letters
of the column words are dealt anew among the words.

Dealt     Every word of the column is its set of pieces (the seeker's cut). The pieces of all fifteen
          words are pooled and dealt back so that every word keeps its number of different pieces and no
          piece stands twice in one word. Counted: how many dealt words are tight on ring 4 as drawn.
Middle    The same, but a word keeps its l, ar, dar or aiin and only the other pieces are dealt.
Spots     Which pieces stand within a window of four items of every l and of ar on the ring as drawn: the
          list a scribe would have to choose from.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import oplib
import random
import k1_okna

DEALS = 300
SEED = 4040
KEPT = {"l", "ar", "dar", "aiin"}


def main() -> None:
    wheel = oplib.build_wheel()
    ring = wheel.standing(oplib.INNER)
    drawn = [item.text for item in ring]
    sets = {word: set(k1_okna.pieces(word, k1_okna.WHOLE)) for word in oplib.F66R_BESIDE}
    real = [word for word, wanted in sets.items() if fits(drawn, wanted)]
    real3 = [word for word in real if len(sets[word]) == 3]
    print(f"as it stands: tight {len(real)} of 15 ({' '.join(real)}); of the eight with three pieces {len(real3)}")

    rng = random.Random(SEED)
    readings = {
        "ring as read": drawn,
        "hook at 104-108 is not r": [item.shown for item in ring],
        "five hooks one sign s, 106 its own": k1_okna.hooks_as(ring, "s", k1_okna.FIVE_HOOKS),
        "five hooks one sign r, 106 its own": k1_okna.hooks_as(ring, "r", k1_okna.FIVE_HOOKS),
    }
    for reading, texts in readings.items():
        here = sum(fits(texts, wanted) for wanted in sets.values())
        here3 = sum(fits(texts, wanted) for wanted in sets.values() if len(wanted) == 3)
        print(f"\n{reading}: tight {here} of 15, three pieces {here3} of 8")
        for name, kept in (("all pieces dealt anew among the words", set()), ("l, ar, dar, aiin stay in their word", KEPT)):
            counts, threes = [], []
            for _ in range(DEALS):
                dealt = dealt_sets(sets, kept, rng)
                counts.append(sum(fits(texts, wanted) for wanted in dealt.values()))
                threes.append(sum(fits(texts, wanted) for wanted in dealt.values() if len(wanted) == 3))

            as_good = sum(count >= here for count in counts)
            as_good3 = sum(three >= here3 for three in threes)
            counts.sort()
            threes.sort()
            print(f"  {name}: {DEALS} deals, tight from {counts[0]} to {counts[-1]}, middle {counts[len(counts) // 2]}; {here} or more {as_good} times")
            print(f"      three pieces: from {threes[0]} to {threes[-1]}, middle {threes[len(threes) // 2]}; {here3} or more {as_good3} times")

    print("\nwhat stands within a window of four items of each l and of ar (ring as drawn):")
    count = len(ring)
    for place, item in enumerate(ring):
        if item.text not in ("l", "ar"):
            continue

        around = [ring[(place + step) % count].shown for step in range(-3, 4)]
        print(f"  {item.text:<2} at {item.middle:>5.0f}: {' '.join(around[:3])} [{around[3]}] {' '.join(around[4:])}")


def fits(texts: list[str], wanted: set[str]) -> bool:
    _, length = k1_okna.shortest_window(texts, wanted)
    return bool(length) and length <= len(wanted) + 1


def dealt_sets(sets: dict[str, set[str]], kept: set[str], rng: random.Random) -> dict[str, set[str]]:
    """
    The pieces that are not kept, pooled and dealt back; a deal that would put one piece twice into a word
    is thrown away and dealt again.
    """
    pool = [piece for wanted in sets.values() for piece in sorted(wanted) if piece not in kept]
    while True:
        rng.shuffle(pool)
        dealt, at, clean = {}, 0, True
        for word, wanted in sets.items():
            stay = wanted & kept
            free = len(wanted) - len(stay)
            got = set(pool[at:at + free])
            at += free
            if len(got) < free or got & stay:
                clean = False
                break

            dealt[word] = stay | got

        if clean:
            return dealt


if __name__ == "__main__":
    main()
