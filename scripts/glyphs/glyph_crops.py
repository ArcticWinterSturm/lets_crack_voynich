from __future__ import annotations

import cv2
import sys
import pickle
import numpy as np
from pathlib import Path
from glyphs.crop import GlyphCrop
from glyphs.hmm import GlyphSlices
from glyphs.build_words import load_words
from glyphs.hmm import split_words_into_glyphs

CACHE = Path("scans/glyph_crops.pkl")
THUMB_ROWS = 24
THUMB_COLUMNS = 16
MIN_GLYPH_COLUMNS = 3


def main() -> None:
    _, kept = load_words()
    crops = crops_from_slices(split_words_into_glyphs(kept))
    CACHE.write_bytes(pickle.dumps(crops))
    print(len(crops), "glyph crops")


def load_crops() -> list[GlyphCrop]:
    return pickle.loads(CACHE.read_bytes())


def crops_from_slices(slices: list[GlyphSlices]) -> list[GlyphCrop]:
    crops = []
    for item in slices:
        for position, (label, (start, end)) in enumerate(zip(item.word.eva, item.spans)):
            if end - start < MIN_GLYPH_COLUMNS:
                continue

            mask = item.mask[:, start:end]
            crops.append(GlyphCrop(label, item.word.scribe, item.word.page, item.word.eva, position, mask, make_thumbnail(mask), end - start))

    return crops


def make_thumbnail(mask: np.ndarray) -> np.ndarray:
    resized = cv2.resize(mask.astype(np.float32), (THUMB_COLUMNS, THUMB_ROWS), interpolation=cv2.INTER_AREA)
    return cv2.GaussianBlur(resized, (0, 0), 0.8)


if __name__ == "__main__":
    main()
