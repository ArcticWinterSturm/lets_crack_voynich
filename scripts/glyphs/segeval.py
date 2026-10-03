"""
Measure the line-HMM segmentation on synthetic lines with known glyph positions.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/segeval.py
"""

from __future__ import annotations

import numpy as np
from glyphs.lines import LineData
from glyphs.linehmm import em_train
from glyphs.lines import load_lines
from glyphs.linehmm import label_set
from glyphs.linehmm import LineResult
from glyphs.quality import label_widths
from glyphs.linehmm import line_features
from glyphs.synth2 import synthetic_lines
from glyphs.linehmm import bootstrap_model
from glyphs.synth2 import interval_overlap
from glyphs.quality import word_width_deviation

CORRECT_OVERLAP = 0.5
ROUNDS = 6
QUANTILE = 0.8


def main() -> None:
    lines, truth = synthetic_lines(load_lines())
    print(len(lines), "synthetic lines,", sum(len(w) for line in lines for w in line.words), "glyphs")
    results = run_unsupervised(lines, truth)
    report_errors(lines, truth, results)


def run_unsupervised(lines: list[LineData], truth: list, rounds: int = ROUNDS, quantile: float = QUANTILE) -> list[LineResult]:
    labels = label_set(lines)
    features = [line_features(line.strip) for line in lines]
    words = []
    for line, spans in zip(lines, truth):
        strip = line.strip
        for word, word_spans in zip(line.words, spans):
            words.append((word, strip[:, word_spans[0][0] : word_spans[-1][1]]))

    start = bootstrap_model(words, labels, features)
    _, results = em_train(lines, features, start, rounds, quantile, per_scribe=False)
    return results


def glyph_table(lines: list[LineData], truth: list, results: list[LineResult]) -> list[tuple[float, float, int]]:
    rows = []
    medians = label_widths(lines, results)
    deviations = [word_width_deviation(line, result, medians) for line, result in zip(lines, results)]
    for i, (line, spans, result) in enumerate(zip(lines, truth, results)):
        for w, word in enumerate(line.words):
            for g in range(len(word)):
                overlap = interval_overlap(result.spans[w][g], spans[w][g])
                rows.append((overlap, result.word_cost[w], len(word), deviations[i][w]))

    return rows


def report_errors(lines: list[LineData], truth: list, results: list[LineResult]) -> None:
    rows = np.array(glyph_table(lines, truth, results))
    correct = rows[:, 0] >= CORRECT_OVERLAP
    print("glyph spans correct (IoU >= 0.5):", round(float(correct.mean()), 3), "median IoU", round(float(np.median(rows[:, 0])), 3))
    by_label = {}
    for line, spans, result in zip(lines, truth, results):
        for w, word in enumerate(line.words):
            for g, glyph in enumerate(word):
                by_label.setdefault(glyph, []).append(interval_overlap(result.spans[w][g], spans[w][g]) >= CORRECT_OVERLAP)

    for name, column in (("width deviation", 3), ("word cost", 1)):
        for quantile in (0.8, 0.6, 0.4):
            keep = rows[:, column] <= np.quantile(rows[:, column], quantile)
            print(f"  gate {name} q{quantile}: keep {keep.mean():.2f} error {1 - correct[keep].mean():.3f}")

    print("  error by label:", {k: round(1 - float(np.mean(v)), 2) for k, v in sorted(by_label.items()) if len(v) > 50})


if __name__ == "__main__":
    main()
