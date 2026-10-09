"""
The opponent's check of K1 done forwards and of K2 (exchange l and r between two words sewn together).

1. K1 forwards, by finger: at every bound of the quarters in rings 1 and 3 the pair before the bound, the pair
   across it and the pair after it (by the middles of the items), sewn, twins merged as the searcher merges them,
   against all nine inscriptions. How many of the 24 pairs give an inscription within one glyph.
2. K2 on every pair of neighbouring items of rings 1, 3 and 4 where the first has l and the second r: the two
   written together, one l of the first exchanged with one r of the second (every choice), then the edit distance
   in glyphs as written (nothing merged) to every inscription. The same with r in the first and l in the second.
3. K2 on SHUFFLES shuffled wheels (the items of a ring dealt anew among its places): how many inscriptions get a
   pair with l and r exchanged within NEAR glyphs.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from k1_control import ARCS
from k1_control import RAYS
from k1_control import BOUNDS
from k1_control import RINGS
from k1_control import merged
from k1_control import distance

SHUFFLES = 200
NEAR = (1, 2)
INSCRIPTIONS = list(ARCS) + list(RAYS)


def middle(item: tuple[str, float, float]) -> float:
    return (item[1] + (item[2] - item[1]) % 360 / 2) % 360


def exchanged(first: str, second: str, one: str, other: str) -> list[tuple[str, ...]]:
    """
    The two words written together with one `one` of the first exchanged with one `other` of the second.
    """
    head, tail = GLYPHS.findall(first), GLYPHS.findall(second)
    made = []
    for place, sign in enumerate(head):
        for facing, given in enumerate(tail):
            if sign == one and given == other:
                made.append(tuple(head[:place] + [other] + head[place + 1 :] + tail[:facing] + [one] + tail[facing + 1 :]))
    return made


def swaps(rings: dict[str, list[tuple[str, float, float]]]) -> list[tuple[str, str, int, str, tuple[str, ...]]]:
    """
    Every pair of neighbours with l in one and r in the other: the pair, the order of the liquids, the nearest
    inscription after the exchange and its distance.
    """
    found = []
    for name in RINGS:
        items = rings[name]
        for place, item in enumerate(items):
            after = items[(place + 1) % len(items)]
            if len(GLYPHS.findall(item[0])) < 2 or len(GLYPHS.findall(after[0])) < 2:
                continue
            for one, other in (("l", "r"), ("r", "l")):
                for made in exchanged(item[0], after[0], one, other):
                    score, text = min((distance(made, tuple(GLYPHS.findall(text))), text) for text in INSCRIPTIONS)
                    found.append((f"{item[0]} {after[0]}", f"{one} then {other}", score, text, made))
    return found


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    rings = {name: [(item.text, item.start, item.end) for item in wheel.standing(name)] for name in RINGS}

    print("1. K1 FORWARDS: the pairs at the bounds of the quarters, rings 1 and 3")
    fitting = tried = 0
    for name in ("prstenec1", "prstenec3"):
        items = rings[name]
        for said, bound in zip("4|1 1|2 2|3 3|4".split(), BOUNDS):
            after = min(range(len(items)), key=lambda place: (middle(items[place]) - bound) % 360)
            for where, first in (("before", after - 2), ("across", after - 1), ("after", after)):
                one, other = items[first % len(items)], items[(first + 1) % len(items)]
                score, text = min((distance(merged(one[0] + other[0]), merged(text)), text) for text in INSCRIPTIONS)
                tried += 1
                fitting += score <= 1
                print(f"   ring {name[-1]} bound {said} {where:<6}: {one[0]} {other[0]:<9} -> nearest {text} at {score}{'   <--' if score <= 1 else ''}")
    print(f"   pairs at the bounds that give an inscription within one glyph: {fitting} of {tried}")

    print("\n2. K2 ON THE REAL WHEEL: every pair of neighbours with l in one word and r in the other, exchanged")
    real = swaps(rings)
    best: dict[tuple[str, str], tuple[int, str, tuple[str, ...]]] = {}
    for pair, order, score, text, made in real:
        if (pair, order) not in best or score < best[(pair, order)][0]:
            best[(pair, order)] = (score, text, made)
    for (pair, order), (score, text, made) in sorted(best.items(), key=lambda given: (given[0][1], given[1][0])):
        print(f"   {pair:<16} ({order}): {''.join(made):<14} nearest {text} at {score}")
    for near in NEAR:
        print(f"   inscriptions with an exchanged pair within {near}: {len({text for _, _, score, text, _ in real if score <= near})} of 9")

    print(f"\n3. K2 ON SHUFFLED WHEELS ({SHUFFLES})")
    rng = random.Random(49)
    counts: dict[int, list[int]] = {near: [] for near in NEAR}
    shapes = []
    for _ in range(SHUFFLES):
        dealt = {}
        for name in RINGS:
            texts = [text for text, _, _ in rings[name]]
            rng.shuffle(texts)
            dealt[name] = [(text, start, end) for text, (_, start, end) in zip(texts, rings[name])]
        found = swaps(dealt)
        shapes.append(len({(pair, order) for pair, order, *_ in found}))
        for near in NEAR:
            counts[near].append(len({text for _, _, score, text, _ in found if score <= near}))
    shapes.sort()
    print(f"   pairs of the shape on a wheel: real {len(best)}; shuffled median {shapes[len(shapes) // 2]}, from {shapes[0]} to {shapes[-1]}")
    for near in NEAR:
        got = sorted(counts[near])
        have = len({text for _, _, score, text, _ in real if score <= near})
        print(f"   inscriptions with an exchanged pair within {near}: real {have}; shuffled median {got[len(got) // 2]}, from {got[0]} to {got[-1]}; as many as real or more in {sum(1 for count in got if count >= have)} of {SHUFFLES}")


if __name__ == "__main__":
    main()
