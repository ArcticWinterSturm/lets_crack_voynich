from __future__ import annotations

import sys
import numpy as np
from collections import Counter
from sklearn.cluster import KMeans
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import roc_auc_score
from sklearn.metrics import silhouette_score
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import StratifiedKFold
from sklearn.model_selection import cross_val_predict
from sklearn.metrics import adjusted_rand_score
from sklearn.metrics import normalized_mutual_info_score
from glyphs.features import Dataset
from glyphs.features import build_dataset
from glyphs.glyph_crops import load_crops

SHUFFLES = 30
SPLIT_SHARE = 0.2
PAIRS = [
    ("c", "s"), ("k", "t"), ("p", "f"), ("a", "o"), ("e", "c"), ("r", "s"), ("y", "g"), ("n", "r"), ("h", "l"), ("d", "l"), ("o", "e"), ("o", "y"),
]


def main() -> None:
    dataset = build_dataset(load_crops())
    print(len(dataset.labels), "crops,", len(set(dataset.labels)), "labels", Counter(dataset.labels).most_common())
    label_count = len(set(dataset.labels))
    for k in (label_count, label_count + 8, 2 * label_count, 3 * label_count):
        report = cluster_report(dataset.features, dataset.labels, k)
        print("k", k, {name: round(value, 3) for name, value in report.items() if isinstance(value, float)})


def encode_labels(labels: np.ndarray) -> tuple[np.ndarray, list[str]]:
    names = sorted(set(labels.tolist()))
    index = {name: i for i, name in enumerate(names)}
    return np.array([index[label] for label in labels]), names


def contingency(clusters: np.ndarray, label_ids: np.ndarray, cluster_count: int, label_count: int) -> np.ndarray:
    table = np.zeros((cluster_count, label_count), dtype=int)
    np.add.at(table, (clusters, label_ids), 1)
    return table


def hungarian_share(table: np.ndarray) -> float:
    rows, columns = linear_sum_assignment(-table)
    return float(table[rows, columns].sum() / table.sum())


def cluster_report(features: np.ndarray, labels: np.ndarray, k: int, seed: int = 0) -> dict:
    """
    KMeans without labels, then compare with EVA labels.

    Returns:
        NMI, ARI, silhouette, one-to-one (Hungarian) explained share,
        the same numbers for shuffled labels, and the contingency table.
    """
    label_ids, names = encode_labels(labels)
    clusters = KMeans(k, n_init=10, random_state=seed).fit_predict(features)
    table = contingency(clusters, label_ids, k, len(names))
    rng = np.random.RandomState(seed)
    null_share, null_nmi, null_ari = [], [], []
    for _ in range(SHUFFLES):
        shuffled = rng.permutation(label_ids)
        null_share.append(hungarian_share(contingency(clusters, shuffled, k, len(names))))
        null_nmi.append(normalized_mutual_info_score(shuffled, clusters))
        null_ari.append(adjusted_rand_score(shuffled, clusters))

    return {
        "share": hungarian_share(table),
        "share_null": float(np.mean(null_share)),
        "share_null_sd": float(np.std(null_share)),
        "nmi": normalized_mutual_info_score(label_ids, clusters),
        "nmi_null": float(np.mean(null_nmi)),
        "ari": adjusted_rand_score(label_ids, clusters),
        "ari_null": float(np.mean(null_ari)),
        "silhouette_clusters": float(silhouette_score(features, clusters)),
        "silhouette_labels": float(silhouette_score(features, label_ids)),
        "table": table,
        "clusters": clusters,
        "names": names,
    }


def knn_agreement(features: np.ndarray, labels: np.ndarray, neighbours: int = 5) -> tuple[float, float]:
    """
    Cross-validated k-NN accuracy of EVA labels from shapes, and the same with shuffled labels.
    """
    folds = StratifiedKFold(5, shuffle=True, random_state=0)
    model = KNeighborsClassifier(neighbours)
    accuracy = float((cross_val_predict(model, features, labels, cv=folds) == labels).mean())
    shuffled = np.random.RandomState(0).permutation(labels)
    null = float((cross_val_predict(model, features, shuffled, cv=folds) == shuffled).mean())
    return accuracy, null


def pair_auc(features: np.ndarray, first: np.ndarray, second: np.ndarray, seed: int = 0) -> float:
    """
    Cross-validated AUC of a logistic regression separating two groups of crops.
    """
    x = np.vstack([features[first], features[second]])
    y = np.concatenate([np.zeros(first.sum()), np.ones(second.sum())])
    folds = StratifiedKFold(5, shuffle=True, random_state=seed)
    scores = cross_val_predict(LogisticRegression(max_iter=2000, class_weight="balanced"), x, y, cv=folds, method="predict_proba")[:, 1]
    return float(roc_auc_score(y, scores))


def pair_report(dataset: Dataset, first: str, second: str) -> dict | None:
    a, b = dataset.labels == first, dataset.labels == second
    if a.sum() < 15 or b.sum() < 15:
        return None

    rng = np.random.RandomState(1)
    x = np.vstack([dataset.features[a], dataset.features[b]])
    y = np.concatenate([np.zeros(a.sum()), np.ones(b.sum())])
    shuffled = rng.permutation(y)
    folds = StratifiedKFold(5, shuffle=True, random_state=0)
    model = LogisticRegression(max_iter=2000, class_weight="balanced")
    null_scores = cross_val_predict(model, x, shuffled, cv=folds, method="predict_proba")[:, 1]
    return {
        "n_first": int(a.sum()),
        "n_second": int(b.sum()),
        "auc": pair_auc(dataset.features, a, b),
        "auc_shuffled": float(roc_auc_score(shuffled, null_scores)),
        "auc_halves": same_label_halves_auc(dataset, first, second),
    }


def context_matched_auc(dataset: Dataset, first: str, second: str, minimum: int = 6) -> tuple[float, int] | None:
    """
    AUC restricted to crops whose (previous EVA glyph, next EVA glyph) context occurs at least
    `minimum` times for both labels, so that the neighbours cannot explain the separation.
    """
    def context(crop) -> tuple[str, str]:
        word = crop.word
        return (word[crop.position - 1] if crop.position > 0 else "^", word[crop.position + 1] if crop.position + 1 < len(word) else "$")

    contexts = [context(crop) for crop in dataset.crops]
    counts = {label: Counter(c for c, l in zip(contexts, dataset.labels) if l == label) for label in (first, second)}
    shared = {c for c in counts[first] if counts[first][c] >= minimum and counts[second].get(c, 0) >= minimum}
    keep = np.array([c in shared for c in contexts])
    a, b = keep & (dataset.labels == first), keep & (dataset.labels == second)
    if a.sum() < 15 or b.sum() < 15:
        return None

    return pair_auc(dataset.features, a, b), int(a.sum() + b.sum())


def same_label_halves_auc(dataset: Dataset, first: str, second: str) -> float:
    aucs = []
    for label in (first, second):
        indices = np.flatnonzero(dataset.labels == label)
        rng = np.random.RandomState(2)
        rng.shuffle(indices)
        half = len(indices) // 2
        mask_a = np.zeros(len(dataset.labels), bool)
        mask_b = np.zeros(len(dataset.labels), bool)
        mask_a[indices[:half]] = True
        mask_b[indices[half:]] = True
        aucs.append(pair_auc(dataset.features, mask_a, mask_b))

    return float(np.mean(aucs))


if __name__ == "__main__":
    main()
