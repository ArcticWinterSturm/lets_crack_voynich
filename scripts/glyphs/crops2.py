"""
Glyph crops from the line-level HMM results, with per-crop quality values kept for later gating.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/crops2.py
"""

from __future__ import annotations

import cv2
import pickle
import numpy as np
from pathlib import Path
from collections import Counter
from glyphs.crop import GlyphCrop
from glyphs.lines import LineData
from glyphs.lines import WILDCARD
from glyphs.lines import load_lines
from glyphs.linehmm import LineResult
from glyphs.quality import label_widths
from glyphs.linereal import load_results
from glyphs.quality import line_log_ratios
from glyphs.glyph_crops import make_thumbnail

CACHE = Path("scans/glyph_crops2.pkl")
MIN_GLYPH_COLUMNS = 3
NEIGHBOUR_MARGIN = 24
FOREIGN_SHARE = 0.35
PAGE_SCORE_DEVIATION = 0.9
PAGE_SCORE_BAND = 0.5


def main() -> None:
    lines = load_lines()
    crops = make_crops(lines, load_results(lines))
    crops = keep_best_method(crops)
    CACHE.write_bytes(pickle.dumps(crops))
    print(len(crops), "crops", Counter(crop.scribe for crop in crops))


def load_crops2() -> list[GlyphCrop]:
    return pickle.loads(CACHE.read_bytes())


def own_ink(strip: np.ndarray, start: int, end: int) -> np.ndarray:
    """
    Ink of the columns [start, end) minus the pieces of components that mostly belong to a neighbour.
    """
    low = max(start - NEIGHBOUR_MARGIN, 0)
    region = strip[:, low : end + NEIGHBOUR_MARGIN]
    count, labels = cv2.connectedComponents(region, connectivity=8)
    inside = labels[:, start - low : end - low]
    total = np.bincount(labels.ravel(), minlength=count)
    part = np.bincount(inside.ravel(), minlength=count)
    foreign = (part / np.maximum(total, 1) < FOREIGN_SHARE) & (part < 0.5 * max(part[1:].max(initial=0), 1))
    foreign[0] = True
    keep = ~foreign
    keep[0] = False
    return keep[inside].astype(np.uint8)


def page_score(crops: list[GlyphCrop]) -> float:
    return float(np.mean([crop.deviation <= PAGE_SCORE_DEVIATION and abs(crop.log_ratio) <= PAGE_SCORE_BAND for crop in crops]))


def keep_best_method(crops: list[GlyphCrop]) -> list[GlyphCrop]:
    """
    For every page keep the crops of the line-tracing method that gives more width-consistent glyphs
    (the tracing method is chosen per page by a size-only score, never by shape).
    """
    by_page: dict[tuple[str, str], list[GlyphCrop]] = {}
    for crop in crops:
        by_page.setdefault((crop.page, crop.method), []).append(crop)

    kept = []
    for page in sorted({page for page, _ in by_page}):
        options = {method: members for (p, method), members in by_page.items() if p == page}
        scores = {method: page_score(members) for method, members in options.items()}
        best = max(scores, key=scores.get)
        print(page, {method: round(score, 3) for method, score in scores.items()}, "->", best)
        kept += options[best]

    return kept


def make_crops(lines: list[LineData], results: list[LineResult]) -> list[GlyphCrop]:
    medians = label_widths(lines, results)
    crops = []
    for number, (line, result) in enumerate(zip(lines, results)):
        strip = line.strip
        ratios = line_log_ratios(line, result, medians)
        deviations = [float(np.max(np.abs(word))) for word in ratios]
        for w, word in enumerate(line.words):
            for position, (glyph, (start, end)) in enumerate(zip(word, result.spans[w])):
                if glyph == WILDCARD or end - start < MIN_GLYPH_COLUMNS:
                    continue

                mask = own_ink(strip, start, end)
                crops.append(
                    GlyphCrop(glyph, line.scribe, line.page, word, position, mask, make_thumbnail(mask), end - start, result.word_cost[w], deviations[w], number, (start, end), 0, ratios[w][position], line.method)
                )

    return crops


if __name__ == "__main__":
    main()
