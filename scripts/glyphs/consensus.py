from __future__ import annotations

import cv2
import sys
import numpy as np
from collections import defaultdict
from glyphs.words import WordCandidate
from glyphs.words import propose_page_words

THUMB_HEIGHT = 32
THUMB_WIDTH = 96
MIN_GROUP_SIZE = 3
SUPPORT_RADIUS = 0.75
MIN_SUPPORT = 1


def main() -> None:
    candidates = []
    for folio in sys.argv[1:]:
        candidates += propose_page_words(folio)

    kept = filter_by_consensus(candidates)
    print(len(candidates), "candidates ->", len(kept), "kept by consensus")


def filter_by_consensus(candidates: list[WordCandidate]) -> list[WordCandidate]:
    """
    Keep candidates that look like at least MIN_SUPPORT other candidates
    carrying the same EVA word. Words seen fewer than MIN_GROUP_SIZE times are dropped.

    Repeated words in a transcription should repeat in the image; a badly
    cut or contaminated crop resembles nothing else in its group.
    """
    groups: dict[tuple[str, str], list[WordCandidate]] = defaultdict(list)
    for candidate in candidates:
        groups[(candidate.scribe, candidate.eva)].append(candidate)

    kept = []
    for members in groups.values():
        if len(members) < MIN_GROUP_SIZE:
            continue

        thumbs = np.stack([make_thumbnail(member) for member in members])
        flat = thumbs.reshape(len(members), -1)
        distances = np.sqrt(((flat[:, None, :] - flat[None, :, :]) ** 2).sum(2))
        radius = SUPPORT_RADIUS * np.median(distances[np.triu_indices(len(members), 1)])
        support = (distances < radius).sum(1) - 1
        kept += [member for member, s in zip(members, support) if s >= MIN_SUPPORT]

    return kept


def make_thumbnail(candidate: WordCandidate) -> np.ndarray:
    crop = candidate.crop().astype(np.float32)
    thumb = cv2.resize(crop, (THUMB_WIDTH, THUMB_HEIGHT), interpolation=cv2.INTER_AREA)
    return cv2.GaussianBlur(thumb, (0, 0), 1.5)


if __name__ == "__main__":
    main()
