from __future__ import annotations

import cv2
import sys
import numpy as np
from pathlib import Path
from collections import Counter
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import StratifiedKFold
from sklearn.model_selection import cross_val_predict
from glyphs.features import Dataset
from glyphs.montage import make_tile
from glyphs.features import build_dataset
from glyphs.shapes import PAIRS
from glyphs.shapes import pair_report
from glyphs.shapes import context_matched_auc
from glyphs.shapes import knn_agreement
from glyphs.shapes import cluster_report
from glyphs.shapes import encode_labels
from glyphs.glyph_crops import load_crops

OUTPUT_DIR = Path("../images/glyphs")
CLUSTER_COUNTS = (15, 23, 30, 45)
DOMINANT_SHARE = 0.2
PER_ROW = 20
MAX_TILES = 60


def main() -> None:
    dataset = build_dataset(load_crops())
    print("crops", len(dataset.labels), "labels", sorted(set(dataset.labels.tolist())))
    print("per scribe", Counter(dataset.scribes.tolist()))
    report_clusters(dataset)
    report_knn(dataset)
    report_pairs(dataset)
    report_scribes(dataset)


def report_clusters(dataset: Dataset) -> None:
    for k in CLUSTER_COUNTS:
        result = cluster_report(dataset.features, dataset.labels, k)
        scalars = {name: round(value, 3) for name, value in result.items() if isinstance(value, float)}
        print("\nKMeans k =", k, scalars)
        table, names = result["table"], result["names"]
        if k in (15, 23):
            print_contingency(table, names)
            describe_deviations(table, names)
            save_cluster_montages(dataset, result["clusters"], k)


def print_contingency(table: np.ndarray, names: list[str]) -> None:
    print("cluster x label counts")
    print("cl  " + " ".join(f"{name:>4}" for name in names) + "   total")
    for cluster, row in enumerate(table):
        print(f"{cluster:>2}  " + " ".join(f"{value:>4}" for value in row) + f"   {row.sum():>5}")


def describe_deviations(table: np.ndarray, names: list[str]) -> None:
    print("clusters mapping to several EVA labels (share of cluster >= 20%):")
    for cluster, row in enumerate(table):
        parts = [f"{names[i]}:{row[i] / row.sum():.0%}" for i in np.argsort(-row) if row[i] / row.sum() >= DOMINANT_SHARE]
        if len(parts) > 1:
            print(f"  cluster {cluster} ({row.sum()}): " + " ".join(parts))

    print("EVA labels spread over several clusters (share of label >= 20%):")
    for label, name in enumerate(names):
        column = table[:, label]
        parts = [f"{c}:{column[c] / column.sum():.0%}" for c in np.argsort(-column) if column[c] / column.sum() >= DOMINANT_SHARE]
        print(f"  {name} ({column.sum()}): " + " ".join(parts))


def save_cluster_montages(dataset: Dataset, clusters: np.ndarray, k: int) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rng = np.random.RandomState(0)
    for cluster in range(k):
        members = np.flatnonzero(clusters == cluster)
        chosen = members[rng.permutation(len(members))[:MAX_TILES]]
        tiles = [make_tile(dataset.crops[i]) for i in chosen]
        rows = []
        for start in range(0, len(tiles), PER_ROW):
            row = tiles[start : start + PER_ROW]
            row += [np.full_like(tiles[0], 255)] * (PER_ROW - len(row))
            rows.append(np.hstack(row))

        top = Counter(dataset.labels[members].tolist()).most_common(4)
        header = np.full((22, rows[0].shape[1]), 255, np.uint8)
        cv2.putText(header, f"k={k} cluster {cluster} n={len(members)} " + " ".join(f"{a}:{b}" for a, b in top), (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, 0, 1)
        cv2.imwrite(str(OUTPUT_DIR / f"cluster_k{k}_{cluster:02d}.png"), np.vstack([header] + rows))


def report_knn(dataset: Dataset) -> None:
    accuracy, null = knn_agreement(dataset.features, dataset.labels)
    print("\n5-NN label agreement", round(accuracy, 3), "shuffled", round(null, 3), "majority class", round(max(Counter(dataset.labels.tolist()).values()) / len(dataset.labels), 3))
    predicted = cross_val_predict(KNeighborsClassifier(5), dataset.features, dataset.labels, cv=StratifiedKFold(5, shuffle=True, random_state=0))
    names = sorted(set(dataset.labels.tolist()))
    print("per-label recall:", {name: round(float((predicted[dataset.labels == name] == name).mean()), 2) for name in names})
    print("most confused label pairs (true -> predicted):")
    confusion = Counter(zip(dataset.labels.tolist(), predicted.tolist()))
    top = [(pair, count) for pair, count in confusion.most_common(40) if pair[0] != pair[1]][:12]
    print("  ", [f"{a}->{b}:{n}" for (a, b), n in top])


def report_pairs(dataset: Dataset) -> None:
    print("\npair AUC (0.5 = indistinguishable, 1.0 = perfectly separable); halves = same label split randomly")
    for first, second in PAIRS:
        result = pair_report(dataset, first, second)
        if result is None:
            print(f"  {first} vs {second}: too few crops")
            continue

        matched = context_matched_auc(dataset, first, second)
        matched_text = f"context-matched auc={matched[0]:.3f} (n={matched[1]})" if matched else "context-matched: too few"
        print(f"  {first} vs {second}: n={result['n_first']}/{result['n_second']} auc={result['auc']:.3f} shuffled={result['auc_shuffled']:.3f} halves={result['auc_halves']:.3f} {matched_text}")

    names = sorted(set(dataset.labels.tolist()))
    aucs = {}
    for i, first in enumerate(names):
        for second in names[i + 1 :]:
            aucs[(first, second)] = pair_report(dataset, first, second)["auc"]

    values = list(aucs.values())
    print("  all label pairs: median", round(float(np.median(values)), 3), "min", round(min(values), 3), "max", round(max(values), 3))
    print("  least separable pairs:", [f"{a}/{b}:{v:.2f}" for (a, b), v in sorted(aucs.items(), key=lambda item: item[1])[:10]])


def report_scribes(dataset: Dataset) -> None:
    print("\nper-scribe 5-NN agreement (within scribe) and transfer from scribe 3")
    for scribe in sorted(set(dataset.scribes.tolist())):
        mask = dataset.scribes == scribe
        labels = dataset.labels[mask]
        counts = Counter(labels.tolist())
        if mask.sum() < 150 or min(counts.values()) < 5:
            print(f"  scribe {scribe}: {mask.sum()} crops, too few")
            continue

        accuracy, null = knn_agreement(dataset.features[mask], labels)
        print(f"  scribe {scribe}: n={mask.sum()} within-scribe 5-NN {accuracy:.3f} (shuffled {null:.3f})")

    train = dataset.scribes == "3"
    model = KNeighborsClassifier(5).fit(dataset.features[train], dataset.labels[train])
    for scribe in sorted(set(dataset.scribes.tolist()) - {"3"}):
        mask = dataset.scribes == scribe
        if mask.sum() >= 50:
            print(f"  transfer 3 -> {scribe}: {(model.predict(dataset.features[mask]) == dataset.labels[mask]).mean():.3f} on {mask.sum()} crops")


if __name__ == "__main__":
    main()
