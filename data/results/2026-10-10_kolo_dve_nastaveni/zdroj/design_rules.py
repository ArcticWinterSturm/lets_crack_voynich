"""
Design phase, part two, blocks rary and qor only: can a transformation fixed by the sign be learned, does the
sign fix the place, and do the lines of a block read one stretch?

Learned    The transformation of sign y from the pairs of the run of f66r.50 on ring 3, the transformation of
           sign o from the nine cells against f66r.51 column by column (cells as groups and as words).
Leave one  Is the relation of cells and words regular? Every pair scored by the transformation learned from
           the other pairs of the line; null (a): the words of the line shuffled among the columns.
Search     Lines f66r.54 (y) and f66r.56 (o): the best run on ring 3 and ring 1 under the transformation of
           their sign, under the prior alone and under the transformation of the other sign; null (c).
Windows    The sign in the row as drawn gives four windows of ring 3 (from the sign to its next copy);
           the best clockwise run inside a window; how the other 16 places of the row would do.
Block      One window of seven neighbouring words of ring 3 and one direction for all lines of a block:
           the sum of their runs inside it, the best window; null (c).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy as np
import zdroj_common as common
import design_first_look as first
from zdroj_transducer import Transformation
from zdroj_transducer import background_of

DRAWS = 1000
SEED = 20261011
LEARNED_SKIP = 1.5
BLOCK_WINDOW = 7
BLOCK_LIKENESSES = (("L1", "strict"), ("L1", "graded"), ("L2", "graded"))


def main() -> None:
    lines = {line.locus: line for line in common.leaf_lines() if line.design}
    background = background_of([word for line in lines.values() for word in line.words] + [item["text"] for name in ("ring1", "ring3", "ring4") for item in common.ring_words(name)])
    variants = 0

    print("LEAVE ONE OUT: IS THE RELATION OF THE NINE CELLS AND THE LINE REGULAR?")
    for locus in ("f66r.50", "f66r.51"):
        for kind in ("groups", "words"):
            variants += 1
            report_leave_one_out(lines[locus], kind, background)

    print("\nLEARNED TRANSFORMATIONS")
    learned = learned_transformations(lines, background)
    for name, transformation in learned.items():
        print(f"  {name}: {transformation.rules()}")

    print("\nSEARCH UNDER A LEARNED TRANSFORMATION (design lines)")
    for locus, own in (("f66r.50", "y"), ("f66r.51", "o groups"), ("f66r.54", "y"), ("f66r.56", "o groups"), ("f66r.56", "o words")):
        for name in ("ring3", "ring1"):
            for used in dict.fromkeys((own, "prior", "o groups" if own == "y" else "y")):
                variants += 1
                report_search(lines[locus], name, used, learned[used])

    print("\nWINDOWS OF THE SIGN IN THE ROW (ring 3 as drawn, clockwise, L1 strict)")
    for line in lines.values():
        variants += 1
        report_windows(line)

    print("\nONE WINDOW FOR ALL LINES OF A BLOCK (ring 3)")
    for block in common.DESIGN_BLOCKS:
        for form, weighing in BLOCK_LIKENESSES:
            variants += 1
            report_block([line for line in lines.values() if line.block == block], form, weighing)
    print(f"\nvariants in this script: {variants}")


def report_leave_one_out(line: common.Line, kind: str, background: dict[str, float]) -> None:
    cells = first.cells_from(common.ring_items("ring3"), 0, 1, kind)[: len(line.words)]
    generator = np.random.default_rng(SEED)
    orders = [list(range(len(line.words)))] + [list(generator.permutation(len(line.words))) for _ in range(DRAWS)]
    held = np.empty(len(orders))
    plain = np.empty(len(orders))
    prior = Transformation(background)
    for draw, order in enumerate(orders):
        pairs = [(cell[0], line.words[column]) for cell, column in zip(cells, order) if len(cell) == 1 and len(common.glyphs(cell[0])) >= 3]
        held[draw] = sum(Transformation(background).learn(pairs[:at] + pairs[at + 1 :]).score(*pairs[at]) for at in range(len(pairs)))
        plain[draw] = sum(prior.score(*pair) for pair in pairs)
    print(f"  {line.locus} sign {line.sign}  cells as {kind:<6}: left-out pairs {held[0]:7.1f} (null a {common.share_at_least(held[1:], held[0]):6.4f}, shuffled mean {held[1:].mean():6.1f});  prior alone {plain[0]:7.1f} (null a {common.share_at_least(plain[1:], plain[0]):6.4f}, shuffled mean {plain[1:].mean():6.1f})")


def learned_transformations(lines: dict[str, common.Line], background: dict[str, float]) -> dict[str, Transformation]:
    words = common.ring_words("ring3")
    opening = lines["f66r.50"]
    _, _, run = common.run_pairs(common.gains([item["text"] for item in words], opening.words, "L1", "strict"), (1,))
    learned = {"prior": Transformation(background), "y": Transformation(background).learn([(words[place]["text"], opening.words[word]) for place, word in run])}
    for kind in ("groups", "words"):
        cells = first.cells_from(common.ring_items("ring3"), 0, 1, kind)[: len(lines["f66r.51"].words)]
        learned[f"o {kind}"] = Transformation(background).learn([(cell[0], word) for cell, word in zip(cells, lines["f66r.51"].words) if len(cell) == 1 and len(common.glyphs(cell[0])) >= 3])
    return learned


def learned_gains(transformation: Transformation, cells: list[str], words: list[str]) -> np.ndarray:
    return np.array([[max(0.0, transformation.score(cell, word)) for word in words] for cell in cells])


def report_search(line: common.Line, name: str, used: str, transformation: Transformation) -> None:
    words = common.ring_words(name)
    table = learned_gains(transformation, [item["text"] for item in words], line.words)
    dealt = common.run_scores(common.dealt_tables(table, DRAWS, SEED), skip=LEARNED_SKIP)
    _, direction, pairs = common.run_pairs(table, skip=LEARNED_SKIP)
    shown = "; ".join(f"{words[place]['text']}>{line.words[word]}" for place, word in pairs)
    print(f"  {line.locus} sign {line.sign} {name} under {used:<8}: run {dealt[0]:6.1f} {'cw ' if direction == 1 else 'acw'} null c {common.share_at_least(dealt[1:], dealt[0]):6.4f}   {shown}")


def report_windows(line: common.Line) -> None:
    words = common.ring_words("ring3")
    tables = common.dealt_tables(common.gains([item["text"] for item in words], line.words, "L1", "strict"), DRAWS, SEED)
    by_place = np.array([window_scores(tables, place) for place in range(17)])
    if line.sign not in common.ROW_PLACE:
        print(f"  {line.locus} sign {line.sign}: not in the row")
        return

    own = by_place[common.ROW_PLACE[line.sign]]
    others = by_place[:, 0]
    print(f"  {line.locus} sign {line.sign}: best window {own[0]:5.1f}; dealt rings as good {common.share_at_least(own[1:], own[0]):6.4f}; row places that do as well {int((others >= own[0] - 1e-9).sum())} of 17; best place gives {others.max():5.1f}")


def window_scores(tables: np.ndarray, place: int) -> np.ndarray:
    """
    The best clockwise run inside one of the four windows of a row place, for every table.
    """
    best = np.zeros(len(tables))
    for window in common.row_windows(place):
        if window:
            best = np.maximum(best, common.run_scores(tables[:, window, :], (1,), circular=False))
    return best


def report_block(lines: list[common.Line], form: str, weighing: str) -> None:
    count = len(common.ring_words("ring3"))
    total, found = block_scores(lines, form, weighing)
    start, direction = found
    words = common.ring_words("ring3")
    window = " ".join(words[(start + step) % count]["text"] for step in range(BLOCK_WINDOW))
    print(f"  block {lines[0].block} {form} {weighing:<6}: sum of runs in one window {total[0]:5.1f} ({'cw' if direction == 1 else 'acw'} in [{window}]); dealt rings as good {common.share_at_least(total[1:], total[0]):6.4f}")


def block_scores(lines: list[common.Line], form: str, weighing: str, name: str = "ring3", draws: int = DRAWS) -> tuple[np.ndarray, tuple[int, int]]:
    """
    For every dealt ring the best sum, over one window and one direction, of the runs of the lines of a block.
    """
    words = common.ring_words(name)
    tables = [common.dealt_tables(common.gains([item["text"] for item in words], line.words, form, weighing), draws, SEED) for line in lines]
    best = np.zeros(draws + 1)
    found = (0, 1)
    for direction in (1, -1):
        for start in range(len(words)):
            window = [(start + step) % len(words) for step in range(BLOCK_WINDOW)]
            total = sum(common.run_scores(table[:, window, :], (direction,), circular=False) for table in tables)
            if total[0] > best[0]:
                found = (start, direction)
            best = np.maximum(best, total)
    return best, found


if __name__ == "__main__":
    main()
