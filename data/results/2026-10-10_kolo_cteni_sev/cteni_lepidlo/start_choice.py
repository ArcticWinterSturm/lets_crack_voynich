"""
What decides the start inside one cell of the seam table, and what of the seam is left in the rest.

A. The seam cut in two. The last glyph of a word against the pair (start, first glyph of the rest) of the next
   word; that splits exactly into what it says about the first glyph of the rest (the seam that stays when the
   glue is off) and what it then says about the start (the glue proper). Bits over the same with the words of
   every line in shuffled order.
B. The seam that stays, as a table: after this end, how many times more often than after any end the next
   rest begins with this glyph (form 'clean', hands 2 and 3, and hand 1).
C. Inside one cell (same end, same first glyph of the rest) the written start against four things a reader
   could also look at: the tail of the word before (dy, y, aiin, ol ... instead of its last glyph alone), the
   start of the word before, the place of the word in its line (first, second or last third), and the line
   itself. For the first three: bits over the starts dealt anew inside the cell. For the line: of all pairs of
   words that stand in one line and in one cell, the share with the same start, next to the same share with
   the starts dealt anew among the words of the same cell on the same PAGE (so a page that likes qo does not
   count as a line that likes qo).

Text     Every hand in every one of the six forms of the corpus, free variants merged. Pairs inside a line,
         both words longer than one glyph.
Not done No planted control. SHUFFLES deals for every number.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > start_choice_run.txt
"""

from __future__ import annotations

import glue
import corpus
import random
import metrics
import word_parts
from seam_left import mutual
from collections import Counter

HANDS = ("1", "2", "3")
SHUFFLES = 20
SEED = 20261011
ENDS = ("y", "n", "r", "l", "o", "s", "d")
FIRSTS = ("ch", "k", "p", "ckh", "a", "o", "l", "r", "e", "d", "y")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(SEED)
    print("########## A. the seam cut in two: bits over shuffled lines")
    print(f"{'corpus':9} {'hand':4} | {'end -> (start, first of rest)':>29} | {'end -> first of rest':>21} | {'end -> start, first known':>26} | share left in the rest")
    for stack, layers in metrics.STACKS.items():
        for hand in HANDS:
            lines = [line for page in pages_of(layers, hand).values() for line in page]
            real = two_parts(lines)
            dealt = [two_parts([rng.sample(line, len(line)) for line in lines]) for _ in range(SHUFFLES)]
            over = [value - sum(values) / SHUFFLES for value, values in zip(real, zip(*dealt))]
            print(f"{stack:9} {hand:4} | {over[0]:29.3f} | {over[1]:21.3f} | {over[2]:26.3f} | {over[1] / over[0]:.0%}")

    print("\n########## B. the seam that stays: after this end, the next REST begins with this glyph this many times more often than after any end")
    for hands in ("23", "1"):
        lines = [line for page in pages_of(metrics.STACKS["clean"], hands).values() for line in page]
        pairs = Counter()
        for line in lines:
            for before, word in zip(line, line[1:]):
                if len(before) > 1 and len(word) > 1:
                    pairs[before[-1], glue.shape(word)[1]] += 1
        total = sum(pairs.values())
        ends, firsts = Counter(), Counter()
        for (end, first), times in pairs.items():
            ends[end] += times
            firsts[first] += times
        print(f"\n   hands {hands}, {total} pairs; share of all rests: " + "  ".join(f"{first} {firsts[first] / total:.0%}" for first in FIRSTS))
        print("   end  pairs " + "".join(f"{first:>7}" for first in FIRSTS))
        for end in ENDS:
            print(f"   -{end:3} {ends[end]:5} " + "".join(f"{pairs[end, first] * total / (ends[end] * firsts[first]):7.2f}" if ends[end] and firsts[first] else f"{'.':>7}" for first in FIRSTS))

    print("\n########## C. what else the start follows inside one cell: bits over starts dealt anew in the cell; and lines")
    print(f"{'corpus':9} {'hand':4} {'words':>6} | {'tail before':>11} | {'start before':>12} | {'third of line':>13} | same start in one line and cell: real, dealt on the page, pairs")
    for stack, layers in metrics.STACKS.items():
        for hand in HANDS:
            rows = rows_of(pages_of(layers, hand))
            real = follows(rows)
            dealt = [follows(dealt_in(rows, rng, by_page=False)) for _ in range(SHUFFLES)]
            over = [value - sum(values) / SHUFFLES for value, values in zip(real, zip(*dealt))]
            same, pairs = agreement(rows)
            on_page = [agreement(dealt_in(rows, rng, by_page=True))[0] for _ in range(SHUFFLES)]
            mean = sum(on_page) / SHUFFLES
            spread = (sum((value - mean) ** 2 for value in on_page) / SHUFFLES) ** 0.5
            print(f"{stack:9} {hand:4} {len(rows):6} | {over[0]:+11.3f} | {over[1]:+12.3f} | {over[2]:+13.3f} | {same:.3f}  {mean:.3f} +- {spread:.3f}  {pairs}")


