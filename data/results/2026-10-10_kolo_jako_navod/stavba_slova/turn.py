"""
Turning the inner disc (rings 3 and 4) against the outer (ring 1 and the row): at which turn does a word with e
and no a of one disc stand over a word with a and no e of the other?

For every turn of the inner disc by half a degree clockwise: the arc, in degrees, over which a word of ring 1
and a word of ring 3 of unlike kinds (one with e only, the other with a only) stand on one ray; split into
'e outside, a inside' and 'a outside, e inside'. Printed: the drawn position, the position 107.8 (y of ring 4
under o of the row and o under y, trial 24), the best turns, and the pairs of words at 107.8.
Beside it: the same best arc with the words of each ring dealt anew over its word places.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/turn.py
"""

from __future__ import annotations

import random

from wheel import glyphs, pack, run_of_e

STEP = 0.5
DEALS = 300


def kind_of(word: str) -> str:
    e, a = run_of_e(word) > 0, "a" in glyphs(word)
    return "both" if e and a else "e" if e else "a" if a else "neither"


def arcs(items: list[dict], kinds: list[str], wanted: str) -> list[tuple[float, float]]:
    return [(item["start"], (item["end"] - item["start"]) % 360) for item, kind in zip(items, kinds) if kind == wanted]


def shared(one: list[tuple[float, float]], other: list[tuple[float, float]], turn: float) -> float:
    total = 0.0
    for a0, alen in one:
        for b0, blen in other:
            b = (b0 + turn - a0) % 360
            for shift in (-360.0, 0.0):
                start = max(0.0, b + shift)
                end = min(alen, b + shift + blen)
                if end > start:
                    total += end - start
    return total


def curve(outer: list[dict], outer_kinds: list[str], inner: list[dict], inner_kinds: list[str]) -> list[tuple[float, float, float]]:
    e_out, a_out = arcs(outer, outer_kinds, "e"), arcs(outer, outer_kinds, "a")
    e_in, a_in = arcs(inner, inner_kinds, "e"), arcs(inner, inner_kinds, "a")
    out = []
    turn = 0.0
    while turn < 360:
        out.append((turn, shared(e_out, a_in, turn), shared(a_out, e_in, turn)))
        turn += STEP
    return out


def main() -> None:
    rng = random.Random(1757)
    wheel = pack()
    outer = [item for item in wheel["ring1"] if item["kind"] == "word"]
    inner = [item for item in wheel["ring3"] if item["kind"] == "word"]
    outer_kinds, inner_kinds = [kind_of(item["text"]) for item in outer], [kind_of(item["text"]) for item in inner]
    found = curve(outer, outer_kinds, inner, inner_kinds)
    at = {turn: (first, second) for turn, first, second in found}
    print("turn of the inner disc: degrees of arc with e outside over a inside | a outside over e inside | both")
    for turn in (0.0, 108.0, 107.5, 102.5, 103.0, 34.5, 300.5):
        first, second = at[turn]
        print(f"  {turn:6.1f}: {first:5.1f} | {second:5.1f} | {first + second:5.1f}")
    print("best turns by 'e outside over a inside':")
    for turn, first, second in sorted(found, key=lambda row: -row[1])[:8]:
        print(f"  {turn:6.1f}: {first:5.1f} | {second:5.1f}")
    best = max(first for _, first, _ in found)
    window = [turn for turn, first, _ in found if first >= 0.9 * best]
    print(f"turns within a tenth of the best ({best:.1f} degrees): from {min(window):.1f} to {max(window):.1f}")
    print("best turns by both:")
    for turn, first, second in sorted(found, key=lambda row: -(row[1] + row[2]))[:5]:
        print(f"  {turn:6.1f}: {first + second:5.1f}")
    mean = sum(first for _, first, _ in found) / len(found)
    print(f"mean over all turns: {mean:.1f}; the drawn position {at[0.0][0]:.1f}")
    higher = 0
    for _ in range(DEALS):
        dealt_outer, dealt_inner = outer_kinds[:], inner_kinds[:]
        rng.shuffle(dealt_outer)
        rng.shuffle(dealt_inner)
        dealt = curve(outer, dealt_outer, inner, dealt_inner)
        higher += max(first for _, first, _ in dealt) >= best
    print(f"words of each ring dealt anew over its word places: a best turn as good as {best:.1f} in {higher} of {DEALS}")
    print("pairs at the turn 107.8 (word of ring 1, word of ring 3 under it, with the overlap in degrees):")
    for item, kind in zip(outer, outer_kinds):
        for other, other_kind in zip(inner, inner_kinds):
            lap = shared([(item["start"], (item["end"] - item["start"]) % 360)], [(other["start"], (other["end"] - other["start"]) % 360)], 107.8)
            if lap > 1.0:
                print(f"  {item['middle']:6.1f}  {item['text']:10s} ({kind:7s}) over {other['text']:10s} ({other_kind:7s})  {lap:4.1f}")


if __name__ == "__main__":
    main()
