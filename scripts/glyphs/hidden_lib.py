"""
Milestone 3 library: hidden-letter search = shape split x behaviour.

Items are gated crops with a context record (position in word, neighbours, previous word, line position).
A label is split into k sub-shapes blindly (KMeans on the analysis2 features); the split is judged against a
Gaussian null and by replication, and the choice between sub-shapes is predicted from context on held-out pages.
"""

from __future__ import annotations

import cv2
import numpy as np
from copy import copy
from skimage.feature import hog
from dataclasses import dataclass
from glyphs.crop import GlyphCrop
from glyphs.features import embed
from sklearn.cluster import KMeans
from glyphs.shapes import pair_auc
from collections import defaultdict
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge
from scipy.stats import chi2_contingency
from sklearn.metrics import silhouette_score
from glyphs.glyph_crops import make_thumbnail
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression

CONTEXT_FEATURES = ["pos", "prev", "next", "pw", "line", "word"]
COMBINED_FEATURES = ["pos", "prev", "next", "pw", "line"]
NULL_DRAWS = 20
PERMUTATIONS = 100
LINE_BINS = 4
HOG_SIZE = (32, 48)
DUAL_DIMS = 10
DUAL_ALPHA = 3.0
DUAL_PERMUTATIONS = 300
DUAL_SETS = {"all": ["pos", "prev", "next", "pw"], "pos": ["pos"], "prev": ["prev"], "next": ["next"], "pw": ["pw"], "line": ["line"]}
OUTLIER_SHARE = 0.08
TRIM_ROUNDS = 4


@dataclass
class Item:
    crop: GlyphCrop
    label: str
    truth: str
    scribe: str
    page: str
    context: dict


def line_info(crops: list[GlyphCrop]) -> dict:
    """
    For every crop: index of its word in the line, last glyph of the previous word, relative x in the line.
    """
    by_line = defaultdict(list)
    for crop in crops:
        by_line[crop.line].append(crop)

    info = {}
    for members in by_line.values():
        members.sort(key=lambda c: c.span[0])
        words = []
        for crop in members:
            if words and crop.word == words[-1][0] and crop.position > words[-1][1][-1].position:
                words[-1][1].append(crop)
            else:
                words.append((crop.word, [crop]))

        left = min(c.span[0] for c in members)
        right = max(c.span[1] for c in members)
        for index, (word, group) in enumerate(words):
            previous = words[index - 1][0][-1] if index else "^"
            for crop in group:
                info[id(crop)] = (index, previous, (crop.span[0] - left) / max(right - left, 1))

    return info


def context_of(crop: GlyphCrop, info: dict, length: int = 1) -> dict:
    index, previous, x = info[id(crop)]
    word, start = crop.word, crop.position
    last = start + length - 1
    position = "single" if len(word) == length else "initial" if start == 0 else "final" if last == len(word) - 1 else "medial"
    return {
        "pos": position,
        "prev": word[start - 1] if start > 0 else "^",
        "next": word[last + 1] if last + 1 < len(word) else "$",
        "pw": previous,
        "line": min(int(x * LINE_BINS), LINE_BINS - 1),
        "word": word[:start] + "_" + word[last + 1 :],
    }


def compose(first: GlyphCrop, second: GlyphCrop, label: str) -> GlyphCrop:
    merged = copy(first)
    merged.label = label
    merged.mask = np.hstack([first.mask, second.mask])
    merged.thumbnail = make_thumbnail(merged.mask)
    merged.width = first.width + second.width
    merged.span = (first.span[0], second.span[1])
    return merged


