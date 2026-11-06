"""
Does one turn of the inner disc per line (or per paragraph) spell the words of the line from pieces of one line each?

Question  ring1_splice.py: with a turn free for every word, any piece of the outer disc lines up with any piece of the
          inner one, so how many words a form spells is the wheel's stock of pieces, not its geometry. If the inner
          disc (rings 3+4, discs 12|34) stands still while a line is written, the words of the line must share a turn.
Measure   per word and turn k of 68 (k clicks of the row, 360/68 degrees each; the quarters are k = 17, 34, 51): does a
          placement of the form (one ruler or thread, 1 to 3 pieces) spell it with the inner disc turned by k? A
          placement inside one disc does not depend on the turn and fits every k. Per line: the best k and the share
          of the line's words it spells; the page's score is the mean of those shares over lines (and over paragraphs).
          Forms F3 (any 1-3 pieces) and F2 (ring-1 left part + 1-2 pieces of rings 2-4).
Null      (a) the dealt wheel (ring1_splice.dealt_wheel, items of every ring dealt among its places), --draws draws;
          (b) the words dealt among the lines of the page (line lengths kept), --deals deals, on the true wheel.
Control   a plant written line by line under one turn each: every word a ring 1-2 piece and a ring 3-4 piece the same
          line cuts at a random angle (form F3 across the discs). It must score above both nulls on the true wheel.
Merges    the wheel's units and readings as box.wheel.compose.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_turn.py --workers 2 > results/<dir>/line_turn_run.txt
"""

from __future__ import annotations

import random
import argparse
import multiprocessing

import numpy as np

from box import sources
from box.wheel import disc
from box.wheel import compose
from box.wheel.__main__ import word_readings
from analysis.kolo import ring1_splice as rs

LAYOUT = "12|34"
TURNS = 68
CLICK = 360 / TURNS
FORMS = {"F3": rs.is_f3, "F2": rs.is_f2}
SEED = 5802
PREDICTION = """\
Plant: line score near 1.0 on the true wheel, clearly above the words dealt among lines and above the dealt wheels.
f58r: if a line is written under one turn of the inner disc, its score on the true wheel is above both nulls."""

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    page = sources.page(args.page)
    print(sources.banner(page), flush=True)
    print(PREDICTION, flush=True)
    lines = [[w.written for w in line] for paragraph in page[0].paragraphs for line in paragraph]
    paragraph_of = [k for k, paragraph in enumerate(page[0].paragraphs) for _ in paragraph]
    true_wheel = disc.Wheel(discs=LAYOUT)
    plant = plant_lines(true_wheel, [len(line) for line in lines], SEED)
    texts = {"text": [[word_readings(w) for w in line] for line in lines], "plant": plant}
    print(
        f"\n{args.page}: {len(lines)} lines, {sum(map(len, lines))} words; layout {LAYOUT}; {TURNS} turns\n", flush=True
    )

    wheels = [None] + list(range(args.draws))
    with multiprocessing.Pool(args.workers, initializer=init_worker, initargs=(texts,)) as pool:
        fits = dict(pool.imap_unordered(fits_of_wheel, wheels))

    rng = random.Random(SEED)
    for name in ("plant", "text"):
        for form in FORMS:
            truth = fits[None][name][form]
            for unit, groups in (("line", None), ("paragraph", paragraph_of)):
                score = page_score(truth, groups)
                dealt_lines = [page_score(dealt_among_lines(truth, rng), groups) for _ in range(args.deals)]
                dealt_wheels = [page_score(fits[d][name][form], groups) for d in range(args.draws)]
                print(
                    f"{name:5} {form} per {unit:9}  true wheel {score:.3f}   words dealt among lines "
                    f"{np.mean(dealt_lines):.3f} (>= true {sum(x >= score for x in dealt_lines)}/{args.deals})   "
                    f"dealt wheels {np.mean(dealt_wheels):.3f} (>= true {sum(x >= score for x in dealt_wheels)}/{args.draws})"
                )
        print()
    print_turns(fits[None]["text"]["F3"], lines)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--page", default="f58r")
    p.add_argument("--draws", type=int, default=20)
    p.add_argument("--deals", type=int, default=200)
    p.add_argument("--workers", type=int, default=2)
    return p.parse_args()


