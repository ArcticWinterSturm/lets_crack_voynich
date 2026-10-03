from __future__ import annotations

import numpy as np
from dataclasses import dataclass
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from glyphs.crop import GlyphCrop

PCA_COMPONENTS = 30
MIN_LABEL_CROPS = 25
MIN_CROP_AREA = 80
MIN_CROP_WIDTH = 8


@dataclass
class Dataset:
    features: np.ndarray
    labels: np.ndarray
    scribes: np.ndarray
    crops: list[GlyphCrop]


def build_dataset(crops: list[GlyphCrop], min_label_crops: int = MIN_LABEL_CROPS) -> Dataset:
    crops = [crop for crop in crops if crop.width >= MIN_CROP_WIDTH and crop.mask.sum() >= MIN_CROP_AREA]
    labels = np.array([crop.label for crop in crops])
    names, counts = np.unique(labels, return_counts=True)
    frequent = set(names[counts >= min_label_crops].tolist())
    chosen = [crop for crop in crops if crop.label in frequent]
    return Dataset(embed(chosen), np.array([c.label for c in chosen]), np.array([c.scribe for c in chosen]), chosen)


def embed(crops: list[GlyphCrop]) -> np.ndarray:
    thumbnails = np.stack([crop.thumbnail.ravel() for crop in crops])
    extra = np.array([[np.log(crop.width), *vertical_extent(crop)] for crop in crops])
    scaled = StandardScaler().fit_transform(np.hstack([thumbnails, extra]))
    return PCA(PCA_COMPONENTS, random_state=0).fit_transform(scaled)


def vertical_extent(crop: GlyphCrop) -> tuple[float, float]:
    rows = np.flatnonzero(crop.mask.any(1))
    if len(rows) == 0:
        return 0.0, 0.0

    return float(rows[0]), float(rows[-1])


def embed_shape_only(crops: list[GlyphCrop], components: int = PCA_COMPONENTS) -> np.ndarray:
    """
    PCA of the size-normalised thumbnails alone: no width, no vertical position, so the ink shape is all that is left.
    """
    thumbnails = np.stack([crop.thumbnail.ravel() for crop in crops])
    return PCA(components, random_state=0).fit_transform(StandardScaler().fit_transform(thumbnails))
