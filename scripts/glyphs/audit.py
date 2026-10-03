"""
Audit sheets: random crops with their EVA label and word, numbered, for judging crop correctness by eye.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/audit.py
"""

from __future__ import annotations

import cv2
import numpy as np
from pathlib import Path
from glyphs.crop import GlyphCrop
from glyphs.analysis2 import TIERS
from glyphs.gates import gate_crops
from glyphs.montage import make_tile
from glyphs.crops2 import load_crops2

OUTPUT_DIR = Path("../images/glyphs")
PER_ROW = 12
ROWS = 8


def tile_with_caption(crop: GlyphCrop, number: int) -> np.ndarray:
    tile = cv2.cvtColor(make_tile(crop), cv2.COLOR_GRAY2BGR)
    tile = cv2.resize(tile, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_NEAREST)
    caption = np.full((30, tile.shape[1], 3), 255, np.uint8)
    cv2.putText(caption, f"{number}:{crop.label}", (2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (0, 0, 200), 1)
    marked = crop.word[: crop.position] + "[" + crop.word[crop.position] + "]" + crop.word[crop.position + 1 :]
    cv2.putText(caption, marked[:12], (2, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (60, 60, 60), 1)
    return np.vstack([caption, tile])


def audit_sheet(crops: list[GlyphCrop], path: Path, seed: int = 0) -> None:
    rng = np.random.RandomState(seed)
    chosen = [crops[i] for i in rng.permutation(len(crops))[: PER_ROW * ROWS]]
    tiles = [tile_with_caption(crop, number) for number, crop in enumerate(chosen)]
    rows = [np.hstack(tiles[start : start + PER_ROW]) for start in range(0, len(tiles) - PER_ROW + 1, PER_ROW)]
    cv2.imwrite(str(path), np.vstack(rows))


def main() -> None:
    crops = load_crops2()
    for tier, (word_deviation, glyph_band) in TIERS.items():
        for scribe in "12345":
            gated = gate_crops(crops, scribes=scribe, word_deviation=word_deviation, glyph_band=glyph_band)
            if len(gated) >= PER_ROW * ROWS:
                audit_sheet(gated, OUTPUT_DIR / f"audit_{tier}_s{scribe}.png")


if __name__ == "__main__":
    main()
