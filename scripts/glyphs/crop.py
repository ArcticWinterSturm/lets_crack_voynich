from __future__ import annotations

import numpy as np
from dataclasses import dataclass


@dataclass
class GlyphCrop:
    label: str
    scribe: str
    page: str
    word: str
    position: int
    mask: np.ndarray
    thumbnail: np.ndarray
    width: int
    word_cost: float = 0.0
    deviation: float = 0.0
    line: int = 0
    span: tuple[int, int] = (0, 0)
    same_word_support: int = 0
    log_ratio: float = 0.0
    method: str = ""
