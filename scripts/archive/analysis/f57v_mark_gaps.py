"""
Do the marks of the wheel of f57v that stand in groups stand apart like items, or like the letters of a
word? (TODO of 8. 10. 2026, from the notes to FAKTA I76: "measure on the scans whether the gaps between the
marks of the wheel are those between words, or smaller")

Rings 1 and 3 unrolled from the scan as f57v_ring1_gaps.py does it (ring 4 is left out: its band takes in
pieces of the drawn circle, and its pale signs break up into specks, so its gaps came out wrong). For every two items of the reading
standing side by side, the widest run of the strip between them with no ink, in points of the scan along
the ring. By kind: both items marks (one glyph or a numbered sign), a mark and a word, both words. Beside
them the gaps inside items that are words of WORD glyphs or more (every gap of LEAST points or more).

No test: a measure of the scan. A gap is ink against no ink along the direction from the centre; a glyph
leaning over its neighbour hides the gap between them, so a pair with no gap is shown as none.

Predicted before the first run: the gaps between two marks are between the two, with a median of 10 to 25
points in ring 1, more than inside words and less than between words.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_mark_gaps.py > f57v_mark_gaps_run.txt
"""

from __future__ import annotations

import statistics
import numpy as np
import f57v_ring1_gaps as strip
import f57v_turntable as wheel
import f66r_wheel_match as match
from f57v_reading import joined
from theory_page_figures import code

BANDS = {"prstenec1": (1078, 1172, 1125), "prstenec3": (678, 782, 730)}
KINDS = ("dvě značky", "značka a slovo", "dvě slova")

Item = tuple[str, float, float]


def main() -> None:
    items = joined(wheel.ring_items())
    for name, (inner, outer, radius) in BANDS.items():
        ring = items[name]
        ink = strip.unrolled(inner, outer, radius)
        point = strip.STEP * np.pi / 180 * radius
        found = strip.gaps_of(ink.sum(axis=0) >= strip.FILLED, point)
        middles = [((start + end) / 2 * strip.STEP, (end - start) * point) for start, end in found]

        inside = [wide for middle, wide in middles for item in ring if len(match.glyphs(item[0])) >= strip.WORD and "@" not in item[0] and (middle - item[1]) % 360 <= (item[2] - item[1]) % 360]
        pairs: dict[str, list[tuple[float, str, str, float]]] = {kind: [] for kind in KINDS}
        for first, second in zip(ring, ring[1:] + ring[:1]):
            span = (second[1] - first[2]) % 360
            between = [wide for middle, wide in middles if (middle - first[2]) % 360 <= span]
            kind = KINDS[is_word(first) + is_word(second)]
            pairs[kind].append((max(between, default=0.0), first[0], second[0], first[2]))

        print(f"### {name[-1]}. prstenec\n")
        print("| mezery | počet | medián v bodech | nejmenší až největší |")
        print("|---|---|---|---|")
        print(f"| uvnitř slov | {len(inside)} | {czech(statistics.median(inside))} | {czech(min(inside))} až {czech(max(inside))} |")
        for kind in KINDS:
            wide = [gap for gap, *_ in pairs[kind]]
            if wide:
                print(f"| mezi položkami: {kind} | {len(wide)} | {czech(statistics.median(wide))} | {czech(min(wide))} až {czech(max(wide))} |")
        print()
        print("Dvě značky vedle sebe, v pořadí zápisu: " + ", ".join(f"{code(shown(one))} {code(shown(other))} {czech(gap) if gap else 'žádná'}" for gap, one, other, _ in sorted(pairs[KINDS[0]], key=lambda pair: pair[3])) + ".\n")
        print("Značka a slovo, v pořadí zápisu: " + ", ".join(f"{code(shown(one))} {code(shown(other))} {czech(gap) if gap else 'žádná'}" for gap, one, other, _ in sorted(pairs[KINDS[1]], key=lambda pair: pair[3])) + ".\n")


def is_word(item: Item) -> int:
    return int("@" not in item[0] and len(match.glyphs(item[0])) > 1)


def shown(text: str) -> str:
    return match.shown(text)


def czech(number: float) -> str:
    return f"{number:.1f}".replace(".", ",")


if __name__ == "__main__":
    main()
