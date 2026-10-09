"""
Play with one control: the operation of the centre (two neighbours written as one word in twin letters) looked
for on the leaf f66r. Every long word of the lines (seven glyphs and more) against every pair of neighbouring
words of the lines of the leaf (the pair the word itself stands in is left out) and against every pair of
neighbouring items of rings 1, 3 and 4 of the wheel. The twins merged as in twin_rank.py; the distance is the
edit distance in glyphs. Printed: the long words that have a pair at distance 0 or 1, and how many there are.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines
from twin_rank import twin
from twin_rank import distance

LONG = 7
NEAR = 1


def main() -> None:
    text = [(int(line.number), line.words) for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    leaf_pairs = [(number, place, f"{first} {second}") for number, words in text for place, (first, second) in enumerate(zip(words, words[1:]))]
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    wheel_pairs = []
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        items = [item for item in wheel.standing(name) if not item.text.isdigit()]
        wheel_pairs += [f"{item.text} {after.text}" for item, after in zip(items, items[1:] + items[:1])]

    long_words = [(number, place, word) for number, words in text for place, word in enumerate(words) if len(GLYPHS.findall(word)) >= LONG]
    on_leaf = on_wheel = 0
    for number, place, word in long_words:
        wanted = twin(word)
        near_leaf = sorted((distance(wanted, twin(pair.replace(" ", ""))), pair, other) for other, at, pair in leaf_pairs if not (other == number and at in (place - 1, place)))
        near_wheel = sorted((distance(wanted, twin(pair.replace(" ", ""))), pair) for pair in wheel_pairs)
        best_leaf, best_wheel = near_leaf[0], near_wheel[0]
        on_leaf += best_leaf[0] <= NEAR
        on_wheel += best_wheel[0] <= NEAR
        if best_leaf[0] <= NEAR or best_wheel[0] <= NEAR:
            print(f"   line {number} {word:<13} leaf: {best_leaf[1]} (line {best_leaf[2]}) {best_leaf[0]};  wheel: {best_wheel[1]} {best_wheel[0]}")
    print(f"long words: {len(long_words)}; a pair of neighbours of the leaf within {NEAR}: {on_leaf}; a pair of neighbours of the wheel within {NEAR}: {on_wheel}")


if __name__ == "__main__":
    main()