def init_worker(texts: dict) -> None:
    _WORKER["texts"] = texts


def fits_of_wheel(draw: int | None) -> tuple[int | None, dict]:
    """Per text, form, line and word: the boolean row over the 68 turns of the words that fit."""
    wheel = disc.Wheel(discs=LAYOUT) if draw is None else rs.dealt_wheel(random.Random(SEED + draw), LAYOUT)
    available = compose.pieces(wheel)
    out: dict = {}
    for name, lines in _WORKER["texts"].items():
        out[name] = {form: [] for form in FORMS}
        for line in lines:
            rows = {form: [] for form in FORMS}
            for readings in line:
                found = compose.placements(readings, available, rs.MOST)
                for form, test in FORMS.items():
                    rows[form].append(turns_fitting([p for p in found if test(p)]))
            for form in FORMS:
                out[name][form].append(np.array(rows[form], dtype=bool).reshape(len(line), TURNS))
    return draw, out


def turns_fitting(found: list[compose.Placement]) -> np.ndarray:
    """The turns k (inner disc by k clicks) under which one of the placements spells the word."""
    fit = np.zeros(TURNS, dtype=bool)
    turns = np.arange(TURNS) * CLICK
    for p in found:
        outer, inner = p.arc(0), p.arc(1)
        if outer is None or inner is None:
            return np.ones(TURNS, dtype=bool)
        lo, hi = outer[0] - inner[1], outer[1] - inner[0]
        fit |= ((turns - lo) % 360) <= (hi - lo)
    return fit


def page_score(lines: list[np.ndarray], groups: list[int] | None) -> float:
    """Mean over lines (or paragraphs) of the share of their words the best common turn spells."""
    if groups is not None:
        merged: dict[int, list] = {}
        for g, rows in zip(groups, lines):
            merged.setdefault(g, []).append(rows)
        lines = [np.concatenate(rows) for rows in merged.values()]
    return float(np.mean([rows.sum(0).max() / len(rows) for rows in lines if len(rows)]))


def dealt_among_lines(lines: list[np.ndarray], rng: random.Random) -> list[np.ndarray]:
    rows = np.concatenate(lines)
    order = list(range(len(rows)))
    rng.shuffle(order)
    out, at = [], 0
    for line in lines:
        out.append(rows[order[at : at + len(line)]])
        at += len(line)
    return out


def plant_lines(wheel: disc.Wheel, lengths: list[int], seed: int) -> list[list[tuple]]:
    """Lines written under one turn each: a piece of rings 1-2 and a piece of rings 3-4 the same line cuts."""
    rng = random.Random(seed)
    available = compose.pieces(wheel)
    outer = [p for p in available if p.disc == 0]
    inner = [p for p in available if p.disc == 1]
    out = []
    for length in lengths:
        turn = rng.randrange(TURNS) * CLICK
        words = []
        while len(words) < length:
            theta = rng.uniform(0, 360)
            a = [p for p in outer if any(covers(arc, theta) for arc in p.arcs)]
            b = [p for p in inner if any(covers(arc, theta - turn) for arc in p.arcs)]
            if a and b:
                words.append((rng.choice(a).readings[0] + rng.choice(b).readings[0],))
        out.append(words)
    return out


def covers(arc: tuple[float, float], angle: float) -> bool:
    return ((angle - arc[0]) % 360) < (arc[1] - arc[0])


def print_turns(lines: list[np.ndarray], words: list[list[str]]) -> None:
    """The best turns of every line of the text (F3, true wheel): k, share, and how many turns tie."""
    print("f58r per line (F3, true wheel): best turn k (clicks), share of words, turns tied at the best")
    for k, (rows, line) in enumerate(zip(lines, words)):
        counts = rows.sum(0)
        best = counts.max()
        ties = np.flatnonzero(counts == best)
        print(
            f"  line {k + 1:2}  {best}/{len(line)}  k {ties[:6].tolist()}{' …' if len(ties) > 6 else ''} ({len(ties)} tied)"
        )


if __name__ == "__main__":
    main()
