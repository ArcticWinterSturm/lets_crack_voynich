from __future__ import annotations

import cv2
import sys
import numpy as np
from pathlib import Path
from collections import defaultdict
from glyphs.crop import GlyphCrop
from glyphs.glyph_crops import load_crops

OUTPUT_DIR = Path("../images/glyphs")
TILE_ROWS = 80
TILE_COLUMNS = 56
PER_ROW = 20
MAX_TILES = 100


def main() -> None:
    crops = load_crops()
    by_label: dict[str, list[GlyphCrop]] = defaultdict(list)
    for crop in crops:
        by_label[crop.label].append(crop)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for label, members in sorted(by_label.items(), key=lambda item: -len(item[1])):
        if len(members) >= 8:
            save_montage(members, OUTPUT_DIR / f"eva_{label}.png", label)

    print("saved", len([m for m in by_label.values() if len(m) >= 8]), "montages")


def save_montage(crops: list[GlyphCrop], path: Path, title: str) -> None:
    rng = np.random.RandomState(0)
    chosen = [crops[i] for i in rng.permutation(len(crops))[:MAX_TILES]]
    tiles = [make_tile(crop) for crop in chosen]
    rows = []
    for start in range(0, len(tiles), PER_ROW):
        row = tiles[start : start + PER_ROW]
        row += [np.full((TILE_ROWS, TILE_COLUMNS), 255, np.uint8)] * (PER_ROW - len(row))
        rows.append(np.hstack(row))

    header = np.full((22, rows[0].shape[1]), 255, np.uint8)
    cv2.putText(header, f"{title}  n={len(crops)}", (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.55, 0, 1)
    cv2.imwrite(str(path), np.vstack([header] + rows))


def make_tile(crop: GlyphCrop) -> np.ndarray:
    tile = np.full((TILE_ROWS, TILE_COLUMNS), 255, np.uint8)
    mask = crop.mask
    width = min(mask.shape[1], TILE_COLUMNS - 2)
    left = (TILE_COLUMNS - width) // 2
    tile[:, left : left + width] = 255 - mask[:, :width] * 255
    tile[:, 0] = 200
    return tile


if __name__ == "__main__":
    main()
