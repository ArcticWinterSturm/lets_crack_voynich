"""
The opponent's check of candidate K1 (an inscription of the centre is two neighbouring items of a ring sewn into
one word and rewritten in twins). Three things, each printed as "the real wheel so many, shuffled wheels usually
so many":

1. The distances of the searcher recomputed with code of my own (the same merging of twins: t, p, f -> k; r -> l;
   a run of e -> o; the last y -> o; q in front taken off; edit distance in glyphs).
2. The same on wheels where the items of every ring are dealt anew among the places of that ring (SHUFFLES wheels):
   how many of the nine inscriptions have a pair of neighbours within NEAR, anywhere and standing under the
   inscription or under its mirror picture across the axis of the bounds 2|3 and 4|1.
3. The procedure done forwards, by finger: the two items at every bound of the quarters in rings 1 and 3 (the pair
   across the bound and the pair before it), sewn and merged, against all nine inscriptions.

Nothing is merged besides the twins named. Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS

ARCS = {"otodaram": (43.0, 70.6), "oparairdly": (126.0, 155.0), "olkeedal": (197.5, 225.5), "otardaly": (252.0, 307.0)}
RAYS = {"aralarar": 57.2, "okeely": 134.6, "ocfhor": 225.5, "okear": 225.5, "arkaldy": 327.2}
BOUNDS = (304.3, 44.7, 134.1, 219.1)
MIRROR = 44.7 + 219.1 + 5.6
RINGS = ("prstenec1", "prstenec3", "prstenec4")
SHUFFLES = 200
NEAR = (1, 2)
REACH = 3.0


def merged(word: str) -> tuple[str, ...]:
    word = word.removeprefix("q")
    word = re.sub(r"c[tpf]h", "ckh", word)
    word = re.sub(r"[tpf]", "k", word)
    word = word.replace("r", "l")
    word = re.sub(r"e+", "o", word)
    word = re.sub(r"y$", "o", word)
    return tuple(GLYPHS.findall(word))


def distance(one: tuple[str, ...], other: tuple[str, ...]) -> int:
    before = list(range(len(other) + 1))
    for row, sign in enumerate(one, 1):
        now = [row]
        for column, facing in enumerate(other, 1):
            now.append(min(before[column] + 1, now[column - 1] + 1, before[column - 1] + (sign != facing)))
        before = now
    return before[-1]


def spans(text: str) -> list[tuple[float, float]]:
    """
    Where a pair must stand to count as under the inscription or facing it: the span of an arc and its mirror
    picture, a ray with REACH degrees on both sides and the ray opposite it.
    """
    if text in ARCS:
        start, end = ARCS[text]
        return [(start, end), ((MIRROR - end) % 360, (MIRROR - start) % 360)]
    ray = RAYS[text]
    return [(ray - REACH, ray + REACH), (ray + 180 - REACH, ray + 180 + REACH)]


def meets(start: float, end: float, low: float, high: float) -> bool:
    return (start - low) % 360 <= (high - low) % 360 or (low - start) % 360 <= (end - start) % 360


def pairs_of(rings: dict[str, list[tuple[str, float, float]]]) -> list[tuple[str, str, float, float]]:
    found = []
    for name in RINGS:
        items = rings[name]
        for place, (text, start, _) in enumerate(items):
            after, _, end = items[(place + 1) % len(items)]
            if text.isdigit() or after.isdigit() or len(GLYPHS.findall(text + after)) < 4:
                continue
            found.append((f"{text} {after}", name[-1], start, end))
    return found


def score(rings: dict[str, list[tuple[str, float, float]]]) -> dict[int, tuple[int, int]]:
    """
    For every limit of NEAR: how many inscriptions have a pair of neighbours within it anywhere, and how many
    have one standing under them or facing them.
    """
    pairs = pairs_of(rings)
    counted = {}
    for near in NEAR:
        anywhere = placed = 0
        for text in list(ARCS) + list(RAYS):
            wanted = merged(text)
            close = [(shown, start, end) for shown, _, start, end in pairs if distance(wanted, merged(shown.replace(" ", ""))) <= near]
            anywhere += bool(close)
            placed += any(meets(start, end, low, high) for _, start, end in close for low, high in spans(text))
        counted[near] = (anywhere, placed)
    return counted


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    rings = {name: [(item.text, item.start, item.end) for item in wheel.standing(name)] for name in RINGS}

    print("1. THE REAL WHEEL: the nearest pairs of neighbours of every inscription (my own code)")
    pairs = pairs_of(rings)
    print(f"   pairs of neighbours: {len(pairs)}")
    for text in list(ARCS) + list(RAYS):
        wanted = merged(text)
        near = sorted((distance(wanted, merged(shown.replace(" ", ""))), shown, ring, start, end) for shown, ring, start, end in pairs)
        said = ";  ".join(f"{shown} [{ring}: {start:.0f}-{end:.0f}]{'*' if any(meets(start, end, low, high) for low, high in spans(text)) else ''} {score}" for score, shown, ring, start, end in near[:5])
        print(f"   {text:<11} {''.join(wanted):<10} {said}")
    print("   (* = stands under the inscription or under its mirror picture / on the ray opposite)")
    real = score(rings)
    for near in NEAR:
        print(f"   inscriptions with a pair within {near}: {real[near][0]} of 9; with one standing under or facing: {real[near][1]} of 9")

    print(f"\n2. SHUFFLED WHEELS ({SHUFFLES}; the items of a ring dealt anew among its places)")
    rng = random.Random(57)
    tallies: dict[int, list[tuple[int, int]]] = {near: [] for near in NEAR}
    exact = 0
    for _ in range(SHUFFLES):
        dealt = {}
        for name in RINGS:
            texts = [text for text, _, _ in rings[name]]
            rng.shuffle(texts)
            dealt[name] = [(text, start, end) for text, (_, start, end) in zip(texts, rings[name])]
        found = score(dealt)
        for near in NEAR:
            tallies[near].append(found[near])
        exact += any(distance(merged(text), merged(shown.replace(" ", ""))) == 0 for text in list(ARCS) + list(RAYS) for shown, *_ in pairs_of(dealt))
    for near in NEAR:
        anywhere = sorted(count for count, _ in tallies[near])
        placed = sorted(count for _, count in tallies[near])
        print(f"   within {near}, anywhere:           real {real[near][0]}; shuffled median {anywhere[len(anywhere) // 2]}, from {anywhere[0]} to {anywhere[-1]}; as many as real or more in {sum(1 for count in anywhere if count >= real[near][0])} of {SHUFFLES}")
        print(f"   within {near}, under or facing:    real {real[near][1]}; shuffled median {placed[len(placed) // 2]}, from {placed[0]} to {placed[-1]}; as many as real or more in {sum(1 for count in placed if count >= real[near][1])} of {SHUFFLES}")
    print(f"   a pair at distance 0 from some inscription: real 1 (otal daro); shuffled wheels with one: {exact} of {SHUFFLES}")

    print("\n3. FORWARDS, BY FINGER: the pair across every bound and the pair before it, rings 1 and 3")
    for name in ("prstenec1", "prstenec3"):
        items = rings[name]
        for number, bound in enumerate(BOUNDS):
            after = min(range(len(items)), key=lambda place: (items[place][2] - bound) % 360)
            for said, first in (("across", after - 1), ("before", after - 2)):
                one, other = items[first % len(items)], items[(first + 1) % len(items)]
                sewn = merged(one[0] + other[0])
                best = min((distance(sewn, merged(text)), text) for text in list(ARCS) + list(RAYS))
                print(f"   ring {name[-1]}, bound {'4|1 1|2 2|3 3|4'.split()[number]} ({bound:.0f}), {said:<6}: {one[0]} {other[0]:<10} -> nearest inscription {best[1]} at {best[0]}")


if __name__ == "__main__":
    main()
