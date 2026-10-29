"""
The four procedures of the cracker 'zdroj', each one statistic with its nulls, run on the design blocks (rary,
qor), on the held-out blocks, or on planted leaves.

F1 copy    Every line is a stretch of ring 3 or ring 1 written again in the hand of the leaf: the best run of
           the line in order along the ring (clockwise or anticlockwise, gaps allowed), likeness L1 strict.
           Statistic: the sum over the lines of the better of the two rings.
F2 sign    The sign before the line, found in the row as drawn, gives four windows of ring 3 (from the sign
           clockwise to its next copy); the line is a clockwise run inside one of them. Statistic: the sum
           over the lines of the best of the four windows (a sign that is not in the row gives 0).
F3 block   All lines of a block read one window of seven neighbouring words of ring 3 in one direction.
           Statistic "sum": the sum over blocks of the best sum of the runs of the lines inside one window;
           "least": the same with the weakest line of the block in place of the sum (blocks of two lines or
           more). Likeness L2 graded.
F4 learned Lines with sign y under the transformation learned from f66r.50, lines with sign o under the
           transformation learned from the nine cells and f66r.51 (cells as groups): the best run on ring 3.
           Statistic: the sum over those lines.
Nulls      (a) the words of a line shuffled (F1: every line; F3: every line but the first of its block);
           (b) the signs dealt anew among the lines (F2, F4); (c) the words of the ring dealt anew among its
           word places (one deal serves all lines). Every share is the part of draws at least as high.
Planted    copy: every block reads a window of seven words of ring 3 (random start and direction), every
           line writes the first words of the window in the hand of the leaf (ey as edy, f as p, a start or
           an ending added, e doubled or halved) among filler words of the leaf, about 55 % of a line, and
           15 % of the written words are replaced by fillers (errors). sign: the same, the window being one
           of the four windows of the sign of the line. learned: every sign has its own change of five
           glyphs; block rary is written from the nine cells column by column, the other lines from random
           stretches; the transformations are learned from the planted block rary alone.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> design | heldout | split | plant
"""

from __future__ import annotations

import sys
import numpy as np
import zdroj_common as common
import design_first_look as first
from dataclasses import replace
from zdroj_transducer import Transformation
from zdroj_transducer import background_of

DRAWS = 1000
PLANT_DRAWS = 300
PLANTS = 20
SEED = 20261012
LEARNED_SKIP = 1.5
BLOCK_WINDOW = 7
KNOWN_BEFORE = ("f66r.63",)
STARTS = ("p", "y", "o", "qo", "d", "s", "yp")
ENDINGS = ("s", "y", "or", "l")
WRITTEN = 0.55
ERRORS = 0.15
CHANGED_GLYPHS = 5


def main() -> None:
    mode = sys.argv[1]
    lines = common.leaf_lines()
    design = [line for line in lines if line.design]
    held = [line for line in lines if not line.design]
    if mode == "design":
        print("DESIGN BLOCKS (rary, qor)")
        report_all(design, design, DRAWS)
    if mode == "heldout":
        print("HELD-OUT BLOCKS, all 27 lines")
        report_all(held, design, DRAWS, listing=True)
        print(f"\nHELD-OUT BLOCKS without {', '.join(KNOWN_BEFORE)} (its stretch was known before the design)")
        report_all([line for line in held if line.locus not in KNOWN_BEFORE], design, DRAWS)
    if mode == "split":
        print("HELD-OUT BLOCKS OF THE TRANSCRIPT OF REMOTEFOX (sals, dary, ykeol, saly; f66r.52, 53, 57 to 62)")
        report_all([line for line in held if line.reading == "transcript"], design, DRAWS)
        print("\nHELD-OUT BLOCKS READ BY THE PROJECT ONLY (f66r.63 to 81)")
        report_all([line for line in held if line.reading == "project"], design, DRAWS)
        print("\nTHE SAME WITHOUT f66r.63")
        report_all([line for line in held if line.reading == "project" and line.locus not in KNOWN_BEFORE], design, DRAWS)
    if mode == "plant":
        report_plants(lines)


def report_all(lines: list[common.Line], design: list[common.Line], draws: int, listing: bool = False) -> None:
    for name, shares in statistics(lines, design, draws).items():
        print(f"  {name}: " + "; ".join(f"{label} {value:.4f}" if label != "score" else f"score {value:.1f}" for label, value in shares.items()))
    if listing:
        list_lines(lines, draws)


