from __future__ import annotations

import cv2
import sys
import numpy as np
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter
from glyphs.words import WordCandidate
from glyphs.features import Dataset
from glyphs.features import build_dataset
from glyphs.shapes import cluster_report
from glyphs.shapes import knn_agreement
from glyphs.shapes import pair_report
from glyphs.build_words import load_words
from glyphs.hmm import split_words_into_glyphs
from glyphs.glyph_crops import crops_from_slices

FONT_PATH = "/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf"
FONT_SIZE = 44
STRIP_HEIGHT = 80
BASELINE = 52
CLUSTER_COUNTS = (15, 23, 30)
LABEL_NOISE = (0.25, 0.4, 0.55)


def main() -> None:
    _, kept = load_words()
    words = [word.eva for word in kept]
    print("synthetic control: real EVA word sequence rendered as Latin letters with the same names,")
    print("unlinked calligraphic font, per-glyph random affine jitter, then the same HMM slicing + clustering")
    for jitter in (0.5, 1.0):
        candidates = [render_word(eva, np.random.RandomState(i), jitter) for i, eva in enumerate(words)]
        dataset = build_dataset(crops_from_slices(split_words_into_glyphs(candidates)))
        print(f"\njitter {jitter}: {len(dataset.labels)} crops, {len(set(dataset.labels))} labels")
        accuracy, null = knn_agreement(dataset.features, dataset.labels)
        print("  5-NN label agreement", round(accuracy, 3), "shuffled", round(null, 3))
        for k in CLUSTER_COUNTS:
            result = cluster_report(dataset.features, dataset.labels, k)
            print("  k", k, {name: round(value, 3) for name, value in result.items() if isinstance(value, float)})

        report_pairs(dataset)
        if jitter == 1.0:
            for noise in LABEL_NOISE:
                print(f"\n  same synthetic crops, {noise:.0%} of labels replaced by a random label (mimics wrong alignment)")
                noisy = replace_labels(dataset, noise)
                accuracy, null = knn_agreement(noisy.features, noisy.labels)
                print("    5-NN label agreement", round(accuracy, 3), "shuffled", round(null, 3))
                for k in (15, 23):
                    result = cluster_report(noisy.features, noisy.labels, k)
                    print("    k", k, {name: round(value, 3) for name, value in result.items() if isinstance(value, float)})

                report_pairs(noisy, "    ")


def report_pairs(dataset: Dataset, indent: str = "  ") -> None:
    for first, second in (("c", "s"), ("k", "t"), ("a", "o"), ("e", "c"), ("n", "r"), ("o", "e")):
        report = pair_report(dataset, first, second)
        if report:
            print(f"{indent}pair {first}/{second}: auc={report['auc']:.3f} shuffled={report['auc_shuffled']:.3f} halves={report['auc_halves']:.3f}")


def replace_labels(dataset: Dataset, share: float) -> Dataset:
    rng = np.random.RandomState(5)
    labels = dataset.labels.copy()
    chosen = rng.rand(len(labels)) < share
    labels[chosen] = rng.choice(labels, chosen.sum())
    return Dataset(dataset.features, labels, dataset.scribes, dataset.crops)


def render_word(eva: str, rng: np.random.RandomState, jitter: float) -> WordCandidate:
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    canvas = np.zeros((STRIP_HEIGHT, 40 + 34 * len(eva)), dtype=np.uint8)
    cursor = 8
    for letter in eva:
        glyph = render_glyph(letter, font, rng, jitter)
        height, width = glyph.shape
        top = BASELINE - height + int(rng.randint(-2, 3) * jitter) + 12
        top = int(np.clip(top, 0, STRIP_HEIGHT - height))
        region = canvas[top : top + height, cursor : cursor + width]
        canvas[top : top + height, cursor : cursor + width] = np.maximum(region, glyph[: region.shape[0], : region.shape[1]])
        cursor += max(width - 4 + int(rng.randint(-2, 3)), 8)

    canvas = canvas[:, : cursor + 12]
    return WordCandidate("synthetic", "3", 0, eva, 0, canvas.shape[1], 0.0, False, canvas)


def render_glyph(letter: str, font: ImageFont.FreeTypeFont, rng: np.random.RandomState, jitter: float) -> np.ndarray:
    image = Image.new("L", (70, 70), 0)
    ImageDraw.Draw(image).text((10, 5), letter, fill=255, font=font)
    array = np.array(image)
    angle = rng.uniform(-6, 6) * jitter
    scale_x = 1 + rng.uniform(-0.12, 0.12) * jitter
    scale_y = 1 + rng.uniform(-0.12, 0.12) * jitter
    shear = rng.uniform(-0.12, 0.12) * jitter
    matrix = cv2.getRotationMatrix2D((35, 35), angle, 1.0)
    matrix[:, :2] = matrix[:, :2] @ np.array([[scale_x, shear], [0, scale_y]])
    warped = cv2.warpAffine(array, matrix, (70, 70))
    if rng.rand() < 0.5 * jitter:
        warped = cv2.dilate(warped, np.ones((2, 2), np.uint8))

    binary = (warped > 110).astype(np.uint8)
    rows, columns = np.flatnonzero(binary.any(1)), np.flatnonzero(binary.any(0))
    if len(rows) == 0:
        return np.ones((4, 4), np.uint8)

    return binary[rows[0] : rows[-1] + 1, columns[0] : columns[-1] + 1]


if __name__ == "__main__":
    main()