def make_items(gated: list[GlyphCrop], info: dict, merge: dict | None = None, composites: bool = False) -> list[Item]:
    """
    Items of the gated crops; `merge` maps labels to a merged label (truth keeps the original one);
    `composites` adds the two-glyph items `ch` (c+h) and `sh` (s+h) built from adjacent gated crops.
    """
    merge = merge or {}
    items = [Item(c, merge.get(c.label, c.label), c.label, c.scribe, c.page, context_of(c, info)) for c in gated]
    if composites:
        lookup = {(c.line, info[id(c)][0], c.position): c for c in gated}
        for crop in gated:
            follower = lookup.get((crop.line, info[id(crop)][0], crop.position + 1))
            if crop.label in "cs" and follower is not None and follower.label == "h" and follower.span[0] - crop.span[1] < 12:
                label = crop.label + "h"
                joined = compose(crop, follower, label)
                items.append(Item(joined, merge.get(label, label), label, crop.scribe, crop.page, context_of(crop, info, 2)))

    return items


def hog_features(items: list[Item], components: int = 20) -> np.ndarray:
    rows = []
    for item in items:
        small = cv2.resize(item.crop.mask.astype(np.float32), HOG_SIZE, interpolation=cv2.INTER_AREA)
        rows.append(hog(small, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2)))

    matrix = np.array(rows)
    return PCA(min(components, len(items) - 1), random_state=0).fit_transform(matrix - matrix.mean(0))


def cluster(features: np.ndarray, k: int) -> np.ndarray:
    return KMeans(k, n_init=10, random_state=0).fit_predict(features)


def safe_auc(features: np.ndarray, labels: np.ndarray) -> float:
    if np.bincount(labels, minlength=2).min() < 6:
        return float("nan")

    return pair_auc(features, labels == 0, labels == 1)


def gaussian_null(features: np.ndarray, k: int, draws: int = NULL_DRAWS) -> list[tuple[float, float]]:
    rng = np.random.RandomState(0)
    covariance = np.cov(features.T)
    out = []
    for _ in range(draws):
        sample = rng.multivariate_normal(features.mean(0), covariance, len(features), check_valid="ignore")
        labels = cluster(sample, k)
        auc = safe_auc(sample, labels) if k == 2 else float("nan")
        out.append((float(silhouette_score(sample, labels)), auc))

    return out


def page_folds(items: list[Item]) -> np.ndarray:
    pages = sorted({i.page for i in items})
    return np.array([pages.index(i.page) % 2 for i in items])


def stability(features: np.ndarray, folds: np.ndarray, k: int) -> float:
    scores = []
    for fold in (0, 1):
        train, test = folds != fold, folds == fold
        if test.sum() < 10 * k or train.sum() < 10 * k:
            return float("nan")

        fitted = KMeans(k, n_init=10, random_state=0).fit(features[train])
        own = KMeans(k, n_init=10, random_state=0).fit_predict(features[test])
        scores.append(adjusted_rand_score(own, fitted.predict(features[test])))

    return float(np.mean(scores))


def cramers_v(pages: list[str], labels: np.ndarray) -> float:
    names = sorted(set(pages))
    table = np.zeros((len(names), labels.max() + 1))
    for page, label in zip(pages, labels):
        table[names.index(page), label] += 1

    table = table[table.sum(1) > 0]
    chi2 = chi2_contingency(table)[0]
    return float(np.sqrt(chi2 / (table.sum() * (min(table.shape) - 1))))


def trim_outliers(items: list[Item]) -> list[Item]:
    """
    Drops the tiny cluster (< 8 %) of a blind 2-split, repeatedly: cut errors and smudges, not a sub-shape.
    """
    for _ in range(TRIM_ROUNDS):
        labels = cluster(embed([i.crop for i in items]), 2)
        small = int(np.argmin(np.bincount(labels, minlength=2)))
        if (labels == small).mean() >= OUTLIER_SHARE:
            break

        items = [i for i, l in zip(items, labels) if l != small]

    return items


def size_ordered(labels: np.ndarray, k: int) -> np.ndarray:
    order = np.argsort(-np.bincount(labels, minlength=k))
    remap = np.zeros(k, int)
    remap[order] = np.arange(k)
    return remap[labels]


