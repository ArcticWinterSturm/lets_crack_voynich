"""
Hand model per scribe: shape variance inside a label vs distance between labels, cross-scribe transfer,
and which glyph pairs are separable in every hand (true letters) or only in some (hand-specific variants).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/hand.py [strict|loose]
"""

from __future__ import annotations

import cv2
import sys
import numpy as np
from pathlib import Path
from collections import Counter
from glyphs.crop import GlyphCrop
from scipy.stats import spearmanr
from glyphs.analysis2 import TIERS
from glyphs.shapes import pair_auc
from itertools import combinations
from glyphs.analysis2 import subset
from glyphs.features import Dataset
from glyphs.gates import gate_crops
from glyphs.montage import TILE_ROWS
from glyphs.montage import make_tile
from glyphs.crops2 import load_crops2
from glyphs.montage import TILE_COLUMNS
from glyphs.shapes import knn_agreement
from glyphs.features import build_dataset
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import balanced_accuracy_score

OUTPUT_DIR = Path("../images/glyphs")
MIN_LABEL = 15
SEPARABLE = 0.75
INSEPARABLE = 0.65


def label_spread(dataset: Dataset) -> dict:
    centroids, within, counts = {}, [], []
    for label in sorted(set(dataset.labels.tolist())):
        members = dataset.features[dataset.labels == label]
        if len(members) < MIN_LABEL:
            continue

        centroids[label] = members.mean(0)
        within.append(float(((members - centroids[label]) ** 2).sum(1).mean()))
        counts.append(len(members))

    names = list(centroids)
    between = [float(((centroids[a] - centroids[b]) ** 2).sum()) for a, b in combinations(names, 2)]
    weighted_within = float(np.average(within, weights=counts))
    return {"labels": len(names), "within": weighted_within, "between": float(np.mean(between)), "ratio": float(np.mean(between)) / weighted_within}


def transfer_matrix(datasets: dict[str, Dataset]) -> dict[tuple[str, str], float]:
    result = {}
    for source, target in combinations(datasets, 2):
        for train, test in ((source, target), (target, source)):
            a, b = datasets[train], datasets[test]
            shared = [l for l in set(a.labels.tolist()) & set(b.labels.tolist()) if (a.labels == l).sum() >= MIN_LABEL and (b.labels == l).sum() >= MIN_LABEL]
            keep_a, keep_b = np.isin(a.labels, shared), np.isin(b.labels, shared)
            model = KNeighborsClassifier(5).fit(a.features[keep_a], a.labels[keep_a])
            result[(train, test)] = float(balanced_accuracy_score(b.labels[keep_b], model.predict(b.features[keep_b])))

    return result


def pair_aucs(dataset: Dataset) -> dict[tuple[str, str], float]:
    names = [l for l, n in Counter(dataset.labels.tolist()).items() if n >= MIN_LABEL]
    return {(a, b): pair_auc(dataset.features, dataset.labels == a, dataset.labels == b) for a, b in combinations(sorted(names), 2)}


