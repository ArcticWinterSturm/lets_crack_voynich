"""
Question (bucket view, the wheel only): when a ring is cut into four quarters with the same number of cells,
do its mark groups fall on the same cells in every quarter?

Cells: the start bar is one cell, then one cell per item (ring1 52 = 4 x 13, ring3 32 = 4 x 8, ring4 36 = 4 x 9).
A ring is laid out in rows of 'period' cells (period 13 gives the four quarters of ring1 as four rows).

Measures, for a period p:
  marks   sum over the columns of C(marks in the column, 2): pairs of rows that have a mark on the same cell;
  first   pairs of rows whose items on the same cell start with the same glyph (words and marks alike).
High at the period of the quarter if the quarters are built to one plan.

Nulls: (1) the same ring laid out at every other period from 5 to 26 (is the quarter period the peak?);
(2) blocks dealt anew: the mark groups dealt among the group places and the runs of words among the run places,
so that every group and every run stays whole but lands elsewhere; (3) for 'first': the words dealt anew among
the word places and the marks among the mark places.

Run: python3 bucket_obs.py
"""

from __future__ import annotations

import random
import common as c

DRAWS = 5000
SEED = 2204
QUARTER = {1: 13, 3: 8, 4: 9}


def cells(items: list[dict], bar: bool = True) -> list[dict | None]:
    return ([None] if bar else []) + list(items)


def marks_score(laid: list[dict | None], period: int) -> int:
    columns = [0] * period
    for at, item in enumerate(laid):
        if item is not None and item["kind"] == "mark":
            columns[at % period] += 1
    return sum(count * (count - 1) // 2 for count in columns)


def first_score(laid: list[dict | None], period: int) -> int:
    total = 0
    for column in range(period):
        firsts = [c.glyphs(item["text"])[0] for item in laid[column::period] if item is not None]
        total += sum(firsts[one] == firsts[other] for one in range(len(firsts)) for other in range(one + 1, len(firsts)))
    return total


def blocks_dealt(items: list[dict], rng: random.Random) -> list[dict]:
    """
    Mark groups dealt among the group places, runs of words among the run places; the ring keeps its first kind.
    """
    runs: list[list[dict]] = []
    for item in items:
        if runs and runs[-1][0]["kind"] == item["kind"]:
            runs[-1].append(item)
        else:
            runs.append([item])
    marks = [run for run in runs if run[0]["kind"] == "mark"]
    words = [run for run in runs if run[0]["kind"] == "word"]
    rng.shuffle(marks)
    rng.shuffle(words)
    marks_left, words_left = iter(marks), iter(words)
    return [item for run in runs for item in (next(marks_left) if run[0]["kind"] == "mark" else next(words_left))]


def table(laid: list[dict | None], period: int) -> None:
    for start in range(0, len(laid), period):
        print("      " + " ".join(f"{'|' if item is None else item['text']:>9}" + ("*" if item is not None and item["kind"] == "mark" else " ") for item in laid[start : start + period]))


def main() -> None:
    rng = random.Random(SEED)
    for ring in (1, 3, 4):
        items = c.RINGS[ring]
        quarter = QUARTER[ring]
        for bar in (True, False):
            laid = cells(items, bar)
            print(f"ring{ring}, {len(items)} items, start bar {'as a cell' if bar else 'not counted'}, quarters of {quarter} cells (* = mark):")
            table(laid, quarter)
            for name, measure in (("marks", marks_score), ("first", first_score)):
                real = measure(laid, quarter)
                others = {period: measure(laid, period) for period in range(5, 27)}
                expected = {period: 0.0 for period in others}
                above = sum(value >= real for period, value in others.items() if period != quarter)
                dealt = [measure(cells(blocks_dealt(items, rng), bar), quarter) for _ in range(DRAWS)]
                line = f"   {name}: {real} at period {quarter}; other periods 5..26: " + " ".join(f"{period}:{value}" for period, value in others.items()) + f"; block deal: mean {sum(dealt) / DRAWS:.2f}, share of deals with at least as many {sum(draw >= real for draw in dealt) / DRAWS:.4f}"
                if name == "first":
                    anew = [measure(cells(c.dealt_ring(items, rng), bar), quarter) for _ in range(DRAWS)]
                    line += f"; items dealt within their kind: mean {sum(anew) / DRAWS:.2f}, share {sum(draw >= real for draw in anew) / DRAWS:.4f}"
                print(line)
                del expected, above
    laid = cells(c.RINGS[1], True)
    print("ring1 by cell of the quarter (bar as cell 0):")
    for column in range(13):
        print(f"   cell {column:2}: " + " | ".join("bar" if item is None else item["text"] + ("*" if item["kind"] == "mark" else "") for item in laid[column::13]))


if __name__ == "__main__":
    main()
