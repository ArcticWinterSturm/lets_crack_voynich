"""
Line-level HMM: one Viterbi pass over a whole text line places the words and the glyphs of the
known EVA token sequence jointly (glyph substates, optional blank inside a word, gap between words).

Emissions are Gaussian column profiles, durations are learned per state, the model is trained by
hard EM starting from a bootstrap on cleanly cut words. Nothing here looks at glyph shapes beyond
the column profile.
"""

from __future__ import annotations

import numpy as np
from dataclasses import dataclass
from glyphs.lines import LineData
from glyphs.quality import label_widths
from scipy.ndimage import uniform_filter1d
from glyphs.quality import word_width_deviation
from concurrent.futures import ProcessPoolExecutor

BANDS = 8
SUBSTATES = 3
VARIANCE_FLOOR = 0.02
PRIOR_STRENGTH = 8.0
DURATION_PRIOR = 4.0
INFINITY = 1e18
GLYPH_STAY = 0.8
GAP_STAY = 0.9
BLANK_STAY = 0.6
MARGIN_STAY = 0.95
STAY_RANGE = (0.2, 0.97)
BLANK_ENTER_COST = 1.5
JUNK_ENTER_COST = 3.0
JUNK_STAY = 0.9
EMPTY_IN_GLYPH_PENALTY = 6.0
NARROW_GLYPHS = "il"
COPIES = 2
INITIAL_WIDTH = {"i": 0.5, "l": 0.6, "r": 0.8, "s": 0.8, "m": 1.6, "n": 0.9}
WORKERS = 8


@dataclass
class Model:
    labels: list[str]
    means: np.ndarray
    variances: np.ndarray
    stay: np.ndarray
    copies: np.ndarray

    @property
    def gap(self) -> int:
        return SUBSTATES * len(self.labels)

    @property
    def blank(self) -> int:
        return self.gap + 1

    @property
    def margin(self) -> int:
        return self.gap + 2

    @property
    def junk(self) -> int:
        return self.gap + 3


@dataclass
class Structure:
    types: np.ndarray
    can_stay: np.ndarray
    skips: dict[int, np.ndarray]
    word: np.ndarray
    glyph: np.ndarray


@dataclass
class LineResult:
    path: np.ndarray
    structure: Structure
    step_cost: np.ndarray
    spans: list[list[tuple[int, int]]]
    word_cost: list[float]
    total: float


def line_features(strip: np.ndarray) -> np.ndarray:
    edges = np.linspace(0, strip.shape[0], BANDS + 1).astype(int)
    bands = np.stack([strip[edges[i] : edges[i + 1]].mean(0) for i in range(BANDS)], 1).astype(np.float32)
    smoothed = uniform_filter1d(bands, 3, axis=0, mode="nearest")
    total = smoothed.mean(1, keepdims=True)
    base = np.hstack([smoothed, total])
    slope = np.gradient(uniform_filter1d(base, 5, axis=0, mode="nearest"), axis=0)
    return np.hstack([base, 3 * slope]).astype(np.float32)


def label_set(lines: list[LineData]) -> list[str]:
    return sorted({ch for line in lines for word in line.words for ch in word})


def copies_of(glyph: str) -> int:
    return 1 if glyph in NARROW_GLYPHS else COPIES


def build_structure(line: LineData, model: Model) -> Structure:
    index = {label: i for i, label in enumerate(model.labels)}
    types, can_stay, word_of, glyph_of = [model.margin], [True], [-1], [-1]
    skip_offsets: dict[int, list[int]] = {2: [], 3: [], 4: []}

    def add(state_type: int, stays: bool, word: int, glyph: int) -> None:
        types.append(state_type)
        can_stay.append(stays)
        word_of.append(word)
        glyph_of.append(glyph)

    for w, word in enumerate(line.words):
        for g, glyph in enumerate(word):
            copies = copies_of(glyph)
            first = len(types)
            for sub in range(SUBSTATES):
                for copy in range(copies):
                    add(SUBSTATES * index[glyph] + sub, copy == copies - 1, w, g)

            if g > 0:
                skip_offsets[2].append(first)
            elif w > 0:
                skip_offsets[3].append(first)
                if line.gaps[w - 1] == ",":
                    skip_offsets[4].append(first)

            if g < len(word) - 1:
                add(model.blank, True, w, -1)

        if w < len(line.words) - 1:
            add(model.gap, True, -1, -1)
            add(model.junk, True, -1, -1)
            add(model.gap, True, -1, -1)

    add(model.margin, True, -1, -1)
    skips = {}
    for offset, states in skip_offsets.items():
        valid = np.zeros(len(types), bool)
        valid[states] = True
        skips[offset] = valid

    return Structure(np.array(types), np.array(can_stay), skips, np.array(word_of), np.array(glyph_of))


def emission_table(features: np.ndarray, model: Model) -> np.ndarray:
    difference = features[:, None, :] - model.means[None]
    return (0.5 * (difference**2 / model.variances[None] + np.log(model.variances)[None]).sum(2)).astype(np.float32)


