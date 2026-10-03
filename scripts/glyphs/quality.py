"""
Per-word quality scores for segmentation results that do not need the truth.
"""

from __future__ import annotations

import numpy as np
from typing import TYPE_CHECKING
from glyphs.lines import LineData

if TYPE_CHECKING:
    from glyphs.linehmm import LineResult


def label_widths(lines: list[LineData], results: list[LineResult]) -> dict[tuple[str, str], float]:
    widths: dict[tuple[str, str], list[int]] = {}
    for line, result in zip(lines, results):
        for word, spans in zip(line.words, result.spans):
            for glyph, (start, end) in zip(word, spans):
                widths.setdefault((line.scribe, glyph), []).append(end - start)

    return {key: float(np.median(values)) for key, values in widths.items()}


def line_log_ratios(line: LineData, result: LineResult, medians: dict[tuple[str, str], float]) -> list[list[float]]:
    """
    Log of glyph width over the label's median width, with the line's own median ratio removed
    (a line written bigger or smaller does not count as deviating).
    """
    raw = [
        [float(np.log(max(end - start, 1) / medians[(line.scribe, glyph)])) for glyph, (start, end) in zip(word, spans)]
        for word, spans in zip(line.words, result.spans)
    ]
    scale = float(np.median([value for word in raw for value in word]))
    return [[value - scale for value in word] for word in raw]


def word_width_deviation(line: LineData, result: LineResult, medians: dict[tuple[str, str], float]) -> list[float]:
    return [float(np.max(np.abs(word))) for word in line_log_ratios(line, result, medians)]
