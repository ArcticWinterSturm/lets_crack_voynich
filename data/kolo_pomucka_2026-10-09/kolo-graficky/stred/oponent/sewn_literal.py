"""
The opponent's forward trial of sewing on the leaf f66r, with nothing merged: which words of the leaf (the lines and
the left column) are two neighbouring items of one ring of the wheel written together, literally or with the q, y, d
or s of the beginning of a word taken off the word of the leaf. An item of one glyph may be one of the two, but not
both. The same on SHUFFLES wheels with the items of every ring dealt anew among its places.

Printed: the words found on the real wheel with their pair, and "the real wheel so many, shuffled usually so many".

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

RINGS = ("prstenec1", "prstenec3", "prstenec4")
COLUMN = ("rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral")
SHUFFLES = 200
TAKEN_OFF = ("", "q", "y", "d", "s")


def sewn(rings: dict[str, list[str]], leaf: set[str]) -> dict[str, str]:
    found = {}
    for name in RINGS:
        items = rings[name]
        for place, text in enumerate(items):
            after = items[(place + 1) % len(items)]
            if text.isdigit() or after.isdigit():
                continue
            if len(GLYPHS.findall(text)) < 2 and len(GLYPHS.findall(after)) < 2:
                continue
            if len(GLYPHS.findall(text + after)) < 4:
                continue
            for front in TAKEN_OFF:
                if front + text + after in leaf:
                    found[front + text + after] = f"{text} + {after} (ring {name[-1]})"
    return found


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    rings = {name: [item.text for item in wheel.standing(name)] for name in RINGS}
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    leaf = {word for line in lines for word in line.words} | set(COLUMN)
    real = sewn(rings, leaf)
    where = {word: [line.number for line in lines if word in line.words] for word in real}
    print(f"words of the leaf: {len(leaf)} different")
    print(f"the real wheel: {len(real)}: " + "; ".join(f"{word} = {pair}, lines {' '.join(str(number) for number in where[word]) or 'column'}" for word, pair in real.items()))
    rng = random.Random(67)
    counts = []
    for _ in range(SHUFFLES):
        dealt = {name: rng.sample(items, len(items)) for name, items in rings.items()}
        counts.append(len(sewn(dealt, leaf)))
    counts.sort()
    print(f"shuffled wheels ({SHUFFLES}): median {counts[len(counts) // 2]}, from {counts[0]} to {counts[-1]}; as many as real or more in {sum(1 for count in counts if count >= len(real))}")


if __name__ == "__main__":
    main()
