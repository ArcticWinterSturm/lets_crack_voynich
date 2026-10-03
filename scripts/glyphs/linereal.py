"""
Run the line-level HMM on the real pages and save the glyph spans.

Bootstrap words come from the milestone-1 word boxes that pass simple width and gap checks
(the only place where old word boxes are used); afterwards everything is line-level.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/linereal.py
"""

from __future__ import annotations

import pickle
import numpy as np
from pathlib import Path
from collections import Counter
from glyphs.lines import LineData
from collections import defaultdict
from glyphs.linehmm import em_train
from glyphs.lines import load_lines
from glyphs.linehmm import label_set
from glyphs.linehmm import LineResult
from glyphs.words import WordCandidate
from glyphs.linehmm import line_features
from glyphs.build_words import load_words
from glyphs.linehmm import bootstrap_model

CACHE = Path("scans/lineres.pkl")
ROUNDS = 10
DEVIATION_LIMIT = 0.8
QUANTILE = 0.8
BOOTSTRAP_WIDTH_BAND = (0.8, 1.25)
BOOTSTRAP_MAX_GAP = 20


def main() -> None:
    lines = load_lines()
    print(len(lines), "lines", Counter(line.scribe for line in lines))
    features = [line_features(line.strip) for line in lines]
    labels = label_set(lines)
    start = bootstrap_model(bootstrap_words(), labels, features)
    models, results = em_train(lines, features, start, ROUNDS, QUANTILE, True, DEVIATION_LIMIT)
    CACHE.write_bytes(pickle.dumps({"models": models, "spans": [(r.spans, r.word_cost) for r in results]}))
    print("saved", len(results), "line results")


def load_results(lines: list[LineData]) -> list[LineResult]:
    data = pickle.loads(CACHE.read_bytes())
    return [LineResult(None, None, None, spans, cost, 0.0) for spans, cost in data["spans"]]


def word_mask(word: WordCandidate) -> np.ndarray:
    mask = word.strip[:, word.x_start : word.x_end]
    occupied = np.flatnonzero(mask.any(0))
    return mask[:, occupied[0] : occupied[-1] + 1] if len(occupied) else mask[:, :0]


def longest_blank_run(mask: np.ndarray) -> int:
    best = current = 0
    for occupied in mask.any(0):
        current = 0 if occupied else current + 1
        best = max(best, current)

    return best


def bootstrap_words() -> list[tuple[str, np.ndarray]]:
    _, kept = load_words()
    groups: dict[tuple[str, str], list[WordCandidate]] = defaultdict(list)
    for word in kept:
        groups[(word.scribe, word.eva)].append(word)

    chosen = []
    for members in groups.values():
        masks = [word_mask(word) for word in members]
        median = np.median([mask.shape[1] for mask in masks])
        for word, mask in zip(members, masks):
            ratio = mask.shape[1] / median
            if BOOTSTRAP_WIDTH_BAND[0] <= ratio <= BOOTSTRAP_WIDTH_BAND[1] and longest_blank_run(mask) < BOOTSTRAP_MAX_GAP:
                chosen.append((word.eva, mask))

    print(len(chosen), "bootstrap words")
    return chosen


if __name__ == "__main__":
    main()