def blind_split(items: list[Item], k: int = 2) -> np.ndarray:
    return size_ordered(cluster(embed([i.crop for i in items]), k), k)


def split_report(items: list[Item], k: int) -> dict:
    features = embed([i.crop for i in items])
    labels = cluster(features, k)
    folds = page_folds(items)
    null = gaussian_null(features, k)
    silhouette = float(silhouette_score(features, labels))
    null_sil = np.array([s for s, _ in null])
    labels = size_ordered(labels, k)
    report = {
        "n": len(items),
        "labels": labels,
        "features": features,
        "silhouette": silhouette,
        "null_mean": float(null_sil.mean()),
        "null_max": float(null_sil.max()),
        "z": (silhouette - float(null_sil.mean())) / max(float(null_sil.std()), 1e-9),
        "stability": stability(features, folds, k),
        "min_share": float(np.bincount(labels, minlength=k).min() / len(labels)),
        "width": [float(np.mean([i.crop.width for i, l in zip(items, labels) if l == c])) for c in range(k)],
        "ink": [float(np.mean([i.crop.mask.sum() for i, l in zip(items, labels) if l == c])) for c in range(k)],
        "page_v": cramers_v([i.page for i in items], labels),
    }
    if k == 2:
        rng = np.random.RandomState(3)
        random_split = rng.permutation(labels)
        report["auc"] = safe_auc(features, labels)
        report["auc_null"] = float(np.nanmedian([a for _, a in null]))
        report["auc_random"] = safe_auc(features, random_split)
        other = cluster(hog_features(items), 2)
        report["hog_ari"] = float(adjusted_rand_score(labels, other))

    return report


def table_errors(values: list, sub: np.ndarray, folds: np.ndarray, classes: int, alpha: float = 1.0) -> tuple[int, int]:
    wrong = base_wrong = 0
    for fold in (0, 1):
        train, test = np.flatnonzero(folds != fold), np.flatnonzero(folds == fold)
        prior = np.bincount(sub[train], minlength=classes) / max(len(train), 1)
        counts = defaultdict(lambda: np.zeros(classes))
        for i in train:
            counts[values[i]][sub[i]] += 1

        for i in test:
            seen = values[i] in counts
            guess = int(np.argmax(counts[values[i]] + alpha * prior)) if seen else int(np.argmax(prior))
            wrong += guess != sub[i]
            base_wrong += int(np.argmax(prior)) != sub[i]

    return wrong, base_wrong


def combined_errors(rows: list[list], sub: np.ndarray, folds: np.ndarray) -> int:
    wrong = 0
    for fold in (0, 1):
        train, test = np.flatnonzero(folds != fold), np.flatnonzero(folds == fold)
        if len(set(sub[train].tolist())) < 2:
            wrong += int((sub[test] != sub[train][0]).sum())
            continue

        encoder = OneHotEncoder(handle_unknown="ignore").fit([rows[i] for i in train])
        model = LogisticRegression(C=0.5, max_iter=500).fit(encoder.transform([rows[i] for i in train]), sub[train])
        wrong += int((model.predict(encoder.transform([rows[i] for i in test])) != sub[test]).sum())

    return wrong


def removed(wrong: float, base: float) -> float:
    return 1 - wrong / base if base else float("nan")


def context_scores(items: list[Item], sub: np.ndarray) -> dict:
    folds = page_folds(items)
    classes = int(sub.max()) + 1
    columns = {f: [i.context[f] for i in items] for f in CONTEXT_FEATURES}
    rows = [[i.context[f] for f in COMBINED_FEATURES] for i in items]
    scores = {}
    base = 0
    for feature in CONTEXT_FEATURES:
        wrong, base = table_errors(columns[feature], sub, folds, classes)
        scores[feature] = removed(wrong, base)

    scores["combined"] = removed(combined_errors(rows, sub, folds), base)
    scores["base_error"] = base / len(items)
    return scores


