"""
Synthetic text lines with known glyph positions, for measuring segmentation error.

Real EVA lines are rendered with an unrelated calligraphic font, per-glyph random affine jitter,
random glyph overlap and random word gaps. The true glyph spans are kept.
"""

from __future__ import annotations

import numpy as np
from PIL import ImageFont
from glyphs.lines import LineData
from glyphs.lines import WILDCARD
from glyphs.calibrate import BASELINE
from glyphs.calibrate import FONT_PATH
from glyphs.calibrate import FONT_SIZE
from glyphs.calibrate import STRIP_HEIGHT
from glyphs.calibrate import render_glyph

GAP_RANGE = (12, 34)
OVERLAP_RANGE = (0, 7)
TRACKING_RANGE = (-2, 5)


def render_line(source: LineData, rng: np.random.RandomState, jitter: float = 1.0) -> tuple[LineData, list[list[tuple[int, int]]]]:
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    width = 60 + sum(40 * len(word) + 30 for word in source.words)
    canvas = np.zeros((STRIP_HEIGHT, width), np.uint8)
    cursor = int(rng.randint(20, 60))
    truth = []
    for word in source.words:
        spans = []
        for letter in word:
            glyph = render_glyph(letter, font, rng, jitter)
            height, glyph_width = glyph.shape
            top = int(np.clip(BASELINE - height + int(rng.randint(-2, 3) * jitter) + 12, 0, STRIP_HEIGHT - height))
            region = canvas[top : top + height, cursor : cursor + glyph_width]
            canvas[top : top + height, cursor : cursor + glyph_width] = np.maximum(region, glyph[: region.shape[0], : region.shape[1]])
            spans.append((cursor, cursor + glyph_width))
            cursor += max(glyph_width - int(rng.randint(*OVERLAP_RANGE)) + int(rng.randint(*TRACKING_RANGE)), 8)

        truth.append(spans)
        cursor += int(rng.randint(*GAP_RANGE))

    canvas = canvas[:, : cursor + 40]
    line = LineData("synthetic", source.scribe, source.number, source.words, source.gaps, np.packbits(canvas, axis=1), canvas.shape)
    return line, truth


def synthetic_lines(sources: list[LineData], seed: int = 0) -> tuple[list[LineData], list[list[list[tuple[int, int]]]]]:
    rng = np.random.RandomState(seed)
    usable = [line for line in sources if not any(WILDCARD in word for word in line.words)]
    rendered = [render_line(line, rng) for line in usable]
    return [line for line, _ in rendered], [truth for _, truth in rendered]


def interval_overlap(first: tuple[int, int], second: tuple[int, int]) -> float:
    inside = max(0, min(first[1], second[1]) - max(first[0], second[0]))
    union = max(first[1], second[1]) - min(first[0], second[0])
    return inside / union if union else 0.0
