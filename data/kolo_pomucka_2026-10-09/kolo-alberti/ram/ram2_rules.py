"""
Frame and fill, step 1 continued: rules "the frame of the word comes from the marks", written down before
looking, tried on every example of T2 (20 items of rings 1 and 3) and T1 (15 pairs of f66r).

Frame = first glyph (q before o passed over) and last glyph. A rule fits an example when it gives the glyph
at the place named. Rules through the disc are tried with the wheel as drawn and with ring 4 turned by every
half degree; with the turning also the same count for the words moved by one against the marks (a pairing
that means nothing), to see what the search finds by itself.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import ramlib
import f57v_virtual_wheel as virtual

HALF = 0.5


def main() -> None:
    wheel = ramlib.new_wheel()
    rings = ramlib.ring_examples(wheel)
    leaf = ramlib.leaf_examples()

    print("== direct rules: a glyph of the frame is a mark ==")
    for title, examples in (("T2 rings", rings), ("T1 leaf", leaf)):
        print(title)
        for name, rule in DIRECT.items():
            fits = [example.word for example in examples if rule(example)]
            print(f"  {name:<46} {len(fits):>2} of {len(examples)}: {' '.join(fits)}")
    print()

    print("== the marks on their own ray (T2 only): what stands under and over each mark ==")
    for example in rings:
        below = [" ".join(ramlib.under(wheel, angle)) or "·" for angle in example.mark_angles]
        above = [" ".join(ramlib.plain(text) for text in ramlib.under(wheel, angle, ramlib.ROW)) or "·" for angle in example.mark_angles]
        first, last = ramlib.frame(example.word)
        hits = [glyph for glyph in example.glyphs if any(ramlib.carries(item, glyph) for angle in example.mark_angles for item in ramlib.under(wheel, angle))]
        print(f"  {example.source} Q{example.quarter} ({' '.join(example.marks):<7}) {example.word:<10} ring 4 under marks: {' | '.join(below):<14} row over marks: {' | '.join(above):<12} glyphs of the word from ring 4 under the marks: {' '.join(hits) or '-'}")
    print()

    print("== through the disc, wheel as drawn ==")
    for title, examples in (("T2 rings", rings), ("T1 leaf", leaf)):
        for way in ("out_to_in", "in_to_out"):
            fits = [fit for example in examples if (fit := disc_fit(wheel, example, way))]
            print(f"  {title} {way}: {len(fits)} of {len(examples)}")
            for fit in fits:
                print(f"      {fit}")
    print()

    print("== through the disc, ring 4 turned by every half degree ==")
    for title, examples in (("T2 rings", rings), ("T1 leaf", leaf)):
        moved = [ramlib.Example(e.source, e.quarter, e.marks, other.word) for e, other in zip(examples, examples[1:] + examples[:1])]
        for way in ("out_to_in", "in_to_out"):
            real = turned_counts(wheel, examples, way)
            fake = turned_counts(wheel, moved, way)
            best = max(real.values())
            turns = [turn for turn, count in real.items() if count == best]
            print(f"  {title} {way}: best {best} of {len(examples)} at {len(turns)} turns ({', '.join(f'{turn:.1f}' for turn in turns[:8])}); words moved by one: best {max(fake.values())}")
            turned = wheel.copy()
            turned.turn(ramlib.INNER, turns[0])
            for example in examples:
                fit = disc_fit(turned, example, way)
                if fit:
                    print(f"      {fit}")
    print()

    print("== one glyph only through the disc as drawn: first glyph, last glyph (each alone) ==")
    for title, examples in (("T2 rings", rings), ("T1 leaf", leaf)):
        for way in ("out_to_in", "in_to_out"):
            firsts = [e.word for e in examples if one_glyph(wheel, e, way, 0)]
            lasts = [e.word for e in examples if one_glyph(wheel, e, way, 1)]
            print(f"  {title} {way}: first {len(firsts)} ({' '.join(firsts)}); last {len(lasts)} ({' '.join(lasts)})")


def first_is_first(example: ramlib.Example) -> bool:
    return ramlib.frame(example.word)[0] == example.marks[0]


def last_is_last(example: ramlib.Example) -> bool:
    return ramlib.frame(example.word)[1] == example.marks[-1]


def first_is_any(example: ramlib.Example) -> bool:
    return ramlib.frame(example.word)[0] in example.marks


def last_is_any(example: ramlib.Example) -> bool:
    return ramlib.frame(example.word)[1] in example.marks


def both_from_marks(example: ramlib.Example) -> bool:
    first, last = ramlib.frame(example.word)
    return any(one == first and other == last for i, one in enumerate(example.marks) for j, other in enumerate(example.marks) if i != j)


def dressed(example: ramlib.Example) -> bool:
    """
    The rule of the two examples of ring 3: the first mark in front, at the end the marks with o before the
    other one.
    """
    found = example.glyphs
    if len(example.marks) != 2 or "o" not in example.marks or len(found) < 4:
        return False

    other = next((mark for mark in example.marks if mark != "o"), "o")
    return found[0] == example.marks[0] and found[-2:] == ["o", other]


DIRECT = {
    "first glyph = first mark": first_is_first,
    "last glyph = last mark": last_is_last,
    "first glyph = any mark": first_is_any,
    "last glyph = any mark": last_is_any,
    "first and last = two different marks": both_from_marks,
    "first mark in front, o + other mark at the end": dressed,
}


def images(wheel: virtual.Wheel, sign: str, way: str) -> list[tuple[int, str]]:
    return ramlib.out_to_in(wheel, sign) if way == "out_to_in" else ramlib.in_to_out(wheel, sign)


def disc_fit(wheel: virtual.Wheel, example: ramlib.Example, way: str) -> str:
    """
    Both glyphs of the frame given by two different marks through the disc; how, or an empty string.
    """
    first, last = ramlib.frame(example.word)
    seen = [images(wheel, mark, way) for mark in example.marks]
    for i, ones in enumerate(seen):
        for j, others in enumerate(seen):
            if i == j:
                continue

            front = [(quarter, item) for quarter, item in ones if ramlib.carries(item, first)]
            back = [(quarter, item) for quarter, item in others if ramlib.carries(item, last)]
            if front and back:
                return f"{example.word} ({' '.join(example.marks)}): {example.marks[i]} -> {front[0][1]} (Q{front[0][0]}) in front, {example.marks[j]} -> {back[0][1]} (Q{back[0][0]}) at the end"
    return ""


def one_glyph(wheel: virtual.Wheel, example: ramlib.Example, way: str, which: int) -> bool:
    glyph = ramlib.frame(example.word)[which]
    return any(ramlib.carries(item, glyph) for mark in example.marks for _, item in images(wheel, mark, way))


def turned_counts(wheel: virtual.Wheel, examples: list[ramlib.Example], way: str) -> dict[float, int]:
    counts = {}
    for step in range(int(360 / HALF)):
        turned = wheel.copy()
        turned.turn(ramlib.INNER, step * HALF)
        counts[step * HALF] = sum(1 for example in examples if disc_fit(turned, example, way))
    return counts


if __name__ == "__main__":
    main()