def statistics(lines: list[common.Line], design: list[common.Line], draws: int, wanted: tuple[str, ...] = ("F1", "F2", "F3", "F4")) -> dict[str, dict[str, float]]:
    found: dict[str, dict[str, float]] = {}
    if "F1" in wanted:
        real, null_c, null_a = copy_statistic(lines, draws)
        found["F1 copy"] = {"score": real, "null c": common.share_at_least(null_c, real), "null a": common.share_at_least(null_a, real)}
    if "F2" in wanted:
        real, null_c, null_b = sign_statistic(lines, draws)
        found["F2 sign"] = {"score": real, "null c": common.share_at_least(null_c, real), "null b": common.share_at_least(null_b, real)}
    if "F3" in wanted:
        for kind, (real, null_c, null_a) in block_statistics(lines, draws).items():
            found[f"F3 block {kind}"] = {"score": real, "null c": common.share_at_least(null_c, real), "null a": common.share_at_least(null_a, real)}
    if "F4" in wanted:
        real, null_c, null_b, null_prior = learned_statistic(lines, learned_from(design), draws)
        found["F4 learned"] = {"score": real, "null c": common.share_at_least(null_c, real), "null b": common.share_at_least(null_b, real), "the same lines under the prior alone, null c": null_prior}
    return found


def copy_statistic(lines: list[common.Line], draws: int) -> tuple[float, np.ndarray, np.ndarray]:
    dealt = np.zeros(draws + 1)
    shuffled = np.zeros(draws + 1)
    for line in lines:
        tables = [common.gains([item["text"] for item in common.ring_words(name)], line.words, "L1", "strict") for name in ("ring3", "ring1")]
        dealt += np.maximum(*(common.run_scores(common.dealt_tables(table, draws, SEED + at)) for at, table in enumerate(tables)))
        shuffled += np.maximum(*(common.run_scores(common.shuffled_tables(table, draws, SEED + 7)) for table in tables))
    return float(dealt[0]), dealt[1:], shuffled[1:]


def sign_statistic(lines: list[common.Line], draws: int) -> tuple[float, np.ndarray, np.ndarray]:
    words = [item["text"] for item in common.ring_words("ring3")]
    by_place = np.zeros((len(lines), 18, draws + 1))
    for at, line in enumerate(lines):
        tables = common.dealt_tables(common.gains(words, line.words, "L1", "strict"), draws, SEED)
        for place in range(17):
            by_place[at, place] = window_scores(tables, place)

    places = np.array([common.ROW_PLACE.get(line.sign, 17) for line in lines])
    dealt = by_place[np.arange(len(lines)), places].sum(axis=0)
    generator = np.random.default_rng(SEED + 3)
    signs_dealt = np.array([by_place[np.arange(len(lines)), generator.permutation(places), 0].sum() for _ in range(draws)])
    return float(dealt[0]), dealt[1:], signs_dealt


def window_scores(tables: np.ndarray, place: int) -> np.ndarray:
    best = np.zeros(len(tables))
    for window in common.row_windows(place):
        if window:
            best = np.maximum(best, common.run_scores(tables[:, window, :], (1,), circular=False))
    return best


def block_statistics(lines: list[common.Line], draws: int) -> dict[str, tuple[float, np.ndarray, np.ndarray]]:
    words = [item["text"] for item in common.ring_words("ring3")]
    dealt = {"sum": np.zeros(draws + 1), "least": np.zeros(draws + 1)}
    shuffled = {"sum": np.zeros(draws + 1), "least": np.zeros(draws + 1)}
    for block in blocks_of(lines):
        tables = [common.gains(words, line.words, "L2", "graded") for line in block]
        for totals, drawn in ((dealt, [common.dealt_tables(table, draws, SEED) for table in tables]), (shuffled, [common.shuffled_tables(table, draws, SEED + 11 + at) if at else np.repeat(table[None], draws + 1, axis=0) for at, table in enumerate(tables)])):
            best = best_window(drawn)
            totals["sum"] += best["sum"]
            if len(block) >= 2:
                totals["least"] += best["least"]
    return {kind: (float(dealt[kind][0]), dealt[kind][1:], shuffled[kind][1:]) for kind in dealt}


def best_window(tables: list[np.ndarray]) -> dict[str, np.ndarray]:
    count = tables[0].shape[1]
    best = {"sum": np.zeros(len(tables[0])), "least": np.zeros(len(tables[0]))}
    for direction in (1, -1):
        for start in range(count):
            window = [(start + step) % count for step in range(BLOCK_WINDOW)]
            runs = np.array([common.run_scores(table[:, window, :], (direction,), circular=False) for table in tables])
            best["sum"] = np.maximum(best["sum"], runs.sum(axis=0))
            best["least"] = np.maximum(best["least"], runs.min(axis=0))
    return best


