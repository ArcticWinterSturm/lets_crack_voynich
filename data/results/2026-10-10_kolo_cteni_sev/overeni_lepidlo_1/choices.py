"""
The choices the count of the proposal 'lepidlo' rests on, moved one at a time on the leaf f66r.

Printed  1 the count 198 of 260 cut in two: words where the table names no start (rightly none against a written
           start) and words where it names one (carried against another or none), each next to the same lines
           with their words in shuffled order
         2 the word breaks: the raw transcription (the proposal's base), the project's reading of the leaf from
           the pack, and the six forms of the corpus for the same page
         3 the table counted on one hand or another, each with its own shuffled order
         4 the floor of a cell (how many pairs before a cell names a start)

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > choices_run.txt
"""

from __future__ import annotations

import own
import json
import corpus
import random
import metrics
import statistics
import label_pages
from pathlib import Path
from controls import seen
from controls import count
from controls import told

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
SHUFFLES = 1000
SEED = 20261010
HANDS = ("123", "23", "2", "3", "1")
FLOORS = (1, 5, 20, 50, 100)


def main() -> None:
    rng = random.Random(SEED)
    table = own.seam_table()
    cells = lambda end, first: own.named_by_cells(table, end, first)
    pages = label_pages.read()
    raw = [["".join(glyphs) for glyphs in line.words] for line in pages["f66r"].lines if line.kind.startswith("P") and line.words]
    lines = [[seen(word) for word in line] for line in raw]

    print("########## 1. the count cut in two (leaf f66r, raw transcription, table of the proposal)")
    for name, wanted in (("the table names no start", True), ("the table names a start", False)):
        part = lambda end, first, wanted=wanted: narrowed(cells(end, first), wanted)
        real = count(part, lines)
        dealt = [count(part, [rng.sample(line, len(line)) for line in lines]) for _ in range(SHUFFLES)]
        print(f"   {name:26} real {told(real):>14} | shuffled order: {statistics.mean(one[0] for one in dealt):6.1f} of {statistics.mean(one[1] for one in dealt):6.1f} ({statistics.mean(one[0] / one[1] for one in dealt):.0%}), at least the real share in {sum(one[0] / one[1] >= real[0] / real[1] for one in dealt)} of {SHUFFLES}")

    print("\n########## 2. the word breaks of the leaf")
    pack = json.loads(PACK.read_text())
    readings = {"raw transcription": raw, "project reading (pack)": [line["words"] for block in pack["leaf_project"] for line in block["lines"]]}
    for stack, layers in metrics.STACKS.items():
        readings[f"corpus form {stack}"] = [["".join(word) for word in line] for paragraph in corpus.paragraphs(layers, hands="5", pages=frozenset({"f66r"})) for line in paragraph]
    for name, reading in readings.items():
        features = [[seen(word) for word in line] for line in reading]
        real = count(cells, features)
        dealt = [count(cells, [rng.sample(line, len(line)) for line in features])[0] for _ in range(SHUFFLES)]
        print(f"   {name:24} lines {len(reading):3} words {sum(len(line) for line in reading):4} | {told(real):>14} | shuffled {statistics.mean(dealt):6.1f} | above {real[0] - statistics.mean(dealt):+5.1f}")

    print("\n########## 3. the hand the table is counted on (bucket form)")
    for hands in HANDS:
        other = own.seam_table(hands)
        namer = lambda end, first, other=other: own.named_by_cells(other, end, first)
        real = count(namer, lines)
        dealt = [count(namer, [rng.sample(line, len(line)) for line in lines])[0] for _ in range(SHUFFLES)]
        print(f"   hands {hands:4} | {told(real):>14} | shuffled {statistics.mean(dealt):6.1f} (most {max(dealt)}) | above {real[0] - statistics.mean(dealt):+5.1f}; at least the real in {sum(one >= real[0] for one in dealt)} of {SHUFFLES}")

    print("\n########## 4. the floor of a cell")
    for floor in FLOORS:
        namer = lambda end, first, floor=floor: floored(table, end, first, floor)
        real = count(namer, lines)
        dealt = [count(namer, [rng.sample(line, len(line)) for line in lines])[0] for _ in range(SHUFFLES)]
        print(f"   floor {floor:4} | cells {sum(1 for seen_ in table.values() if sum(seen_.values()) >= floor):4} | {told(real):>14} | shuffled {statistics.mean(dealt):6.1f} | above {real[0] - statistics.mean(dealt):+5.1f}")


def narrowed(names: tuple[str, ...] | None, wanted_none: bool) -> tuple[str, ...] | None:
    """
    The named start only when the table names none (wanted_none) or only when it names a start.
    """
    if names is None or (names[0] == own.NONE) != wanted_none:
        return None

    return names


def floored(table: own.Table, end: str, first: str, floor: int) -> tuple[str, ...] | None:
    cell = table.get((end, first))
    if not cell or sum(cell.values()) < floor:
        return None

    return (cell.most_common(1)[0][0],)


if __name__ == "__main__":
    main()
