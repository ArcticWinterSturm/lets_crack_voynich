"""
Milestone-2 analysis of the gated line-HMM crops: overall agreement with EVA, one-to-one cluster
mapping, pair separability, per scribe and pooled.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/analysis2.py
"""

from __future__ import annotations

import numpy as np
from collections import Counter
from glyphs.crop import GlyphCrop
from glyphs.shapes import pair_auc
from glyphs.features import Dataset
from glyphs.gates import gate_crops
from glyphs.crops2 import load_crops2
from glyphs.shapes import pair_report
from glyphs.shapes import knn_agreement
from glyphs.shapes import cluster_report
from glyphs.features import build_dataset
from glyphs.shapes import context_matched_auc

TIERS = {"clean": (0.5, 0.3), "strict": (0.7, 0.4), "loose": (0.9, 0.5)}
PAIRS = [("c", "s"), ("k", "t"), ("p", "f"), ("a", "o"), ("e", "c"), ("r", "s"), ("n", "r"), ("y", "g"), ("d", "l"), ("l", "r"), ("a", "e"), ("h", "i")]
SCRIBE_CAP = 2500
CLUSTER_K = 15


def cap_per_scribe(crops: list[GlyphCrop], cap: int = SCRIBE_CAP, seed: int = 0) -> list[GlyphCrop]:
    rng = np.random.RandomState(seed)
    chosen = []
    for scribe in sorted({c.scribe for c in crops}):
        members = [c for c in crops if c.scribe == scribe]
        chosen += [members[i] for i in rng.permutation(len(members))[:cap]]

    return chosen


def subset(dataset: Dataset, mask: np.ndarray) -> Dataset:
    return Dataset(dataset.features[mask], dataset.labels[mask], dataset.scribes[mask], [c for c, keep in zip(dataset.crops, mask) if keep])


def summary(name: str, dataset: Dataset) -> dict:
    knn, knn_null = knn_agreement(dataset.features, dataset.labels)
    clusters = cluster_report(dataset.features, dataset.labels, CLUSTER_K)
    print(f"{name}: {len(dataset.labels)} crops, {len(set(dataset.labels))} labels; 5-NN {knn:.3f} (shuffled {knn_null:.3f}); 1:1 share k={CLUSTER_K} {clusters['share']:.3f} (null {clusters['share_null']:.3f}); NMI {clusters['nmi']:.3f}")
    return {"knn": knn, "share": clusters["share"], "nmi": clusters["nmi"]}


def pair_table(name: str, dataset: Dataset) -> dict:
    cells, aucs = [], {}
    for first, second in PAIRS:
        report = pair_report(dataset, first, second)
        if report is None:
            cells.append(f"{first}/{second} -")
            continue

        aucs[(first, second)] = report["auc"]
        matched = context_matched_auc(dataset, first, second)
        matched_text = f", same-context {matched[0]:.2f}" if matched else ""
        cells.append(f"{first}/{second} {report['auc']:.2f}(n={report['n_first']}/{report['n_second']}, halves {report['auc_halves']:.2f}{matched_text})")

    print(f"  pairs {name}: " + "; ".join(cells))
    context = np.array([crop.position > 0 and crop.position + 1 < len(crop.word) and crop.word[crop.position - 1] == "c" and crop.word[crop.position + 1] == "h" for crop in dataset.crops])
    first, second = context & (dataset.labels == "t"), context & (dataset.labels == "k")
    if first.sum() >= 15 and second.sum() >= 15:
        aucs[("cth", "ckh")] = pair_auc(dataset.features, first, second)
        print(f"  cth/ckh ({name}): t vs k between c and h: AUC {aucs[('cth', 'ckh')]:.2f} (n={int(first.sum())}/{int(second.sum())})")
    else:
        print(f"  cth/ckh ({name}): too few (t {int(first.sum())}, k {int(second.sum())})")

    return aucs


def main() -> None:
    crops = load_crops2()
    print("all crops per scribe", sorted(Counter(c.scribe for c in crops).items()))
    for tier, (word_deviation, glyph_band) in TIERS.items():
        gated = gate_crops(crops, word_deviation=word_deviation, glyph_band=glyph_band)
        print(f"\n=== tier {tier} (word deviation <= {word_deviation}, glyph band <= {glyph_band}): {len(gated)} crops, per scribe {sorted(Counter(c.scribe for c in gated).items())}")
        pooled = build_dataset(cap_per_scribe(gated))
        summary("pooled (capped per scribe)", pooled)
        pair_table("pooled", pooled)
        for scribe in sorted({c.scribe for c in gated}):
            members = [c for c in gated if c.scribe == scribe]
            if len(members) < 150:
                print(f"scribe {scribe}: only {len(members)} crops")
                continue

            own = build_dataset(members)

            summary(f"scribe {scribe}", own)
            pair_table(f"scribe {scribe}", own)


if __name__ == "__main__":
    main()
