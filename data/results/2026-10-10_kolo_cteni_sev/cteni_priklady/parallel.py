"""
Are rings 1 and 3 two rows of one table: do like items stand on the same spokes?

For every turn of ring 3 against ring 1 in steps of half a degree: the degrees of arc on which an item of ring
1 and an item of ring 3 lie over each other AND are alike. Alike is, for two marks, the same sign; for two
words, a shared run of three glyphs or more (free forms merged, strokes ii as i). Two measures: words whole,
and words with their starts taken off. The drawn position is turn 0; printed: its value, its place among the
720 turns, the best turns, and the pairs that carry the drawn position. A second null: the items of ring 3
dealt anew over their places (widths and gaps kept, 2000 times), turn 0 only.

Angles from pack.json (the project's reading of the scan). No file is changed.

Run: python3 <this file> > parallel_run.txt
"""

from __future__ import annotations

import json
import random
from pathlib import Path

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
SEED = 20261010
DEALS = 2000
STARTS = ("qo", "o", "q", "d", "y", "s")
MERGE = (("sh", "C"), ("ch", "C"), ("t", "k"), ("f", "p"), ("iii", "i"), ("ii", "i"))


def main() -> None:
    pack = json.loads(PACK.read_text())
    ring1 = [(item["text"], item["kind"], item["start"], item["end"]) for item in pack["ring1"]]
    ring3 = [(item["text"], item["kind"], item["start"], item["end"]) for item in pack["ring3"]]
    for label, strip in (("words whole", False), ("starts taken off", True)):
        print(f"== {label}")
        values = [(overlap(ring1, ring3, turn / 2, strip)[0], turn / 2) for turn in range(720)]
        drawn, pairs = overlap(ring1, ring3, 0.0, strip)
        ordered = sorted(values, reverse=True)
        place = 1 + sum(value > drawn for value, _ in values)
        print(f"   drawn position: {drawn:.1f} degrees of like items over each other; place {place} of 720 turns; mean of all turns {sum(value for value, _ in values) / 720:.1f}")
        print("   pairs at the drawn position: " + "; ".join(f"{one}/{other} {arc:.1f}" for one, other, arc in pairs))
        print("   best turns: " + ", ".join(f"{turn:.1f} deg: {value:.1f}" for value, turn in ordered[:6]))
        near = max(values[-20:] + values[:21])
        print(f"   best turn within 10 degrees of the drawn position: {near[1] if near[1] < 180 else near[1] - 360:.1f} deg: {near[0]:.1f}")
        rng = random.Random(SEED)
        dealt = []
        for _ in range(DEALS):
            texts = [(text, kind) for text, kind, _, _ in ring3]
            rng.shuffle(texts)
            mixed = [(text, kind, start, end) for (text, kind), (_, _, start, end) in zip(texts, ring3)]
            dealt.append(overlap(ring1, mixed, 0.0, strip)[0])
        print(f"   ring 3 dealt anew over its places: {sum(dealt) / DEALS:.1f} on average; as much as drawn in {sum(value >= drawn for value in dealt) / DEALS:.1%}")
        words_only = [overlap(ring1, ring3, turn / 2, strip, marks=False)[0] for turn in range(720)]
        print(f"   words only (marks not counted): drawn {words_only[0]:.1f}, place {1 + sum(value > words_only[0] for value in words_only)} of 720")
        marks_only = [overlap(ring1, ring3, turn / 2, strip, words=False)[0] for turn in range(720)]
        print(f"   marks only: drawn {marks_only[0]:.1f}, place {1 + sum(value > marks_only[0] for value in marks_only)} of 720; best {max(marks_only):.1f} at {marks_only.index(max(marks_only)) / 2:.1f} deg")


def overlap(ring1: list, ring3: list, turn: float, strip: bool, marks: bool = True, words: bool = True) -> tuple[float, list]:
    total = 0.0
    pairs = []
    for one, kind_one, start_one, end_one in ring1:
        for other, kind_other, start_other, end_other in ring3:
            if kind_one != kind_other:
                continue
            if kind_one == "mark" and not marks or kind_one == "word" and not words:
                continue
            arc = shared_arc(start_one, end_one, start_other + turn, end_other + turn)
            if arc <= 0:
                continue
            if alike(one, other, kind_one, strip):
                total += arc
                pairs.append((one, other, arc))
    return total, pairs


def shared_arc(start_one: float, end_one: float, start_other: float, end_other: float) -> float:
    best = 0.0
    width_one = (end_one - start_one) % 360
    width_other = (end_other - start_other) % 360
    for shift in (-360, 0, 360):
        a, b = start_one % 360, start_one % 360 + width_one
        c, d = start_other % 360 + shift, start_other % 360 + shift + width_other
        best = max(best, min(b, d) - max(a, c))
    return best


def alike(one: str, other: str, kind: str, strip: bool) -> bool:
    if kind == "mark":
        return bool(set(signs(one)) & set(signs(other)))
    a, b = glyphs(one, strip), glyphs(other, strip)
    return any(a[at : at + 3] == b[to : to + 3] for at in range(len(a) - 2) for to in range(len(b) - 2))


def signs(mark: str) -> list[str]:
    return [mark] if mark.isdigit() else list(glyphs(mark, False))


def glyphs(word: str, strip: bool) -> tuple[str, ...]:
    for old, new in MERGE:
        word = word.replace(old, new)
    if strip:
        for start in STARTS:
            if word.startswith(start) and len(word) > len(start):
                word = word[len(start) :]
                break
    return tuple(word)


if __name__ == "__main__":
    main()
