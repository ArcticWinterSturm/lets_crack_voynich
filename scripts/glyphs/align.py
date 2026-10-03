from __future__ import annotations

import cv2
import sys
import numpy as np
from pathlib import Path
from dataclasses import dataclass
from glyphs.eva_text import EvaLine
from glyphs.segment import segment_page
from glyphs.eva_text import read_page_lines

TRANSCRIPTION = Path("ZL3b-n.txt")
MIN_STRIP_COMPONENT_AREA = 25
MAX_END_JUNK_WIDTH = 100
MIN_END_JUNK_GAP = 45
THRESHOLDS = range(8, 60)
MIN_GAP_MARGIN = 1
WIDTH_RATIO_RANGE = (0.3, 3.0)
GLYPH_WIDTH_UNITS = {"i": 0.5, "l": 0.6, "r": 0.8, "s": 0.8, "m": 1.6, "n": 0.9}


@dataclass
class WordBox:
    eva: str
    x_start: int
    x_end: int


@dataclass
class AlignedLine:
    page: str
    scribe: str
    number: int
    strip: np.ndarray
    words: list[WordBox]
    comma_merged: bool
    gap_margin: float


def main() -> None:
    for folio in sys.argv[1:]:
        lines, total = align_page(folio)
        words = sum(len(line.words) for line in lines)
        print(folio, "clean lines", total, "aligned", len(lines), "words", words)


def align_page(folio: str) -> tuple[list[AlignedLine], int]:
    eva_lines = read_page_lines(TRANSCRIPTION, folio)
    segmentation = segment_page(folio, len(eva_lines))
    if len(segmentation.curves) != len(eva_lines):
        print(folio, "curve count", len(segmentation.curves), "!= EVA lines", len(eva_lines))
        return [], sum(line.clean for line in eva_lines)

    aligned = []
    for index, eva_line in enumerate(eva_lines):
        if not eva_line.clean:
            continue

        line = align_line(eva_line, remove_small_components(segmentation.line_strip(index)))
        if line is not None:
            aligned.append(line)

    return aligned, sum(line.clean for line in eva_lines)


def align_line(eva: EvaLine, strip: np.ndarray) -> AlignedLine | None:
    segments = find_ink_segments(strip)
    if len(segments) < 2:
        return None

    variants = [(eva.words, False)]
    merged = merge_words_at_commas(eva)
    if len(merged) != len(eva.words):
        variants.append((merged, True))

    candidates = []
    for words, comma_merged in variants:
        for boxes, margin in group_by_gap_threshold(segments, words):
            candidates.append((margin, boxes, words, comma_merged))

    if not candidates:
        return None

    margin, boxes, words, comma_merged = max(candidates, key=lambda c: c[0])
    return AlignedLine(eva.page, eva.scribe, eva.number, strip, [WordBox(w, a, b) for w, (a, b) in zip(words, boxes)], comma_merged, margin)


def group_by_gap_threshold(segments: list[tuple[int, int]], words: list[str]) -> list[tuple[list[tuple[int, int]], float]]:
    """
    Groupings of ink segments into exactly len(words) words by a single gap threshold.

    Leading and trailing narrow groups isolated by a wide gap (paragraph stars,
    strays) may be dropped. A grouping is kept when the smallest word gap exceeds
    the largest within-word gap by MIN_GAP_MARGIN pixels and the word widths are
    proportional to the glyph counts of the EVA words.

    Returns:
        (word x-intervals, margin in pixels) for every accepted grouping.
    """
    accepted = []
    seen = set()
    for threshold in THRESHOLDS:
        groups = split_at_gaps(segments, threshold)
        for drop_first in (0, 1):
            for drop_last in (0, 1):
                kept = groups[drop_first : len(groups) - drop_last]
                if len(kept) != len(words):
                    continue

                if drop_first and not is_end_junk(groups[0], groups[1]):
                    continue

                if drop_last and not is_end_junk(groups[-1], groups[-2]):
                    continue

                key = tuple(kept_group_bounds(kept))
                if key in seen:
                    continue

                seen.add(key)
                margin = gap_margin(kept, segments)
                if margin >= MIN_GAP_MARGIN and widths_are_plausible(kept, words):
                    accepted.append((list(key), float(margin)))

    return accepted


def split_at_gaps(segments: list[tuple[int, int]], threshold: int) -> list[list[tuple[int, int]]]:
    groups = [[segments[0]]]
    for previous, current in zip(segments, segments[1:]):
        if current[0] - previous[1] >= threshold:
            groups.append([current])
        else:
            groups[-1].append(current)

    return groups


def kept_group_bounds(groups: list[list[tuple[int, int]]]) -> list[tuple[int, int]]:
    return [(group[0][0], group[-1][1]) for group in groups]


def is_end_junk(group: list[tuple[int, int]], neighbour: list[tuple[int, int]]) -> bool:
    width = group[-1][1] - group[0][0]
    gap = min(abs(neighbour[0][0] - group[-1][1]), abs(group[0][0] - neighbour[-1][1]))
    return width <= MAX_END_JUNK_WIDTH and gap >= MIN_END_JUNK_GAP


def gap_margin(groups: list[list[tuple[int, int]]], segments: list[tuple[int, int]]) -> float:
    bounds = kept_group_bounds(groups)
    inside = [seg for seg in segments if seg[0] >= bounds[0][0] and seg[1] <= bounds[-1][1]]
    boundaries = {end for _, end in bounds[:-1]}
    word_gaps = [inside[i + 1][0] - inside[i][1] for i in range(len(inside) - 1) if inside[i][1] in boundaries]
    inner_gaps = [inside[i + 1][0] - inside[i][1] for i in range(len(inside) - 1) if inside[i][1] not in boundaries]
    if not word_gaps:
        return 1e9

    return min(word_gaps) - (max(inner_gaps) if inner_gaps else 0)


def widths_are_plausible(groups: list[list[tuple[int, int]]], words: list[str]) -> bool:
    bounds = kept_group_bounds(groups)
    widths = np.array([b - a for a, b in bounds], dtype=float)
    expected = np.array([sum(GLYPH_WIDTH_UNITS.get(ch, 1.0) for ch in word) for word in words])
    ratios = widths / expected
    ratios = ratios / np.median(ratios)
    return bool(WIDTH_RATIO_RANGE[0] <= ratios.min() and ratios.max() <= WIDTH_RATIO_RANGE[1])


def merge_words_at_commas(eva_line: EvaLine) -> list[str]:
    merged = [eva_line.words[0]]
    for gap, word in zip(eva_line.gaps, eva_line.words[1:]):
        if gap == ",":
            merged[-1] += word
        else:
            merged.append(word)

    return merged


def remove_small_components(strip: np.ndarray) -> np.ndarray:
    count, labels, stats, _ = cv2.connectedComponentsWithStats(strip, connectivity=8)
    keep = stats[:, cv2.CC_STAT_AREA] >= MIN_STRIP_COMPONENT_AREA
    keep[0] = False
    return keep[labels].astype(np.uint8)


def find_ink_segments(strip: np.ndarray) -> list[tuple[int, int]]:
    occupied = strip.any(0)
    edges = np.diff(np.concatenate([[0], occupied.astype(int), [0]]))
    starts = np.flatnonzero(edges == 1)
    ends = np.flatnonzero(edges == -1)
    return list(zip(starts.tolist(), ends.tolist()))


if __name__ == "__main__":
    main()