def hand_montage(crops: list[GlyphCrop], label: str, path: Path, per_row: int = 24) -> None:
    rows = []
    rng = np.random.RandomState(0)
    for scribe in "1235":
        members = [c for c in crops if c.label == label and c.scribe == scribe]
        chosen = [members[i] for i in rng.permutation(len(members))[:per_row]]
        tiles = [make_tile(c) for c in chosen] + [np.full((TILE_ROWS, TILE_COLUMNS), 255, np.uint8)] * (per_row - len(chosen))
        header = np.full((TILE_ROWS, 40), 255, np.uint8)
        cv2.putText(header, f"s{scribe}", (2, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, 0, 1)
        cv2.putText(header, f"n={len(members)}", (2, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.4, 0, 1)
        rows.append(np.hstack([header] + tiles))

    cv2.imwrite(str(path), np.vstack(rows))


def main() -> None:
    tier = sys.argv[1] if len(sys.argv) > 1 else "loose"
    word_deviation, glyph_band = TIERS[tier]
    gated = gate_crops(load_crops2(), word_deviation=word_deviation, glyph_band=glyph_band)
    for label in "aokteclsdhr":
        hand_montage(gated, label, OUTPUT_DIR / f"hands_{tier}_{label}.png")

    pooled = build_dataset(gated)
    scribes = [s for s in "12345" if (pooled.scribes == s).sum() >= 300]
    datasets = {s: subset(pooled, pooled.scribes == s) for s in scribes}
    print(f"tier {tier}: crops per scribe in the pooled embedding", {s: int((pooled.scribes == s).sum()) for s in "12345"})
    print("\nwithin-label spread vs between-label distance (pooled PCA space; ratio = between / within, higher = letters easier to tell apart)")
    for scribe, dataset in datasets.items():
        spread = label_spread(dataset)
        knn, null = knn_agreement(dataset.features, dataset.labels)
        print(f"  scribe {scribe}: n={len(dataset.labels)} labels={spread['labels']} within={spread['within']:.1f} between={spread['between']:.1f} ratio={spread['ratio']:.2f} 5-NN={knn:.3f} (shuffled {null:.3f})")

    print("\ncross-scribe transfer (5-NN trained on row, tested on column; balanced accuracy over labels present in both)")
    matrix = transfer_matrix(datasets)
    print("        " + " ".join(f"{s:>6}" for s in scribes))
    for train in scribes:
        print(f"  {train:>5} " + " ".join(f"{matrix.get((train, test), float('nan')):>6.2f}" for test in scribes))

    aucs = {s: pair_aucs(d) for s, d in datasets.items()}
    pairs = sorted({p for a in aucs.values() for p in a})
    print("\npair AUC per scribe (only pairs with >= 15 crops per label in that scribe); pairs measurable in >= 3 scribes:")
    universal, specific, poor = [], [], []
    for pair in pairs:
        values = {s: a[pair] for s, a in aucs.items() if pair in a}
        if len(values) < 3:
            continue

        row = " ".join(f"{s}:{v:.2f}" for s, v in values.items())
        low, high = min(values.values()), max(values.values())
        kind = "true letters (separable in all)" if low >= SEPARABLE else "hand-specific" if high >= SEPARABLE and low < INSEPARABLE else "inseparable in all" if high < INSEPARABLE else "in between"
        (universal if low >= SEPARABLE else specific if kind == "hand-specific" else poor).append((pair, kind, row))

    for title, group in (("separable in every hand", universal), ("separable in some hands only", specific), ("weak / inseparable / intermediate", poor)):
        print(f"\n{title}: {len(group)} pairs")
        for pair, kind, row in group:
            print(f"  {pair[0]}/{pair[1]}  {row}  [{kind}]")

    print("\nrank agreement of pair AUCs between scribes (Spearman, over common pairs)")
    for a, b in combinations(scribes, 2):
        common = sorted(set(aucs[a]) & set(aucs[b]))
        if len(common) >= 10:
            rho = spearmanr([aucs[a][p] for p in common], [aucs[b][p] for p in common]).statistic
            print(f"  {a} vs {b}: rho={rho:.2f} on {len(common)} pairs")

    print("\nhardest pairs by median rank over scribes (lowest AUC first)")
    ranks = {}
    for scribe, values in aucs.items():
        order = sorted(values, key=values.get)
        for rank, pair in enumerate(order):
            ranks.setdefault(pair, []).append(rank / max(len(order) - 1, 1))

    hardest = sorted((p for p in ranks if len(ranks[p]) >= 3), key=lambda p: np.median(ranks[p]))[:12]
    print("  " + ", ".join(f"{a}/{b} ({np.median(ranks[(a, b)]):.2f})" for a, b in hardest))


if __name__ == "__main__":
    main()
