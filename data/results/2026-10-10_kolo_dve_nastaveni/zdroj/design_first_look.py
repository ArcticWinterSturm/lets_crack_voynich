"""
Design phase, blocks rary and qor only: are the lines f66r.50 and f66r.51 renderings of the same nine cells
of ring 3, and does any design line carry a stretch of a text ring?

Nine cells  The first nine cells of ring 3 clockwise from its start bar, three ways of counting a cell:
            groups (neighbouring marks are one cell), words (marks skipped), items (every item a cell).
            Score: the sum over the nine columns of the likeness of cell and word (a mark cell weighs 0).
Null (a)    The words of the line in every other order among the nine columns (all 9! orders).
Null (c)    The words of ring 3 dealt anew among its word places: the same place, and the best place of
            the dealt ring (any start, clockwise or anticlockwise) against the best place of the real one.
Runs        For each design line and each ring the best run in order with gaps (see zdroj_common), with
            null (c) and with null (a) (the words of the line shuffled).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import itertools
import numpy as np
import zdroj_common as common

RINGS = ("ring3", "ring1", "ring4")
LIKENESSES = (("L1", "strict"), ("L1", "graded"), ("L2", "strict"), ("L2", "graded"), ("raw", "strict"), ("raw", "graded"))
CELL_KINDS = ("groups", "words", "items")
DRAWS = 1000
SEED = 20261010


def main() -> None:
    lines = [line for line in common.leaf_lines() if line.design]
    variants = 0
    print("NINE CELLS OF RING 3 FROM THE START BAR, COLUMN BY COLUMN")
    for kind in CELL_KINDS:
        print(f"  cells as {kind}: " + " | ".join(" ".join(cell) for cell in cells_from(common.ring_items("ring3"), 0, 1, kind)[:9]))
    for line in lines[:2]:
        print(f"\n  line {line.locus} sign {line.sign}: {' '.join(line.words)}")
        for kind in CELL_KINDS:
            for form, weighing in LIKENESSES:
                variants += 1
                report_nine_cells(line, kind, form, weighing)

    print("\nBEST RUN IN ORDER WITH GAPS, EVERY DESIGN LINE AGAINST EVERY RING")
    for line in lines:
        print(f"\n  line {line.locus} sign {line.sign}: {' '.join(line.words)}")
        for name in RINGS:
            for form, weighing in LIKENESSES[:5]:
                for direction in (1, -1):
                    variants += 1
                    report_run(line, name, form, weighing, direction)
    print(f"\nvariants in this script: {variants}")


def report_nine_cells(line: common.Line, kind: str, form: str, weighing: str) -> None:
    items = common.ring_items("ring3")
    count = len(line.words)
    real = column_score(cells_from(items, 0, 1, kind)[:count], line.words, form, weighing)
    table = np.array([[cell_likeness(cell, word, form, weighing) for word in line.words] for cell in cells_from(items, 0, 1, kind)[:count]])
    orders = np.array(list(itertools.permutations(range(count))))
    shuffled = table[np.arange(count), orders].sum(axis=1)
    generator = np.random.default_rng(SEED)
    same_place = np.empty(DRAWS)
    best_place = np.empty(DRAWS)
    for draw in range(DRAWS):
        dealt = dealt_ring(items, generator)
        same_place[draw] = column_score(cells_from(dealt, 0, 1, kind)[:count], line.words, form, weighing)
        best_place[draw] = best_column_score(dealt, line.words, kind, form, weighing)[0]
    best, start, direction = best_column_score(items, line.words, kind, form, weighing)
    per_column = " ".join(f"{value:.1f}" for value in np.diag(table))
    print(f"    {kind:<6} {form:<3} {weighing:<6} score {real:5.1f} [{per_column}]  null a {common.share_at_least(shuffled, real):6.4f}  null c same place {common.share_at_least(same_place, real):6.4f}" f"  | best place of the real ring {best:5.1f} (start item {start}, {'cw' if direction == 1 else 'acw'}), dealt rings as good {common.share_at_least(best_place, best):6.4f}")


def report_run(line: common.Line, name: str, form: str, weighing: str, direction: int) -> None:
    words = common.ring_words(name)
    table = common.gains([item["text"] for item in words], line.words, form, weighing)
    dealt = common.run_scores(common.dealt_tables(table, DRAWS, SEED), (direction,))
    real = dealt[0]
    if real <= 0:
        return

    share_c = common.share_at_least(dealt[1:], real)
    if share_c > 0.1:
        return

    shuffled = common.run_scores(common.shuffled_tables(table, DRAWS, SEED + 1), (direction,))
    share_a = common.share_at_least(shuffled[1:], real)
    _, _, pairs = common.run_pairs(table, (direction,))
    shown = "; ".join(f"{words[place]['text']}>{line.words[word]}" for place, word in pairs)
    print(f"    {name} {form:<3} {weighing:<6} {'cw ' if direction == 1 else 'acw'} run {real:5.1f}  null c {share_c:6.4f}  null a {share_a:6.4f}   {shown}")


def cells_from(items: list[dict], start: int, direction: int, kind: str) -> list[tuple[str, ...]]:
    """
    The cells of a ring from an item on, once around: each cell the texts of its items, a word cell one text.
    """
    around = [items[(start + direction * step) % len(items)] for step in range(len(items))]
    if kind == "words":
        return [(item["text"],) for item in around if common.is_word(item)]

    if kind == "items":
        return [(item["text"],) for item in around]

    cells: list[tuple[str, ...]] = []
    marks: list[str] = []
    for item in around:
        if common.is_word(item):
            if marks:
                cells.append(tuple(marks))
                marks = []
            cells.append((item["text"],))
            continue

        marks.append(item["text"])
    if marks:
        cells.append(tuple(marks))
    return cells


def cell_likeness(cell: tuple[str, ...], word: str, form: str, weighing: str) -> float:
    if len(cell) != 1:
        return 0.0

    return common.text_likeness(cell[0], word, form, weighing)


def column_score(cells: list[tuple[str, ...]], words: list[str], form: str, weighing: str) -> float:
    return sum(cell_likeness(cell, word, form, weighing) for cell, word in zip(cells, words))


def best_column_score(items: list[dict], words: list[str], kind: str, form: str, weighing: str) -> tuple[float, int, int]:
    found = (-1.0, 0, 1)
    for direction in (1, -1):
        for start in range(len(items)):
            cells = cells_from(items, start, direction, kind)[: len(words)]
            score = column_score(cells, words, form, weighing)
            if score > found[0]:
                found = (score, start, direction)
    return found


def dealt_ring(items: list[dict], generator: np.random.Generator) -> list[dict]:
    """
    The ring with its words dealt anew among word places and its marks among mark places.
    """
    words = [item for item in items if common.is_word(item)]
    marks = [item for item in items if not common.is_word(item)]
    word_order = iter(generator.permutation(len(words)))
    mark_order = iter(generator.permutation(len(marks)))
    return [words[next(word_order)] if common.is_word(item) else marks[next(mark_order)] for item in items]


if __name__ == "__main__":
    main()
