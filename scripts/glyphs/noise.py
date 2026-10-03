"""
Effective label noise of the real crops, by calibration on synthetic lines with known glyph positions.

1. Synthetic lines (real EVA text, unrelated font, jitter, glyph overlap) go through the same line HMM
   and the same gates; the true glyph positions give the real label error of the synthetic crops.
2. Random label noise is added to the gated synthetic crops; 5-NN agreement and one-to-one cluster
   share as a function of the noise form the calibration curve.
3. The real values are read off that curve (an upper bound: real hands overlap in shape more than
   the synthetic font does).
The same is done for the milestone-1 word-level HMM (calibrate.py's path) on the same words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/noise.py
"""

from __future__ import annotations

import numpy as np
from glyphs.crop import GlyphCrop
from glyphs.lines import LineData
from glyphs.features import Dataset
from glyphs.gates import gate_crops
from glyphs.lines import load_lines
from glyphs.crops2 import make_crops
from glyphs.linehmm import LineResult
from glyphs.words import WordCandidate
from glyphs.shapes import knn_agreement
from glyphs.shapes import cluster_report
from glyphs.features import build_dataset
from glyphs.synth2 import synthetic_lines
from glyphs.synth2 import interval_overlap
from glyphs.segeval import run_unsupervised
from glyphs.hmm import split_words_into_glyphs

NOISE_LEVELS = (0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40)
CORRECT_OVERLAP = 0.5
TIERS = {"strict": (0.7, 0.4), "loose": (0.9, 0.5)}
SOURCE_LINES = 700


def truth_flags(crops: list[GlyphCrop], results: list[LineResult], truth: list) -> np.ndarray:
    lookup = {}
    for number, (result, spans) in enumerate(zip(results, truth)):
        for word_spans, word_truth in zip(result.spans, spans):
            for span, true_span in zip(word_spans, word_truth):
                lookup[(number, span)] = true_span

    return np.array([interval_overlap(crop.span, lookup[(crop.line, crop.span)]) >= CORRECT_OVERLAP for crop in crops])


def with_noise(dataset: Dataset, share: float, seed: int = 5) -> Dataset:
    rng = np.random.RandomState(seed)
    labels = dataset.labels.copy()
    chosen = rng.rand(len(labels)) < share
    labels[chosen] = rng.choice(labels, chosen.sum())
    return Dataset(dataset.features, labels, dataset.scribes, dataset.crops)


def curve(dataset: Dataset) -> list[tuple[float, float, float]]:
    rows = []
    for level in NOISE_LEVELS:
        noisy = with_noise(dataset, level)
        knn, _ = knn_agreement(noisy.features, noisy.labels)
        share = cluster_report(noisy.features, noisy.labels, 15)["share"]
        rows.append((level, knn, share))

    return rows


def word_level_errors(lines: list[LineData], truth: list) -> tuple[float, float]:
    """
    Milestone-1 pipeline on the same synthetic words: boxes from the true word extent (a favour to it).
    """
    candidates, truth_by_key = [], {}
    for number, (line, spans) in enumerate(zip(lines, truth)):
        strip = line.strip
        for w, word in enumerate(line.words):
            key = f"{number}:{w}"
            truth_by_key[key] = spans[w]
            candidates.append(WordCandidate(key, line.scribe, number, word, spans[w][0][0], spans[w][-1][1], 0.0, False, strip))

    flags, widths = [], []
    for item in split_words_into_glyphs(candidates):
        offset = item.word.x_start
        for glyph, span, true_span in zip(item.word.eva, item.spans, truth_by_key[item.word.page]):
            flags.append(interval_overlap((span[0] + offset, span[1] + offset), true_span) >= CORRECT_OVERLAP)
            widths.append((glyph, span[1] - span[0]))

    flags = np.array(flags)
    medians = {g: np.median([w for gg, w in widths if gg == g]) for g in {g for g, _ in widths}}
    inside = np.array([0.7 <= w / medians[g] <= 1.4 for g, w in widths])
    return 1 - float(flags.mean()), 1 - float(flags[inside].mean())


def main() -> None:
    sources = [line for line in load_lines() if line.method == "old"][:SOURCE_LINES]
    lines, truth = synthetic_lines(sources)
    results = run_unsupervised(lines, truth)
    crops = make_crops(lines, results)
    correct = truth_flags(crops, results, truth)
    print(f"synthetic: {len(crops)} crops, ungated label error {1 - correct.mean():.3f}")
    ok = {id(crop): flag for crop, flag in zip(crops, correct)}
    for tier, (word_deviation, glyph_band) in TIERS.items():
        gated = gate_crops(crops, word_deviation=word_deviation, glyph_band=glyph_band)
        error = 1 - float(np.mean([ok[id(crop)] for crop in gated]))
        print(f"synthetic tier {tier}: kept {len(gated)} ({len(gated) / len(crops):.2f}), label error {error:.3f}")
        dataset = build_dataset(gated)
        print("  noise -> 5-NN agreement, 1:1 share (k=15):", [(level, round(knn, 3), round(share, 3)) for level, knn, share in curve(dataset)])

    old_all, old_band = word_level_errors(lines[:120], truth[:120])
    print(f"milestone-1 word HMM on 120 synthetic lines (true word boxes): label error {old_all:.3f}, after width band 0.7-1.4x {old_band:.3f}")


if __name__ == "__main__":
    main()