def blocks_of(lines: list[common.Line]) -> list[list[common.Line]]:
    """
    The lines by block; f66r.63 stands alone (the project gives it to saly, the transcript ends saly before it).
    """
    blocks: dict[str, list[common.Line]] = {}
    for line in lines:
        blocks.setdefault(line.block if line.reading == "transcript" or line.locus != "f66r.63" else "saly/63", []).append(line)
    return list(blocks.values())


def learned_from(design: list[common.Line]) -> dict[str, Transformation]:
    """
    The transformations of the signs y and o learned from block rary (the nine cells of ring 3 from its start
    bar, cells as groups, against the line column by column), and the prior.
    """
    by_locus = {line.locus: line for line in design}
    background = background_of([word for line in design for word in line.words] + [item["text"] for name in ("ring1", "ring3", "ring4") for item in common.ring_words(name)])
    cells = first.cells_from(common.ring_items("ring3"), 0, 1, "groups")
    learned = {"prior": Transformation(background)}
    for sign, locus in (("y", "f66r.50"), ("o", "f66r.51")):
        learned[sign] = Transformation(background).learn([(cell[0], word) for cell, word in zip(cells, by_locus[locus].words) if len(cell) == 1 and len(common.glyphs(cell[0])) >= 3])
    return learned


def learned_statistic(lines: list[common.Line], learned: dict[str, Transformation], draws: int) -> tuple[float, np.ndarray, np.ndarray, float]:
    words = [item["text"] for item in common.ring_words("ring3")]
    runs = {name: [common.run_scores(common.dealt_tables(learned_gains(transformation, words, line.words), draws, SEED), skip=LEARNED_SKIP) for line in lines] for name, transformation in learned.items()}
    signed = [at for at, line in enumerate(lines) if line.sign in ("y", "o")]
    if not signed:
        return 0.0, np.zeros(draws), np.zeros(draws), 1.0

    dealt = sum(runs[lines[at].sign][at] for at in signed)
    prior = sum(runs["prior"][at] for at in signed)
    generator = np.random.default_rng(SEED + 5)
    signs = [lines[at].sign for at in signed]
    signs_dealt = np.empty(draws)
    for draw in range(draws):
        chosen = generator.choice(len(lines), size=len(signed), replace=False)
        signs_dealt[draw] = sum(runs[sign][at][0] for sign, at in zip(signs, chosen))
    return float(dealt[0]), dealt[1:], signs_dealt, common.share_at_least(prior[1:], prior[0])


def learned_gains(transformation: Transformation, cells: list[str], words: list[str]) -> np.ndarray:
    return np.array([[max(0.0, transformation.score(cell, word)) for word in words] for cell in cells])


def list_lines(lines: list[common.Line], draws: int) -> None:
    print("  lines whose run a dealt ring gives in at most 5 % (F1, each ring by itself):")
    for line in lines:
        for name in ("ring3", "ring1"):
            words = common.ring_words(name)
            table = common.gains([item["text"] for item in words], line.words, "L1", "strict")
            dealt = common.run_scores(common.dealt_tables(table, draws, SEED))
            share = common.share_at_least(dealt[1:], dealt[0])
            if dealt[0] > 0 and share <= 0.05:
                _, direction, pairs = common.run_pairs(table)
                print(f"    {line.locus} sign {line.sign:<4} block {line.block:<7} {name} {'cw ' if direction == 1 else 'acw'} run {dealt[0]:5.1f} null c {share:6.4f}  " + "; ".join(f"{words[place]['text']}>{line.words[word]}" for place, word in pairs))


def report_plants(lines: list[common.Line]) -> None:
    design = [line for line in lines if line.design]
    held = [line for line in lines if not line.design and line.locus not in KNOWN_BEFORE]
    fillers = [word for line in lines for word in line.words]
    found: dict[str, list[dict[str, float]]] = {}
    for number in range(PLANTS):
        generator = np.random.default_rng(SEED + 100 + number)
        copied = planted_copy(lines, fillers, generator, by_sign=False)
        by_sign = planted_copy(lines, fillers, generator, by_sign=True)
        changed = planted_changes(lines, fillers, generator)
        for name, planted, wanted in (("copy", copied, ("F1", "F3")), ("sign", by_sign, ("F1", "F2")), ("learned", changed, ("F4",))):
            mine = statistics([line for line in planted if line.locus in {held_line.locus for held_line in held}], [line for line in planted if line.design], PLANT_DRAWS, wanted)
            for statistic, shares in mine.items():
                found.setdefault(f"planted {name}: {statistic}", []).append(shares)
    print(f"PLANTED LEAVES ({PLANTS} of each kind, held-out lines only, {PLANT_DRAWS} draws; found = share at most 0.01)")
    for name, results in found.items():
        for label in results[0]:
            if label == "score":
                continue

            values = [result[label] for result in results]
            print(f"  {name:<34} {label:<44} found {sum(value <= 0.01 for value in values):>2} of {len(values)}; median share {float(np.median(values)):.4f}")


