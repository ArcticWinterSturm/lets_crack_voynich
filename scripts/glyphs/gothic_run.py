"""
Blind run of the line-HMM pipeline on the Gothic Latin manuscript and scoring against its transcription.

Flat start (no bootstrap words): every line is spread over its ink by nominal glyph widths, the
model is trained by EM, the same gates as for Voynich are applied. Then: does shape clustering recover
the known letters, and are the minims (i, u, n, m) told apart?

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/gothic_run.py [minims]
"""

from __future__ import annotations

import sys
import pickle
import numpy as np
from pathlib import Path
from collections import Counter
from glyphs.linehmm import Model
from glyphs.crop import GlyphCrop
from glyphs.features import embed
from glyphs.lines import LineData
from glyphs.analysis2 import TIERS
from sklearn.cluster import KMeans
from glyphs.features import Dataset
from glyphs.gates import gate_crops
from glyphs.linehmm import em_train
from glyphs.crops2 import make_crops
from glyphs.linehmm import SUBSTATES
from glyphs.linehmm import copies_of
from glyphs.linehmm import label_set
from glyphs.shapes import pair_report
from glyphs.iruns2 import stroke_count
from glyphs.linehmm import train_model
from glyphs.shapes import knn_agreement
from glyphs.linehmm import INITIAL_WIDTH
from glyphs.linehmm import initial_model
from glyphs.linehmm import line_features
from glyphs.shapes import cluster_report
from glyphs.features import build_dataset
from glyphs.linehmm import build_structure
from glyphs.gothic import load_gothic_lines
from glyphs.features import embed_shape_only
from glyphs.linehmm import global_statistics
from glyphs.shapes import context_matched_auc
from sklearn.metrics import adjusted_rand_score

CACHE_NAME = "scans/gothic_results{}.pkl"
MINIM_WIDTHS = {"i": 1.0, "l": 1.0, "j": 1.0, "u": 2.0, "v": 2.0, "n": 2.0, "m": 3.0, "r": 1.5, "s": 1.2, "t": 1.2, "f": 1.2, "c": 1.5, "e": 1.5}
GAP_WEIGHT = 0.3
ROUNDS = 12
MINIM_PAIRS = [("i", "n"), ("i", "u"), ("i", "m"), ("n", "u"), ("n", "m"), ("u", "m")]
OTHER_PAIRS = [("c", "e"), ("a", "o"), ("o", "e"), ("d", "l"), ("r", "s"), ("t", "c"), ("f", "s"), ("b", "h"), ("p", "q")]


