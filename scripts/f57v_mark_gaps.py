"""
Do the single marks on the wheel of f57v stand further from their neighbours than the words there do?

The question left open at FAKTA I45 (review of 7 Oct 2026). In the running text a single glyph between two
sure spaces stands a little closer to its neighbours than a word does (the narrower of its two gaps 0.75 of
the median sure gap of the line, a word 0.82). Whether that is "as the marks on the wheel" depends on how the
marks on the wheel stand against the words on the wheel, and that was never measured: the file says only that
the marks stand three to six times as far apart as glyphs inside a word.

Measure   The gaps between neighbouring items of a ring, from the angles of data/f57v_prstence.tsv (start and
          end of the ink of every item, measured on the scan): the start of the next item minus the end of
          this one, in degrees and as arc in the units of the mean width of one glyph of the ring (the width
          of the items of two glyphs and more over their number of glyphs). By what stands on the two sides:
          word and word, mark and word, mark and mark; a mark is an item of one glyph (an item with a rare
          sign of the transliteration, as `@169;v`, is one sign of the row and counts as a mark, and so does
          `ch'`; the first run counted these as words of two glyphs). Rings 1 and 3 hold
          words and marks side by side; rings 2 and 4 hold marks (ring 4 with a few words).
Compared  For every mark with a word or a mark on both sides: the narrower of its two gaps over the median
          gap between two words of its ring, the measure of glyph_gaps.py in the text; and the same for the
          words of the ring.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_mark_gaps.py > f57v_mark_gaps_run.txt
"""

from __future__ import annotations

import csv
import corpus
import statistics
from pathlib import Path
from dataclasses import dataclass

TABLE = Path("f57v_prstence.tsv")


@dataclass
class Item:
    text: str
    glyphs: int
    start: float
    end: float


def main() -> None:
    rings: dict[str, list[Item]] = {}
    for row in csv.DictReader(TABLE.open(encoding="utf-8"), delimiter="\t"):
        glyphs = 1 if "@" in row["text"] else len(corpus.glyphs_of(row["text"].replace("'", ""), False))
        rings.setdefault(row["prstenec"], []).append(Item(row["text"], max(glyphs, 1), float(row["uhel_zacatku"]), float(row["uhel_konce"])))

    print("gaps between neighbouring items of the rings of f57v: degrees | in widths of a glyph of the ring")
    for ring, items in rings.items():
        words = [item for item in items if item.glyphs > 1]
        glyph = statistics.mean(width(item) / item.glyphs for item in words) if words else statistics.mean(width(item) for item in items)
        kinds: dict[str, list[float]] = {"word and word": [], "mark and word": [], "mark and mark": []}
        gaps = []
        for item, after in zip(items, items[1:] + items[:1]):
            gap = (after.start - item.end) % 360
            gaps.append(gap)
            marks = (item.glyphs == 1) + (after.glyphs == 1)
            kinds[("word and word", "mark and word", "mark and mark")[marks]].append(gap)

        print(f"\n##### ring {ring}: {len(items)} items, {len(words)} of two glyphs and more, {len(items) - len(words)} marks; mean width of a glyph {glyph:.2f} degrees")
        for kind, found in kinds.items():
            if found:
                found = sorted(found)
                print(f"  {kind:14} {len(found):3} gaps  median {statistics.median(found):5.2f} degrees ({statistics.median(found) / glyph:4.2f} glyphs)  from {found[0]:5.2f} to {found[-1]:5.2f}; without the widest {statistics.mean(found[:-1]) if len(found) > 1 else found[0]:5.2f} in the mean")
        if kinds["word and word"]:
            middle = statistics.median(kinds["word and word"])
            for label, sizes in (("marks", (1, 1)), ("words", (2, 99)), ("words of two and three glyphs", (2, 3)), ("words of four glyphs and more", (4, 99))):
                narrower = sorted(min(gaps[k - 1], gaps[k]) / middle for k, item in enumerate(items) if sizes[0] <= item.glyphs <= sizes[1])
                if not narrower:
                    continue

                print(f"  the narrower of the two gaps of the {label}, over the median gap between words: {len(narrower)} items, median {statistics.median(narrower):.2f}, lower quarter {narrower[len(narrower) // 4]:.2f}, at least as wide as it {sum(1 for value in narrower if value >= 1) / len(narrower):.0%}")


def width(item: Item) -> float:
    return (item.end - item.start) % 360


if __name__ == "__main__":
    main()