def viterbi(features: np.ndarray, empty: np.ndarray, structure: Structure, model: Model) -> tuple[np.ndarray, np.ndarray, float]:
    types = structure.types
    count = len(types)
    columns = len(features)
    emission = emission_table(features, model)[:, types]
    emission += EMPTY_IN_GLYPH_PENALTY * empty[:, None] * (types < model.gap)[None, :]
    stay = np.clip(model.stay, *STAY_RANGE)
    self_cost = np.where(structure.can_stay, -np.log(stay[types]), INFINITY).astype(np.float32)
    leave = np.where(structure.can_stay, -np.log(1 - stay[types]), 0.0).astype(np.float32)
    enter = np.zeros(count, np.float32)
    enter[types == model.blank] = BLANK_ENTER_COST
    enter[types == model.junk] = JUNK_ENTER_COST
    options = {0: self_cost, 1: np.concatenate([[INFINITY], leave[:-1]]).astype(np.float32) + enter}
    for offset, valid in structure.skips.items():
        cost = np.full(count, INFINITY, np.float32)
        cost[offset:] = np.where(valid[offset:], leave[:-offset], INFINITY)
        options[offset] = cost

    offsets = sorted(options)
    cost = np.full((columns, count), INFINITY, np.float32)
    back = np.zeros((columns, count), np.int8)
    cost[0, 0] = emission[0, 0]
    padded = np.full(count + 4, INFINITY, np.float32)
    for t in range(1, columns):
        padded[4:] = cost[t - 1]
        candidates = np.stack([padded[4 - offset : 4 - offset + count] + options[offset] for offset in offsets])
        choice = candidates.argmin(0)
        back[t] = np.array(offsets, np.int8)[choice]
        cost[t] = candidates[choice, np.arange(count)] + emission[t]

    path = np.zeros(columns, np.int32)
    state = count - 1
    for t in range(columns - 1, -1, -1):
        path[t] = state
        state -= int(back[t, state])

    step = np.diff(np.concatenate([[0.0], cost[np.arange(columns), path]])).astype(np.float32)
    return path, step, float(cost[-1, count - 1])


def extract_result(line: LineData, structure: Structure, path: np.ndarray, step: np.ndarray, total: float) -> LineResult:
    spans, word_cost = [], []
    for w, word in enumerate(line.words):
        word_spans = []
        for g in range(len(word)):
            columns = np.flatnonzero((structure.word[path] == w) & (structure.glyph[path] == g))
            word_spans.append((int(columns[0]), int(columns[-1]) + 1) if len(columns) else (0, 0))

        spans.append(word_spans)
        start, end = word_spans[0][0], word_spans[-1][1]
        word_cost.append(float(step[start:end].mean()) if end > start else INFINITY)

    return LineResult(path, structure, step, spans, word_cost, total)


def align_line(job: tuple[LineData, np.ndarray, Model]) -> LineResult:
    line, features, model = job
    structure = build_structure(line, model)
    path, step, total = viterbi(features, ~line.strip.any(0), structure, model)
    return extract_result(line, structure, path, step, total)


def align_lines(lines: list[LineData], features: list[np.ndarray], models: dict[str, Model]) -> list[LineResult]:
    jobs = [(line, feature, models[line.scribe]) for line, feature in zip(lines, features)]
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(align_line, jobs, chunksize=4))


def initial_model(labels: list[str], global_mean: np.ndarray, global_variance: np.ndarray) -> Model:
    types = SUBSTATES * len(labels) + 4
    means = np.tile(global_mean, (types, 1))
    variances = np.tile(global_variance, (types, 1))
    stay = np.full(types, GLYPH_STAY)
    gap = SUBSTATES * len(labels)
    means[gap] = means[gap + 1] = 0.0
    variances[gap] = variances[gap + 1] = VARIANCE_FLOOR
    stay[gap], stay[gap + 1], stay[gap + 2], stay[gap + 3] = GAP_STAY, BLANK_STAY, MARGIN_STAY, JUNK_STAY
    copies = np.ones(types, int)
    copies[:gap] = COPIES
    for i, label in enumerate(labels):
        copies[SUBSTATES * i : SUBSTATES * i + SUBSTATES] = copies_of(label)

    return Model(labels, means, np.maximum(variances, VARIANCE_FLOOR), stay, copies)