def flat_path(line: LineData, model: Model, widths: dict[str, float]) -> tuple[np.ndarray, np.ndarray]:
    structure = build_structure(line, model)
    columns = line.shape[1]
    ink = np.flatnonzero(line.strip.any(0))
    weights = np.zeros(len(structure.types))
    labels = model.labels
    for state, state_type in enumerate(structure.types):
        if state_type < model.gap:
            label = labels[state_type // SUBSTATES]
            weights[state] = widths.get(label, 1.5) / (SUBSTATES * copies_of(label))
        elif state_type == model.gap:
            weights[state] = GAP_WEIGHT

    inner = np.cumsum(weights) / weights.sum()
    position = ink[0] + inner * (ink[-1] + 1 - ink[0])
    path = np.zeros(columns, dtype=int)
    for column in range(columns):
        if column < ink[0]:
            path[column] = 0
        elif column > ink[-1]:
            path[column] = len(structure.types) - 1
        else:
            path[column] = min(int(np.searchsorted(position, column, side="right")), len(structure.types) - 2)

    return structure.types[path], path


def flat_start(lines: list[LineData], features: list[np.ndarray], widths: dict[str, float]) -> Model:
    labels = label_set(lines)
    mean, variance = global_statistics(features)
    model = initial_model(labels, mean, variance)
    type_paths = []
    weights = []
    for line, feature in zip(lines, features):
        types, path = flat_path(line, model, widths)
        type_paths.append(types)
        weights.append(np.where(types == model.margin, 0.0, 1.0))

    return train_model(features, type_paths, weights, labels, features)


def report(name: str, dataset: Dataset, k: int | None = None) -> None:
    labels = len(set(dataset.labels.tolist()))
    knn, null = knn_agreement(dataset.features, dataset.labels)
    clusters = cluster_report(dataset.features, dataset.labels, k or labels)
    print(f"{name}: {len(dataset.labels)} crops, {labels} labels; 5-NN {knn:.3f} (shuffled {null:.3f}); 1:1 share k={k or labels} {clusters['share']:.3f} (null {clusters['share_null']:.3f}); NMI {clusters['nmi']:.3f} (null {clusters['nmi_null']:.3f}); ARI {clusters['ari']:.3f}")


def pair_lines(dataset: Dataset, pairs: list[tuple[str, str]], title: str) -> None:
    cells = []
    for first, second in pairs:
        result = pair_report(dataset, first, second)
        cells.append(f"{first}/{second} {result['auc']:.2f} (n={result['n_first']}/{result['n_second']}, halves {result['auc_halves']:.2f})" if result else f"{first}/{second} -")

    print(f"  {title}: " + "; ".join(cells))


def minim_strokes(crops: list[GlyphCrop]) -> None:
    print("  vertical strokes counted in the ink (column-profile peaks) per letter; fractions of 1/2/3/4+ strokes")
    for letter, expected in (("i", 1), ("u", 2), ("n", 2), ("m", 3)):
        members = [c for c in crops if c.label == letter]
        counts = Counter(min(stroke_count([c])[0], 4) for c in members)
        total = sum(counts.values())
        if total:
            print(f"    {letter} (n={total}, nominal {expected} minims): " + "/".join(f"{counts[k] / total:.2f}" for k in (1, 2, 3, 4)))


def minim_clusters(crops: list[GlyphCrop]) -> None:
    chosen = [c for c in crops if c.label in "iunm"]
    labels = np.array([c.label for c in chosen])
    for name, features in (("shape only", embed_shape_only(chosen, 20)), ("shape + width + vertical extent", embed(chosen))):
        clusters = KMeans(4, n_init=10, random_state=0).fit_predict(features)
        table = Counter(zip(clusters.tolist(), labels.tolist()))
        print(f"  blind 4-means on {name}, {len(chosen)} i/u/n/m crops: ARI {adjusted_rand_score(labels, clusters):.3f}")
        for cluster in range(4):
            print(f"    cluster {cluster}: " + " ".join(f"{l}:{table[(cluster, l)]}" for l in "iunm"))


def matched_lines(dataset: Dataset, pairs: list[tuple[str, str]]) -> None:
    cells = []
    for first, second in pairs:
        result = context_matched_auc(dataset, first, second)
        cells.append(f"{first}/{second} {result[0]:.2f} (n={result[1]})" if result else f"{first}/{second} -")

    print("  context-matched (same previous and next EVA letter) AUC: " + "; ".join(cells))


def main() -> None:
    minims = len(sys.argv) > 1 and sys.argv[1] == "minims"
    widths = MINIM_WIDTHS if minims else INITIAL_WIDTH
    CACHE = Path(CACHE_NAME.format("_minims" if minims else ""))
    print("flat start widths:", "minim counts" if minims else "EVA nominal widths (i 0.5, u 1.0, n 0.9, m 1.6, others 1.0)")
    if CACHE.exists():
        crops = pickle.loads(CACHE.read_bytes())["crops"]
    else:
        lines = load_gothic_lines()
        features = [line_features(line.strip) for line in lines]
        start = flat_start(lines, features, widths)
        models, results = em_train(lines, features, start, ROUNDS, 0.8, False, 0.8)
        crops = make_crops(lines, results)
        CACHE.write_bytes(pickle.dumps({"crops": crops}))

    print(len(crops), "crops", Counter(c.label for c in crops).most_common(24))
    for tier, (word_deviation, glyph_band) in TIERS.items():
        gated = [c for c in gate_crops(crops, scribes="G", word_deviation=word_deviation, glyph_band=glyph_band) if c.label != "*"]
        print(f"\n=== Gothic tier {tier}: {len(gated)} crops kept of {len(crops)}")
        dataset = build_dataset(gated)
        report("all letters", dataset)
        report("all letters, k=2x labels", dataset, 2 * len(set(dataset.labels.tolist())))
        top = [label for label, _ in Counter(c.label for c in gated).most_common(15)]
        rng = np.random.RandomState(0)
        sample = [gated[i] for i in rng.permutation(len(gated)) if gated[i].label in top][:4000]
        report("15 most frequent letters, 4000 crops (same size as the Voynich comparison)", build_dataset(sample), 15)
        pair_lines(dataset, MINIM_PAIRS, "minim pairs (width + shape features)")
        pair_lines(dataset, OTHER_PAIRS, "other pairs")
        shape_dataset = Dataset(embed_shape_only(dataset.crops), dataset.labels, dataset.scribes, dataset.crops)
        pair_lines(shape_dataset, MINIM_PAIRS, "minim pairs (shape only)")
        matched_lines(dataset, MINIM_PAIRS + [("c", "e"), ("a", "o"), ("r", "s")])
        minim_strokes(gated)
        minim_clusters(gated)


if __name__ == "__main__":
    main()
