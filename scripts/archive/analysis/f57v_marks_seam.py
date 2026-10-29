"""
Are the items "marks, then a word" in the rings of f57v examples of the seam? (RemoteFox, 6 Oct 2026)

In the running text the start of a word follows the last glyph of the word before it (the seam). If the single
glyphs standing between the words of rings 1 and 3 are a state of the device ("after this glyph, write the
word so"), the word after a group of marks should start the way words of the text start after a word ending
in the last mark of the group.

For every item: log2 of how much more often than usual a word of the text starts with the first glyph of the
item's word when the word before it ends in the mark. The mean over the items, against the same mean with the
words dealt anew among the groups (TRIALS times). Three readings side by side:

  last mark     the last mark of the group is the state
  first mark    the first mark of the group is the state (only groups of two and three marks)
  word before   no mark at all: the last glyph of the word standing before the group; if this does as well
                as the last mark, the marks are not needed and it is the plain seam running over them

The seam of the text is counted inside lines, after words of at least LEAST glyphs (single glyphs written
loose are often the split start of the next word, so the count is repeated without them). All five forms of
the text.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_marks_seam.py > f57v_marks_seam_run.txt
"""

from __future__ import annotations

import csv
import math
import random
import corpus
import metrics
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

RINGS_TABLE = Path("f57v_prstence.tsv")
RINGS = (1, 3)
LEAST = (1, 3)
FLOOR = 50
TRIALS = 5000

Word = tuple[str, ...]


@dataclass(frozen=True)
class Item:
    ring: int
    marks: tuple[str, ...]
    before: str
    after: str


def main() -> None:
    items = read_items()
    print("items: word before, marks, word after")
    for item in items:
        print(f"  ring {item.ring}  {item.before or '-':12} [{' '.join(item.marks)}]  {item.after}")

    readings = {
        "last mark": [(item.marks[-1], first_glyph(item.after)) for item in items],
        "first mark": [(item.marks[0], first_glyph(item.after)) for item in items if len(item.marks) > 1],
        "word before": [(last_glyph(item.before), first_glyph(item.after)) for item in items if item.before],
        "last mark, other than the word before": [(item.marks[-1], first_glyph(item.after)) for item in items if item.before and last_glyph(item.before) != item.marks[-1]],
    }
    for stack in metrics.STACKS:
        text = corpus.paragraphs(metrics.LAYERS[stack] + ("merged",))
        for least in LEAST:
            seam = Seam(text, least)
            print(f"\n=== {stack}, after words of at least {least} glyphs")
            for name, pairs in readings.items():
                report(name, pairs, seam, shown=stack == "written" and least == LEAST[0])


def read_items() -> list[Item]:
    with RINGS_TABLE.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))

    items: list[Item] = []
    for ring in RINGS:
        texts = [row["text"] for row in rows if int(row["prstenec"]) == ring]
        group: list[str] = []
        before = ""
        for text in texts:
            if single(text):
                group.append(text)
                continue

            if group:
                items.append(Item(ring, tuple(group), before, text))
                group = []
            before = text

    return items


def single(text: str) -> bool:
    return len(text) == 1 or text.startswith("@")


def first_glyph(word: str) -> str:
    return corpus.glyphs_of(word, True)[0]


def last_glyph(word: str) -> str:
    return corpus.glyphs_of(word, True)[-1]


def report(name: str, pairs: list[tuple[str, str]], seam: Seam, shown: bool) -> None:
    lifts = [(state, start, seam.lift(state, start)) for state, start in pairs]
    usable = [(state, start, lift) for state, start, lift in lifts if lift is not None]
    if not usable:
        print(f"  {name}: no item can be counted")
        return

    seen = mean([lift for _, _, lift in usable])
    rng = random.Random(1)
    starts = [start for _, start in pairs]
    as_good = 0
    for _ in range(TRIALS):
        rng.shuffle(starts)
        dealt = [seam.lift(state, start) for (state, _), start in zip(pairs, starts)]
        as_good += mean([lift for lift in dealt if lift is not None]) >= seen

    positive = sum(1 for _, _, lift in usable if lift > 0)
    print(f"  {name:38} {len(usable):2} items  mean {seen:+.3f}  with the seam {positive:2}  dealt anew as much or more {as_good / TRIALS:.2%}")
    if shown:
        print("      " + "  ".join(f"{state}>{start} {lift:+.2f}" for state, start, lift in usable))


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else -math.inf


class Seam:
    """
    How the words of a text start after words ending in a glyph, inside lines.
    """

    def __init__(self, text: list[list[list[Word]]], least: int) -> None:
        self.pairs = Counter((a[-1], b[0]) for paragraph in text for line in paragraph for a, b in zip(line, line[1:]) if len(a) >= least and len(b) > 1)
        self.ends: Counter = Counter()
        self.starts: Counter = Counter()
        for (end, start), times in self.pairs.items():
            self.ends[end] += times
            self.starts[start] += times
        self.total = sum(self.pairs.values())

    def lift(self, end: str, start: str) -> float | None:
        if self.ends[end] < FLOOR or not self.starts[start]:
            return None
        return math.log2((self.pairs[(end, start)] + 0.5) / self.ends[end] / (self.starts[start] / self.total))


if __name__ == "__main__":
    main()
