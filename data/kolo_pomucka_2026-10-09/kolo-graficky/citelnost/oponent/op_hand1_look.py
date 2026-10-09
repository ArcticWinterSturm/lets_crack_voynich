"""
Opponent of direction "citelnost": is the thing "the eye sees" (one end carries a third of the words and runs
seven times in a row) true of hand 1 too, the hand that wrote the wheel?

The sample of the seeker is all language B (f66r, f78r, f103r: hands 5, 2 and 3). Here the same count on four
pages of hand 1 (f49v, the leaf of T5, and f3r, f2r, f2v): the ends as ring 4 carries them, from the most
written, and the longest run of one end across the lines.

Nothing is tested; these are the numbers of a sample.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/op_hand1_look.py
"""

from __future__ import annotations

import op_set
from collections import Counter

SAMPLES = (("f49v", "f3r", "f2r", "f2v"), ("f49v",), ("f3r",))


def main() -> None:
    lines = op_set.read_lines()
    for pages in SAMPLES:
        sample = [(f"{page}.{locus}", words) for (page, locus), words in lines.items() if page in pages]
        stream = [(place, op_set.end_of(op_set.glyphs_of(word))[0]) for place, line in sample for word in line]
        ends = Counter(unit for _, unit in stream)
        length, where = op_set.longest_run(stream)
        print(f"hand 1, {' '.join(pages)}: {len(sample)} lines, {len(stream)} words; ends from the most written: {ends.most_common(6)}; longest run {length} at {where}")


if __name__ == "__main__":
    main()
