"""
Draw words with the glyph cuts of a segmentation over the ink, for eyeballing the cuts.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/segview.py
"""

from __future__ import annotations

import cv2
import numpy as np
from pathlib import Path
from glyphs.hmm import GlyphSlices
from glyphs.build_words import load_words
from glyphs.hmm import split_words_into_glyphs

OUTPUT_DIR = Path("../images/glyphs")
WORDS_PER_IMAGE = 24
SCALE = 2
COLUMNS = 2
COLOURS = ((0, 0, 200), (200, 100, 0))


def main() -> None:
    _, kept = load_words()
    slices = split_words_into_glyphs(kept)
    save_words_montage(slices, OUTPUT_DIR / "segview_m1.png")


def render_word(item: GlyphSlices) -> np.ndarray:
    return render_spans(item.mask, item.word.eva, item.spans)


def render_spans(mask: np.ndarray, word: str, spans: list[tuple[int, int]]) -> np.ndarray:
    image = cv2.cvtColor(((1 - mask) * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    for index, (start, end) in enumerate(spans):
        colour = COLOURS[index % 2]
        cv2.line(image, (start, 0), (start, image.shape[0]), colour, 1)
        cv2.putText(image, word[index], (start + 2, image.shape[0] - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.45, colour, 1)

    image = cv2.resize(image, None, fx=SCALE, fy=SCALE, interpolation=cv2.INTER_NEAREST)
    return image


def save_words_montage(slices: list[GlyphSlices], path: Path, seed: int = 0, count: int = WORDS_PER_IMAGE) -> None:
    rng = np.random.RandomState(seed)
    chosen = [slices[i] for i in rng.permutation(len(slices))[:count]]
    save_images_montage([render_word(item) for item in chosen], path)


def save_images_montage(images: list[np.ndarray], path: Path) -> None:
    column_width = max(image.shape[1] for image in images) + 10
    rows = []
    for start in range(0, len(images), COLUMNS):
        cells = []
        for image in images[start : start + COLUMNS]:
            cell = np.full((image.shape[0] + 6, column_width, 3), 255, np.uint8)
            cell[3 : 3 + image.shape[0], : image.shape[1]] = image
            cells.append(cell)

        height = max(cell.shape[0] for cell in cells)
        cells = [np.pad(cell, ((0, height - cell.shape[0]), (0, 0), (0, 0)), constant_values=255) for cell in cells]
        cells += [np.full((height, column_width, 3), 255, np.uint8)] * (COLUMNS - len(cells))
        rows.append(np.hstack(cells))

    path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(path), np.vstack(rows))


if __name__ == "__main__":
    main()