def planted_copy(lines: list[common.Line], fillers: list[str], generator: np.random.Generator, by_sign: bool) -> list[common.Line]:
    ring = [item["text"] for item in common.ring_words("ring3")]
    planted: list[common.Line] = []
    windows: dict[str, list[str]] = {}
    for line in lines:
        if line.block not in windows:
            start, direction = int(generator.integers(len(ring))), int(generator.choice((1, -1)))
            windows[line.block] = [ring[(start + direction * step) % len(ring)] for step in range(BLOCK_WINDOW)]
        window = windows[line.block]
        if by_sign and line.sign in common.ROW_PLACE:
            window = [ring[at] for at in common.row_windows(common.ROW_PLACE[line.sign])[int(generator.integers(4))]]
        planted.append(written_line(line, window, fillers, generator, lambda word: word))
    return planted


def planted_changes(lines: list[common.Line], fillers: list[str], generator: np.random.Generator) -> list[common.Line]:
    ring = [item["text"] for item in common.ring_words("ring3")]
    common_glyphs = ["o", "e", "d", "a", "k", "y", "l", "r", "ch", "t", "s", "n"]
    changes: dict[str, dict[str, str]] = {}
    planted: list[common.Line] = []
    cells = first.cells_from(common.ring_items("ring3"), 0, 1, "groups")
    for line in lines:
        if line.sign not in changes:
            before = list(generator.choice(common_glyphs, size=CHANGED_GLYPHS, replace=False))
            changes[line.sign] = {glyph: str(generator.choice([other for other in common_glyphs if other != glyph])) for glyph in before}
        change = changes[line.sign]
        rewrite = lambda word, change=change: "".join(change.get(glyph, glyph) for glyph in common.glyphs(word))
        if line.block == "rary":
            words = [hand_of_leaf(rewrite(cell[0]), generator) if len(cell) == 1 and len(common.glyphs(cell[0])) >= 3 else str(generator.choice(fillers)) for cell in cells[: len(line.words)]]
            planted.append(replace(line, words=[word if generator.random() >= ERRORS else str(generator.choice(fillers)) for word in words]))
            continue

        start = int(generator.integers(len(ring)))
        planted.append(written_line(line, [ring[(start + step) % len(ring)] for step in range(BLOCK_WINDOW)], fillers, generator, rewrite))
    return planted


def written_line(line: common.Line, window: list[str], fillers: list[str], generator: np.random.Generator, rewrite) -> common.Line:
    """
    A line of the same length: the first words of the window in order among fillers, with errors.
    """
    count = len(line.words)
    written = min(len(window), max(1, round(WRITTEN * count)))
    places = sorted(generator.choice(count, size=written, replace=False))
    words = [str(generator.choice(fillers)) for _ in range(count)]
    for place, word in zip(places, window):
        if generator.random() >= ERRORS:
            words[place] = hand_of_leaf(rewrite(word), generator)
    return replace(line, words=words, columns=[[word] for word in words])


def hand_of_leaf(word: str, generator: np.random.Generator) -> str:
    signs = ["p" if sign == "f" else sign for sign in common.glyphs(word)]
    if signs[-2:] == ["e", "y"] and generator.random() < 0.7:
        signs[-2:] = ["e", "d", "y"]
    if generator.random() < 0.3:
        signs = [sign for at, sign in enumerate(signs) if not (sign == "e" and at and signs[at - 1] == "e")] if "e" in signs and generator.random() < 0.5 else [again for sign in signs for again in ((sign, sign) if sign == "e" else (sign,))]
    if generator.random() < 0.35:
        signs = [str(generator.choice(STARTS))] + signs
    if generator.random() < 0.2:
        signs = signs + [str(generator.choice(ENDINGS))]
    return "".join(signs)


if __name__ == "__main__":
    main()