def pages_of(layers: tuple[str, ...], hands: str) -> dict[str, list[list[Word]]]:
    """
    The lines of the text of paragraphs by page, free variants merged.
    """
    pages: dict[str, list[list[Word]]] = {}
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for line in paragraph:
            words = [word for token in line for word in corpus.words_of(token, layers + ("merged",))]
            if words:
                pages.setdefault(line[0].page, []).append(words)
    return pages


def two_parts(lines: list[list[Word]]) -> tuple[float, float, float]:
    both, firsts = Counter(), Counter()
    by_first: dict[str, Counter] = {}
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            start, first = glue.shape(word)
            both[before[-1], (start, first)] += 1
            firsts[before[-1], first] += 1
            by_first.setdefault(first, Counter())[before[-1], start] += 1
    total = sum(both.values())
    given = sum(sum(seen.values()) / total * mutual(seen) for seen in by_first.values())
    return mutual(both), mutual(firsts), given


def rows_of(pages: dict[str, list[list[Word]]]) -> list[Row]:
    rows = []
    for page, lines in pages.items():
        for number, line in enumerate(lines):
            for place, (before, word) in enumerate(zip(line, line[1:]), 1):
                if len(before) < 2 or len(word) < 2:
                    continue

                start, first = glue.shape(word)
                cut = glue.cut_rest("".join(word_parts.split(before)[1] + word_parts.split(before)[2]))
                tail = ("e" if cut[1] else "") + cut[2] if cut else "?"
                third = min(2, place * 3 // len(line))
                rows.append(Row((before[-1], first), start, tail, glue.shape(before)[0], third, page, (page, number)))
    return rows


def follows(rows: list[Row]) -> tuple[float, float, float]:
    tails, starts, thirds = {}, {}, {}
    for row in rows:
        tails.setdefault(row.cell, Counter())[row.start, row.tail] += 1
        starts.setdefault(row.cell, Counter())[row.start, row.start_before] += 1
        thirds.setdefault(row.cell, Counter())[row.start, row.third] += 1
    total = len(rows)
    return tuple(sum(sum(seen.values()) / total * mutual(seen) for seen in by_cell.values()) for by_cell in (tails, starts, thirds))


def dealt_in(rows: list[Row], rng: random.Random, by_page: bool) -> list[Row]:
    groups: dict[tuple, list[str]] = {}
    for row in rows:
        groups.setdefault((row.cell, row.page if by_page else None), []).append(row.start)
    for starts in groups.values():
        rng.shuffle(starts)
    taken = Counter()
    out = []
    for row in rows:
        key = (row.cell, row.page if by_page else None)
        out.append(Row(row.cell, groups[key][taken[key]], row.tail, row.start_before, row.third, row.page, row.line))
        taken[key] += 1
    return out


def agreement(rows: list[Row]) -> tuple[float, int]:
    """
    Of all pairs of words in one line and one cell, the share with the same start.
    """
    by_line: dict[tuple, Counter] = {}
    for row in rows:
        by_line.setdefault((row.line, row.cell), Counter())[row.start] += 1
    same = pairs = 0
    for seen in by_line.values():
        count = sum(seen.values())
        pairs += count * (count - 1) // 2
        same += sum(times * (times - 1) // 2 for times in seen.values())
    return (same / pairs if pairs else 0.0), pairs


class Row:
    def __init__(self, cell: tuple[str, str], start: str, tail: str, start_before: str, third: int, page: str, line: tuple) -> None:
        self.cell, self.start, self.tail, self.start_before, self.third, self.page, self.line = cell, start, tail, start_before, third, page, line


if __name__ == "__main__":
    main()
