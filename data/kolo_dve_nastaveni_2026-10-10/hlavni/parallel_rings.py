"""
Do rings 1 and 3 of the wheel of f57v carry like words on one ray at some turn of the inner wheel?

For every turn of the inner wheel (ring 3 against ring 1) every word of ring 3 gets the likeness of the most
like word of ring 1 that stands over it; the likenesses are summed. Null: the words of ring 1 dealt anew
over the places of its words, the best turn of every deal.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS

STEP = 0.5
EDGE = 0.0
DEALS = 400
SEED = 20261010
CLASSES = {"t": "k", "p": "k", "f": "k", "sh": "ch", "cth": "ckh", "cph": "ckh", "cfh": "ckh"}
FORMS = ("as written", "classes merged")


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    outer = [(item.text, item.start, item.end) for item in wheel.standing("prstenec1")]
    inner = [(item.text, item.start, item.end) for item in wheel.standing("prstenec3")]
    turns = [step * STEP for step in range(int(360 / STEP))]
    for form in FORMS:
        print(f"===== {form} =====")
        likeness = table(outer, inner, form)
        scores = {turn: score(outer, inner, turn, likeness)[0] for turn in turns}
        ranked = sorted(turns, key=lambda turn: -scores[turn])
        middle = sorted(scores.values())[len(turns) // 2]
        print(f"  over {len(turns)} turns: middle {middle:.2f}, the best {scores[ranked[0]]:.2f} at {ranked[0]}")
        shown = []
        for turn in ranked:
            if all(virtual.apart(turn, other) > 6 for other in shown):
                shown.append(turn)
            if len(shown) == 6:
                break
        for turn in shown:
            total, pairs = score(outer, inner, turn, likeness)
            print(f"  turn {turn:5.1f}: {total:5.2f}  " + "; ".join(f"{below}/{above} {value:.2f}" for below, above, value in pairs if value >= 0.4))

        rng = random.Random(SEED)
        words = [place for place, (text, _, _) in enumerate(outer) if is_word(text)]
        best = []
        for _ in range(DEALS):
            order = words[:]
            rng.shuffle(order)
            dealt = list(outer)
            for place, other in zip(words, order):
                dealt[place] = (outer[other][0], outer[place][1], outer[place][2])
            dealt_likeness = table(dealt, inner, form)
            best.append(max(score(dealt, inner, turn, dealt_likeness)[0] for turn in turns[::2]))
        real = max(scores[turn] for turn in turns[::2])
        print(f"  dealt rings: best turn of a deal {sorted(best)[len(best) // 2]:.2f} in the middle, {max(best):.2f} at most; as good as the real {real:.2f} in {sum(value >= real for value in best)} of {DEALS}\n")


def is_word(text: str) -> bool:
    return len(GLYPHS.findall(text)) >= 3 and not text[0].isdigit()


def units(text: str, form: str) -> tuple[str, ...]:
    glyphs = GLYPHS.findall(text)
    if form == "as written":
        return tuple(glyphs)

    merged: list[str] = []
    for glyph in glyphs:
        glyph = CLASSES.get(glyph, glyph)
        if glyph[0] == "i":
            glyph = "i"
        if merged and merged[-1] == glyph and glyph in ("e", "i"):
            continue
        merged.append(glyph)
    return tuple(merged)


def alike(one: tuple[str, ...], other: tuple[str, ...]) -> float:
    row = list(range(len(other) + 1))
    for place, glyph in enumerate(one, 1):
        above = row
        row = [place] + [0] * len(other)
        for at, second in enumerate(other, 1):
            row[at] = min(above[at] + 1, row[at - 1] + 1, above[at - 1] + (glyph != second))
    return 1 - row[-1] / max(len(one), len(other))


def table(outer: list[tuple[str, float, float]], inner: list[tuple[str, float, float]], form: str) -> dict[tuple[int, int], float]:
    return {(below, above): alike(units(inner[below][0], form), units(outer[above][0], form)) for below in range(len(inner)) if is_word(inner[below][0]) for above in range(len(outer)) if is_word(outer[above][0])}


def overlap(start: float, end: float, other_start: float, other_end: float) -> bool:
    width = (end - start) % 360
    other_width = (other_end - other_start) % 360
    return (other_start - start + EDGE) % 360 <= width + 2 * EDGE or (start - other_start + EDGE) % 360 <= other_width + 2 * EDGE


def score(outer: list[tuple[str, float, float]], inner: list[tuple[str, float, float]], turn: float, likeness: dict[tuple[int, int], float]) -> tuple[float, list[tuple[str, str, float]]]:
    total = 0.0
    pairs = []
    above_words = sorted({above for _, above in likeness})
    for below in sorted({below for below, _ in likeness}):
        text, start, end = inner[below]
        facing = [(likeness[below, above], outer[above][0]) for above in above_words if overlap(start + turn, end + turn, outer[above][1], outer[above][2])]
        if facing:
            value, other = max(facing)
            total += value
            pairs.append((text, other, value))
    return total, pairs


if __name__ == "__main__":
    main()