def global_statistics(features: list[np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    stacked = np.vstack(features)
    return stacked.mean(0), stacked.var(0) + VARIANCE_FLOOR


def train_model(
    features: list[np.ndarray],
    type_paths: list[np.ndarray],
    weights: list[np.ndarray],
    labels: list[str],
    reference: list[np.ndarray],
    prior: Model | None = None,
) -> Model:
    mean0, variance0 = global_statistics(reference)
    base = prior or initial_model(labels, mean0, variance0)
    types = len(base.means)
    counts = np.zeros(types)
    sums = np.zeros((types, features[0].shape[1]))
    squares = np.zeros_like(sums)
    visits = np.zeros(types)
    for feature, type_path, weight in zip(features, type_paths, weights):
        np.add.at(counts, type_path, weight)
        np.add.at(sums, type_path, feature * weight[:, None])
        np.add.at(squares, type_path, feature**2 * weight[:, None])
        entered = np.concatenate([[True], type_path[1:] != type_path[:-1]])
        np.add.at(visits, type_path[entered], weight[entered])

    strength = PRIOR_STRENGTH
    mean = (sums + strength * base.means) / (counts[:, None] + strength)
    second = (squares + strength * (base.variances + base.means**2)) / (counts[:, None] + strength)
    variance = np.maximum(second - mean**2, VARIANCE_FLOOR)
    extra = np.maximum(counts - base.copies * visits, 0)
    stay = np.clip((extra + DURATION_PRIOR * base.stay) / (extra + visits + DURATION_PRIOR), 0.05, 0.99)
    return Model(labels, mean, variance, stay, base.copies)


def linear_word_path(word: str, columns: int, labels: list[str]) -> np.ndarray:
    index = {label: i for i, label in enumerate(labels)}
    widths = np.array([INITIAL_WIDTH.get(ch, 1.0) for ch in word])
    edges = np.concatenate([[0.0], np.cumsum(widths)]) / widths.sum() * columns
    path = np.zeros(columns, np.int32)
    for g, glyph in enumerate(word):
        start, end = int(edges[g]), max(int(edges[g + 1]), int(edges[g]) + 1)
        for column in range(start, min(end, columns)):
            path[column] = SUBSTATES * index[glyph] + min(SUBSTATES - 1, (column - start) * SUBSTATES // (end - start))

    return path


def bootstrap_model(words: list[tuple[str, np.ndarray]], labels: list[str], reference: list[np.ndarray]) -> Model:
    features = [line_features(mask) for _, mask in words]
    paths = [linear_word_path(word, len(feature), labels) for (word, _), feature in zip(words, features)]
    return train_model(features, paths, [np.ones(len(f)) for f in features], labels, reference)


def training_weights(
    results: list[LineResult],
    threshold: dict[str, float],
    lines: list[LineData],
    model: Model,
    deviation_limit: float | None,
) -> list[np.ndarray]:
    deviations = None
    if deviation_limit is not None:
        medians = label_widths(lines, [LineResult(None, None, None, r.spans, r.word_cost, 0.0) for r in results])
        deviations = [word_width_deviation(line, result, medians) for line, result in zip(lines, results)]

    weights = []
    for number, (line, result) in enumerate(zip(lines, results)):
        word_of = result.structure.word[result.path]
        passes = [cost <= threshold[line.scribe] for cost in result.word_cost]
        if deviations is not None:
            passes = [ok and deviation <= deviation_limit for ok, deviation in zip(passes, deviations[number])]

        good = np.array(passes + [True])
        weight = np.where(word_of >= 0, good[word_of], 1.0)
        weight[np.isin(result.structure.types[result.path], (model.margin, model.junk))] = 0.0
        weights.append(weight.astype(np.float64))

    return weights


def cost_thresholds(lines: list[LineData], results: list[LineResult], quantile: float) -> dict[str, float]:
    per_scribe: dict[str, list[float]] = {}
    for line, result in zip(lines, results):
        per_scribe.setdefault(line.scribe, []).extend(c for c in result.word_cost if c < INFINITY)

    return {scribe: float(np.quantile(costs, quantile)) for scribe, costs in per_scribe.items()}


def em_train(
    lines: list[LineData],
    features: list[np.ndarray],
    start: Model,
    rounds: int,
    quantile: float,
    per_scribe: bool,
    deviation_limit: float | None = None,
    deviation_from: int = 3,
) -> tuple[dict[str, Model], list[LineResult]]:
    scribes = sorted({line.scribe for line in lines})
    models = {scribe: start for scribe in scribes}
    results: list[LineResult] = []
    for round_number in range(rounds):
        results = align_lines(lines, features, models)
        thresholds = cost_thresholds(lines, results, quantile)
        weights = training_weights(results, thresholds, lines, start, deviation_limit if round_number >= deviation_from else None)
        type_paths = [result.structure.types[result.path] for result in results]
        groups = scribes if per_scribe and round_number >= rounds // 2 else [None]
        for group in groups:
            chosen = [i for i, line in enumerate(lines) if group is None or line.scribe == group]
            prior = start if group is None else models[group]
            trained = train_model([features[i] for i in chosen], [type_paths[i] for i in chosen], [weights[i] for i in chosen], start.labels, features, prior)
            for scribe in scribes if group is None else [group]:
                models[scribe] = trained

        print("round", round_number, "mean word cost", round(float(np.mean([c for r in results for c in r.word_cost if c < INFINITY])), 3), flush=True)

    return models, align_lines(lines, features, models)
