"""
Probe of a candidate: one glyph of one scribe, grouped by the value of one context feature.

Prints the count per value, the pairwise shape AUC of the two most frequent values, the bimodality of the
context-predicted shape direction (1 vs 2 Gaussians, BIC) and saves a montage with one row per context value.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/hidden_probe.py <scribes> <glyph> <feature> [values|-] [wide]
       PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/hidden_probe.py power <scribe> <sizes>
"""

from __future__ import annotations

import cv2
import sys
import numpy as np
from collections import Counter
from glyphs.features import embed
from glyphs.shapes import pair_auc
from glyphs.hidden_run import tile
from glyphs.gates import gate_crops
from glyphs.hidden_run import STRICT
from glyphs.crops2 import load_crops2
from sklearn.linear_model import Ridge
from glyphs.hidden_lib import line_info
from glyphs.hidden_lib import dual_test
from glyphs.hidden_lib import make_items
from glyphs.hidden_run import OUTPUT_DIR
from glyphs.hidden_lib import trim_outliers
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import OneHotEncoder

ROW_TILES = 22


def direction_bimodality(x: np.ndarray, values: list) -> tuple[float, float]:
    context = OneHotEncoder(handle_unknown="ignore").fit_transform([[v] for v in values])
    fitted = Ridge(alpha=3.0).fit(context, x).predict(context)
    axis = np.linalg.svd(fitted - fitted.mean(0), full_matrices=False)[2][0]
    projection = ((x - x.mean(0)) @ axis)[:, None]
    one = GaussianMixture(1, random_state=0).fit(projection)
    two = GaussianMixture(2, n_init=5, random_state=0).fit(projection)
    return float(one.bic(projection) - two.bic(projection)), float(min(two.weights_))


def power(scribe: str, sizes: list[int]) -> None:
    """
    Dual-test z of the a+o and e+c controls subsampled to the size of a rare glyph, to see what n can detect.
    """
    crops = load_crops2()
    info = line_info(crops)
    gated = [c for c in gate_crops(crops, **STRICT) if c.scribe == scribe]
    everything = make_items(gated, info)
    rng = np.random.RandomState(0)
    for pair in ("ao", "ec"):
        members = [i for i in everything if i.label in pair]
        for size in sizes:
            zs = []
            for _ in range(5):
                chosen = [members[j] for j in rng.permutation(len(members))[:size]]
                zs.append(dual_test(chosen)["all"]["z"])

            print(f"power {pair} scribe {scribe} n={size}: dual z per subsample {np.round(zs, 1)}")


def main() -> None:
    if sys.argv[1] == "power":
        power(sys.argv[2], [int(v) for v in sys.argv[3].split(",")])
        return

    scribe, glyph, feature = sys.argv[1:4]
    crops = load_crops2()
    info = line_info(crops)
    gate = {"word_deviation": 1.5, "glyph_band": 0.9} if len(sys.argv) > 5 and sys.argv[5] == "wide" else STRICT
    gated = [c for c in gate_crops(crops, **gate) if c.scribe in scribe]
    items = trim_outliers([i for i in make_items(gated, info, composites=True) if i.label == glyph])
    counts = Counter(str(i.context[feature]) for i in items)
    print(glyph, "scribe", scribe, "n", len(items), "by", feature, counts.most_common(12))
    wanted = sys.argv[4].split(",") if len(sys.argv) > 4 and sys.argv[4] != "-" else [v for v, _ in counts.most_common(6)]
    x = embed([i.crop for i in items])
    values = [str(i.context[feature]) for i in items]
    delta_bic, weight = direction_bimodality(x, values)
    print(f"context-predicted direction: BIC(1) - BIC(2) = {delta_bic:.1f} (positive = bimodal), smaller weight {weight:.2f}")
    for a in wanted[:1]:
        for b in wanted[1:]:
            first, second = np.array([v == a for v in values]), np.array([v == b for v in values])
            if first.sum() >= 15 and second.sum() >= 15:
                print(f"shape AUC {feature}={a} (n={first.sum()}) vs {b} (n={second.sum()}): {pair_auc(x, first, second):.2f}")

    rng = np.random.RandomState(0)
    rows = []
    for value in wanted:
        members = [i for i, v in zip(items, values) if v == value]
        chosen = [members[j] for j in rng.permutation(len(members))[:ROW_TILES]]
        tiles = [tile(i.crop.mask, 56) for i in chosen] + [np.full((80, 56), 255, np.uint8)] * (ROW_TILES - len(chosen))
        header = np.full((80, 150), 255, np.uint8)
        cv2.putText(header, f"{glyph} {feature}={value}", (2, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.45, 0, 1)
        cv2.putText(header, f"n={len(members)}", (2, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.45, 0, 1)
        rows.append(np.hstack([header] + tiles))

    cv2.imwrite(str(OUTPUT_DIR / f"probe_{glyph}_{feature}_s{scribe}.png"), np.vstack(rows))


if __name__ == "__main__":
    main()
