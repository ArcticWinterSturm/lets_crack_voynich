from __future__ import annotations

import sys
import numpy as np
from dataclasses import dataclass
from glyphs.words import WordCandidate
from glyphs.build_words import load_words

SUBSTATES = 2
BINS = 8
SMOOTH = 3
SELF_COST = 0.2
ADVANCE_COST = 1.7
VARIANCE_FLOOR = 0.02
PRIOR_STRENGTH = 8.0
TRAINING_ROUNDS = 10
INITIAL_GLYPH_WIDTH = {"i": 0.5, "l": 0.6, "r": 0.8, "s": 0.8, "m": 1.6, "n": 0.9}


@dataclass
class WordImage:
    word: WordCandidate
    mask: np.ndarray
    features: np.ndarray


@dataclass
class GlyphSlices:
    word: WordCandidate
    mask: np.ndarray
    spans: list[tuple[int, int]]
    cost: float


@dataclass
class Model:
    means: dict[str, np.ndarray]
    variances: dict[str, np.ndarray]


def main() -> None:
    _, kept = load_words()
    slices = split_words_into_glyphs(kept)
    costs = sorted(item.cost for item in slices)
    print(len(slices), "words split; cost percentiles", [round(costs[int(len(costs) * q)], 2) for q in (0.1, 0.5, 0.9)])


def split_words_into_glyphs(words: list[WordCandidate]) -> list[GlyphSlices]:
    images = [make_word_image(word) for word in words]
    images = [image for image in images if image is not None]
    assignments = [linear_assignment(image) for image in images]
    model = train_model(images, assignments)
    results = []
    for _ in range(TRAINING_ROUNDS):
        results = [viterbi_align(image, model) for image in images]
        model = train_model(images, [states for states, _ in results])

    return [build_slices(image, states, cost) for image, (states, cost) in zip(images, results)]


def make_word_image(word: WordCandidate) -> WordImage | None:
    mask = word.strip[:, word.x_start : word.x_end]
    occupied = np.flatnonzero(mask.any(0))
    if len(occupied) < len(word.eva) * SUBSTATES:
        return None

    mask = mask[:, occupied[0] : occupied[-1] + 1]
    height = mask.shape[0]
    edges = np.linspace(0, height, BINS + 1).astype(int)
    bands = np.stack([mask[edges[i] : edges[i + 1]].mean(0) for i in range(BINS)], 1)
    kernel = np.ones(SMOOTH) / SMOOTH
    smoothed = np.stack([np.convolve(bands[:, i], kernel, "same") for i in range(BINS)], 1)
    features = np.hstack([smoothed, smoothed.mean(1, keepdims=True)])
    shifted = WordCandidate(word.page, word.scribe, word.line_number, word.eva, word.x_start + int(occupied[0]), word.x_start + int(occupied[-1]) + 1, word.line_cost, word.comma_merged, word.strip)
    return WordImage(shifted, mask, features)


def linear_assignment(image: WordImage) -> np.ndarray:
    glyphs = image.word.eva
    widths = np.array([INITIAL_GLYPH_WIDTH.get(ch, 1.0) for ch in glyphs])
    boundaries = np.concatenate([[0.0], np.cumsum(widths)]) / widths.sum()
    length = len(image.features)
    states = np.zeros(length, dtype=int)
    for g in range(len(glyphs)):
        a = int(boundaries[g] * length)
        b = max(int(boundaries[g + 1] * length), a + 1)
        for k in range(a, min(b, length)):
            states[k] = g * SUBSTATES + min(SUBSTATES - 1, (k - a) * SUBSTATES // (b - a))

    return states


def train_model(images: list[WordImage], assignments: list[np.ndarray]) -> Model:
    width = BINS + 1
    sums, squares, counts = {}, {}, {}
    total_sum, total_square, total_count = np.zeros(width), np.zeros(width), 0
    for image, states in zip(images, assignments):
        for column, state in enumerate(states):
            glyph, sub = image.word.eva[state // SUBSTATES], state % SUBSTATES
            if glyph not in sums:
                sums[glyph] = np.zeros((SUBSTATES, width))
                squares[glyph] = np.zeros((SUBSTATES, width))
                counts[glyph] = np.zeros(SUBSTATES)

            feature = image.features[column]
            sums[glyph][sub] += feature
            squares[glyph][sub] += feature**2
            counts[glyph][sub] += 1
            total_sum += feature
            total_square += feature**2
            total_count += 1

    global_mean = total_sum / total_count
    global_variance = total_square / total_count - global_mean**2 + VARIANCE_FLOOR
    means, variances = {}, {}
    for glyph in sums:
        n = counts[glyph][:, None]
        mean = (sums[glyph] + PRIOR_STRENGTH * global_mean) / (n + PRIOR_STRENGTH)
        second = (squares[glyph] + PRIOR_STRENGTH * (global_variance + global_mean**2)) / (n + PRIOR_STRENGTH)
        means[glyph] = mean
        variances[glyph] = np.maximum(second - mean**2, VARIANCE_FLOOR)

    return Model(means, variances)


def viterbi_align(image: WordImage, model: Model) -> tuple[np.ndarray, float]:
    glyphs = image.word.eva
    features = image.features
    columns = len(features)
    means = np.concatenate([model.means[g] for g in glyphs])
    variances = np.concatenate([model.variances[g] for g in glyphs])
    emission = 0.5 * (((features[:, None, :] - means[None]) ** 2) / variances[None] + np.log(variances)[None]).sum(2)
    state_count = len(glyphs) * SUBSTATES
    infinity = 1e18
    cost = np.full((columns, state_count), infinity)
    back = np.zeros((columns, state_count), dtype=np.int8)
    cost[0][0] = emission[0][0]
    for t in range(1, columns):
        previous = cost[t - 1]
        advance = np.full(state_count, infinity)
        advance[1:] = previous[:-1] + ADVANCE_COST
        options = np.stack([previous + SELF_COST, advance])
        best = options.argmin(0)
        cost[t] = options[best, np.arange(state_count)] + emission[t]
        back[t] = best

    final = state_count - 1
    states = np.zeros(columns, dtype=int)
    state = final
    for t in range(columns - 1, -1, -1):
        states[t] = state
        state -= int(back[t][state])

    return states, float(cost[-1][final] / columns)


def build_slices(image: WordImage, states: np.ndarray, cost: float) -> GlyphSlices:
    spans = []
    for g in range(len(image.word.eva)):
        columns = np.flatnonzero(states // SUBSTATES == g)
        spans.append((int(columns[0]), int(columns[-1]) + 1) if len(columns) else (0, 0))

    return GlyphSlices(image.word, image.mask, spans, cost)


if __name__ == "__main__":
    main()
