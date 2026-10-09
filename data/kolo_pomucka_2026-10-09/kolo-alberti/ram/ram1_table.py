"""
Frame and fill, step 1: every "marks and word" item of rings 1 and 3 of f57v (T2) and every pair of the
column of f66r (T1): which glyphs of the word are glyphs of the marks, at which place of the word they stand,
and what is left (the fill). With each item of the rings its quarter and what stands on its ray on the other
rings. Nothing is counted against chance.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

GLYPHS = re.compile(r"1\d\dv?|c[ktpf]h|ch|sh|i+|.")
RED = {"vs", "ar", "yf", "vo"}
ROW = "prstenec2"
T1 = [
    ("rary", ["y", "o"]),
    ("sals", ["s", "sh"]),
    ("qor", ["y", "d", "o"]),
    ("dary", ["f", "169"]),
    ("ykeol", ["x", "air", "d"]),
    ("saly", ["sh", "(y)"]),
    ("salf", ["f", "f"]),
    ("fary", ["y", "(o)"]),
    ("qotesy", ["d", "s", "f"]),
    ("ykaly", ["c", "172"]),
    ("doly", ["x", "t"]),
    ("saiin", ["o", "172", "l"]),
    ("qokal", ["r", "t"]),
    ("qolsa", ["o", "x", "p"]),
    ("raral", ["d"]),
]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    bounds = quarter_bounds(wheel)
    print("quarter bounds (degrees):", " ".join(f"{b:.1f}" for b in bounds))
    print()
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        print(name)
        for quarter in range(4):
            here = [item for item in wheel.standing(name) if quarter_of(item.middle, bounds) == quarter]
            print(f"  Q{quarter + 1}: " + " ".join(f"{item.shown}@{item.middle:.0f}" for item in here))
        print()

    print("T2: marks and word on rings 1 and 3")
    print(f"{'ring':<4} {'Q':<2} {'marks':<10} {'word':<10} {'glyphs':<18} {'mark glyphs in word (place)':<34} fill")
    for name in ("prstenec3", "prstenec1"):
        for marks, word in mark_groups(wheel, name):
            glyphs = GLYPHS.findall(word.text)
            signs = [glyph for mark in marks for glyph in GLYPHS.findall(mark.text)]
            print(f"{name[-1]:<4} {quarter_of(word.middle, bounds) + 1:<2} {' '.join(m.shown for m in marks):<10} {word.text:<10} {' '.join(glyphs):<18} {places(glyphs, signs):<34} {fill(glyphs, signs)}")
            print(f"       ray of the marks: {ray(wheel, marks[0].start, marks[-1].end, name)}")
            print(f"       ray of the word : {ray(wheel, word.start, word.end, name)}")
    print()

    print("T1: column of f66r")
    print(f"{'word':<8} {'signs':<12} {'glyphs':<14} {'sign glyphs in word (place)':<34} fill")
    for word, signs in T1:
        glyphs = GLYPHS.findall(word)
        plain = [sign.strip("()") for sign in signs]
        print(f"{word:<8} {' '.join(signs):<12} {' '.join(glyphs):<14} {places(glyphs, plain):<34} {fill(glyphs, plain)}")


def quarter_bounds(wheel: virtual.Wheel) -> list[float]:
    row = wheel.standing(ROW)
    return [((row[17 * q - 1].end + ((row[17 * q].start - row[17 * q - 1].end) % 360) / 2) % 360) for q in range(4)]


def quarter_of(angle: float, bounds: list[float]) -> int:
    return max(range(4), key=lambda q: -((angle - bounds[q]) % 360))


def mark_groups(wheel: virtual.Wheel, name: str) -> list[tuple[list[virtual.Standing], virtual.Standing]]:
    out, marks = [], []
    for item in wheel.standing(name):
        if is_mark(item.text):
            marks.append(item)
            continue

        if marks:
            out.append((marks, item))
        marks = []
    return out


def is_mark(text: str) -> bool:
    return text in RED or len(GLYPHS.findall(text)) == 1


def places(glyphs: list[str], signs: list[str]) -> str:
    found = [f"{glyph}@{place + 1}/{len(glyphs)}" for place, glyph in enumerate(glyphs) if same(glyph, signs)]
    return " ".join(found) or "-"


def fill(glyphs: list[str], signs: list[str]) -> str:
    return "".join(glyph if not same(glyph, signs) else "·" for glyph in glyphs)


def same(glyph: str, signs: list[str]) -> bool:
    return glyph in signs


def ray(wheel: virtual.Wheel, start: float, end: float, own: str) -> str:
    out = []
    span = (end - start) % 360
    for name in ("prstenec1", "prstenec2", "prstenec3", "prstenec4"):
        if name == own:
            continue

        here = [item.shown for item in wheel.standing(name) if (item.middle - start) % 360 <= span or (start - item.start) % 360 <= (item.end - item.start) % 360]
        out.append(f"{name[-1]}: {' '.join(here) or '·'}")
    middle = (start + span / 2) % 360
    out.append("centre: " + ("; ".join(wheel.centre(middle)) or "·"))
    return " | ".join(out)


if __name__ == "__main__":
    main()
