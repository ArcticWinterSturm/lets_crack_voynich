"""
Crop gates: which crops to trust. Only sizes (width, ink area, height) and the width consistency
of the whole word are used, never the shape of the ink.
"""

from __future__ import annotations

import cv2
import numpy as np
from glyphs.crop import GlyphCrop
from collections import defaultdict

AREA_BAND = (0.55, 1.8)
MIN_HEIGHT_SHARE = 0.6
MIN_INK = 40
MIN_MAIN_COMPONENT_SHARE = 0.65


def ink_height(crop: GlyphCrop) -> int:
    rows = np.flatnonzero(crop.mask.any(1))
    return int(rows[-1] - rows[0] + 1) if len(rows) else 0


def main_component_share(crop: GlyphCrop) -> float:
    count, _, stats, _ = cv2.connectedComponentsWithStats(crop.mask, connectivity=8)
    areas = stats[1:, cv2.CC_STAT_AREA]
    return float(areas.max() / areas.sum()) if len(areas) else 0.0


def label_medians(crops: list[GlyphCrop]) -> dict[tuple[str, str], tuple[float, float]]:
    groups = defaultdict(list)
    for crop in crops:
        groups[(crop.scribe, crop.label)].append((float(crop.mask.sum()), ink_height(crop)))

    return {key: (float(np.median([a for a, _ in values])), float(np.median([h for _, h in values]))) for key, values in groups.items()}


def gate_crops(
    crops: list[GlyphCrop],
    scribes: str = "12345",
    word_deviation: float = 0.7,
    glyph_band: float = 0.4,
    size_gate: bool = True,
    speckle_gate: bool = True,
) -> list[GlyphCrop]:
    medians = label_medians(crops)
    kept = []
    for crop in crops:
        if crop.scribe not in scribes or crop.deviation > word_deviation or abs(crop.log_ratio) > glyph_band or crop.mask.sum() < MIN_INK:
            continue

        area, height = medians[(crop.scribe, crop.label)]
        if size_gate and not (AREA_BAND[0] * area <= crop.mask.sum() <= AREA_BAND[1] * area and ink_height(crop) >= MIN_HEIGHT_SHARE * height):
            continue

        if speckle_gate and main_component_share(crop) < MIN_MAIN_COMPONENT_SHARE:
            continue

        kept.append(crop)

    return kept