def context_test(items: list[Item], sub: np.ndarray) -> dict:
    """
    Held-out (even pages -> odd pages and back) share of the remaining errors removed vs "always the majority
    sub-shape", per context feature; p-value of the best one against permuted sub-shape labels.
    """
    real = context_scores(items, sub)
    keys = CONTEXT_FEATURES + ["combined"]
    best = max(keys, key=lambda k: real[k] if not np.isnan(real[k]) else -9)
    rng = np.random.RandomState(4)
    null_best = []
    for _ in range(PERMUTATIONS):
        scores = context_scores(items, rng.permutation(sub))
        null_best.append(max(scores[k] for k in keys if not np.isnan(scores[k])))

    real["best"] = best
    real["best_value"] = real[best]
    real["null_best_mean"] = float(np.mean(null_best))
    real["p"] = (1 + sum(v >= real[best] for v in null_best)) / (1 + PERMUTATIONS)
    return real


def purity(sub: np.ndarray, truth: np.ndarray) -> float:
    names = sorted(set(truth.tolist()))
    table = np.zeros((sub.max() + 1, len(names)))
    for s, t in zip(sub, truth):
        table[s, names.index(t)] += 1

    return float(sum(table.max(1)) / table.sum())


def truth_ari(sub: np.ndarray, truth: np.ndarray) -> float:
    return float(adjusted_rand_score(truth, sub))


def gaussian_logp(x: np.ndarray, mean: np.ndarray, covariance: np.ndarray) -> np.ndarray:
    delta = x - mean
    return -0.5 * (np.einsum("ij,jk,ik->i", delta, np.linalg.inv(covariance), delta) + np.linalg.slogdet(covariance)[1])


def dual_one(x: np.ndarray, rows: list[list], folds: np.ndarray, seed: int = 0) -> dict:
    """
    Held-out gain (nats per crop) of a Gaussian shape model whose mean depends on the context (ridge on one-hot
    context) over an unconditional Gaussian, against the same gain with the test contexts shuffled.
    """
    rng = np.random.RandomState(seed)
    dims = x.shape[1]
    real = 0.0
    nulls = np.zeros(DUAL_PERMUTATIONS)
    for fold in (0, 1):
        train, test = np.flatnonzero(folds != fold), np.flatnonzero(folds == fold)
        encoder = OneHotEncoder(handle_unknown="ignore").fit([rows[i] for i in train])
        train_context = encoder.transform([rows[i] for i in train])
        test_context = encoder.transform([rows[i] for i in test])
        model = Ridge(alpha=DUAL_ALPHA).fit(train_context, x[train])
        conditional = np.cov((x[train] - model.predict(train_context)).T) + 1e-3 * np.eye(dims)
        base = gaussian_logp(x[test], x[train].mean(0), np.cov(x[train].T) + 1e-3 * np.eye(dims))
        real += float((gaussian_logp(x[test], model.predict(test_context), conditional) - base).sum())
        for draw in range(DUAL_PERMUTATIONS):
            order = rng.permutation(len(test))
            nulls[draw] += float((gaussian_logp(x[test], model.predict(test_context[order]), conditional) - base).sum())

    count = len(x)
    return {
        "gain": (real - nulls.mean()) / count,
        "z": (real - nulls.mean()) / max(float(nulls.std()), 1e-9),
        "p": (1 + int((nulls >= real).sum())) / (1 + DUAL_PERMUTATIONS),
    }


def dual_test(items: list[Item], dims: int = DUAL_DIMS) -> dict:
    """
    Context -> shape, per context feature set: how much better the shape is predicted from the true context
    than from a shuffled one. z is in standard deviations of the shuffle distribution.
    """
    x = embed([i.crop for i in items])[:, :dims]
    folds = page_folds(items)
    return {name: dual_one(x, [[i.context[f] for f in features] for i in items], folds) for name, features in DUAL_SETS.items()}
