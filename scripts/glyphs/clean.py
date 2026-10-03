"""
Drop crops whose width does not fit their label (slices that took two glyphs or half of one).

Only the width relative to the label's median width is used, never the shape, so the
cleaning cannot manufacture shape separability. Reports the same metrics as analysis.py
before and after, for a few tolerance bands.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/clean.py
"""

from __future__ import annotations

import numpy as np
from collections import Counter
from glyphs.crop import GlyphCrop
from glyphs.shapes import PAIRS
from glyphs.shapes import pair_report
from glyphs.shapes import knn_agreement
from glyphs.shapes import cluster_report
from glyphs.features import build_dataset
from glyphs.glyph_crops import load_crops

BANDS = ((0.0, 99.0), (0.7, 1.4), (0.8, 1.25), (0.85, 1.15))


def main() -> None:
    crops = load_crops()
    for low, high in BANDS:
        dataset = build_dataset(within_width_band(crops, low, high))
        knn, knn_null = knn_agreement(dataset.features, dataset.labels)
        clusters = cluster_report(dataset.features, dataset.labels, 15)
        print(f"\n== width band {low}–{high} × label median: {len(dataset.labels)} crops, per scribe {dict(Counter(dataset.scribes.tolist()))}")
        print(f"  5-NN agreement {knn:.3f} (shuffled {knn_null:.3f})   1:1 share k=15 {clusters['share']:.3f} (null {clusters['share_null']:.3f})   NMI {clusters['nmi']:.3f}")
        cells = []
        for first, second in PAIRS:
            report = pair_report(dataset, first, second)
            cells.append(f"{first}/{second} {report['auc']:.2f}" if report else f"{first}/{second} —")
        print("  pair AUC: " + ", ".join(cells))


def within_width_band(crops: list[GlyphCrop], low: float, high: float) -> list[GlyphCrop]:
    medians = {label: np.median([c.width for c in crops if c.label == label]) for label in {c.label for c in crops}}
    return [c for c in crops if low * medians[c.label] <= c.width <= high * medians[c.label]]


if __name__ == "__main__":
    main()
