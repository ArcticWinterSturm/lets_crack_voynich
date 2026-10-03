"""
Line tracing for pages whose paragraphs sit in several separate text blocks (balneological pages,
herbal pages with a drawing in the middle).

The paragraph line counts come from the transcription. One comb per paragraph (equal line pitch,
paragraph order fixed, at least a small gap between paragraphs) is placed on the row-ink profile by
dynamic programming; each paragraph is then traced by the single-block tracer of segment.py.
"""

from __future__ import annotations

import cv2
import numpy as np
from glyphs.segment import SCAN_DIR
from glyphs.segment import binarize
from glyphs.segment import LineCurve
from glyphs.segment import trim_block
from glyphs.segment import trace_lines
from glyphs.segment import RECENTRE_ROUNDS
from glyphs.segment import recentre_curves
from glyphs.segment import PageSegmentation
from glyphs.segment import clear_page_edges
from scipy.ndimage import gaussian_filter1d
from glyphs.segment import assign_components
from glyphs.segment import drop_junk_components

MIN_BLOCK_SHARE = 0.08
PITCH_RANGE = (40, 70)
PITCH_SEARCH = (-2.0, -1.0, 0.0, 1.0, 2.0)
PARAGRAPH_GAP = 0.3
MERGE_GAP = 1.6
NEGATIVE = -1e18


def find_text_blocks(ink: np.ndarray) -> list[tuple[int, int, int, int]]:
    density = cv2.GaussianBlur(ink.astype(np.float32), (0, 0), 40)
    dense = (density > 0.35 * np.percentile(density, 97)).astype(np.uint8)
    dense = cv2.morphologyEx(dense, cv2.MORPH_OPEN, np.ones((60, 60)))
    count, _, stats, _ = cv2.connectedComponentsWithStats(dense)
    largest = stats[1:, cv2.CC_STAT_AREA].max()
    blocks = []
    for label in range(1, count):
        x, y, w, h, area = stats[label]
        if area >= MIN_BLOCK_SHARE * largest:
            blocks.append(trim_block(ink, int(x), int(y), int(w), int(h)))

    return blocks


def estimate_pitch(ink: np.ndarray, block: tuple[int, int, int, int]) -> float:
    x, y, w, h = block
    profile = gaussian_filter1d(ink[y : y + h, x : x + w].sum(1).astype(float), 4)
    profile -= profile.mean()
    correlation = np.correlate(profile, profile, "full")[len(profile) - 1 :]
    lags = np.arange(PITCH_RANGE[0], min(PITCH_RANGE[1], len(correlation) - 1))
    return float(lags[np.argmax(correlation[lags])])


def comb_scores(profile: np.ndarray, counts: list[int], pitch: float) -> np.ndarray:
    rows = len(profile)
    positions = np.arange(rows)
    scores = np.full((len(counts), rows), NEGATIVE)
    for paragraph, count in enumerate(counts):
        valid = rows - int((count - 1) * pitch) - 1
        total = np.zeros(valid)
        for tooth in range(count):
            total += profile[(positions[:valid] + tooth * pitch).astype(int)]

        scores[paragraph, :valid] = total

    return scores


def place_paragraphs(profile: np.ndarray, counts: list[int], pitch: float) -> tuple[list[int], float]:
    scores = comb_scores(profile, counts, pitch)
    rows = len(profile)
    best = scores[0].copy()
    origin = np.zeros((len(counts), rows), dtype=int)
    for paragraph in range(1, len(counts)):
        span = int(counts[paragraph - 1] * pitch + PARAGRAPH_GAP * pitch)
        running = np.maximum.accumulate(best)
        running_at = np.zeros(rows, dtype=int)
        current = 0
        for y in range(rows):
            if best[y] > best[current]:
                current = y

            running_at[y] = current

        new_best = np.full(rows, NEGATIVE)
        for y in range(span, rows):
            if running[y - span] > NEGATIVE / 2:
                new_best[y] = running[y - span] + scores[paragraph, y]
                origin[paragraph, y] = running_at[y - span]

        best = new_best

    y = int(np.argmax(best))
    total = float(best[y])
    starts = [y]
    for paragraph in range(len(counts) - 1, 0, -1):
        y = int(origin[paragraph, y])
        starts.append(y)

    return starts[::-1], total


def group_paragraphs(starts: list[int], counts: list[int], pitch: float) -> list[tuple[int, int]]:
    groups, first = [], 0
    for index in range(1, len(counts)):
        gap = starts[index] - (starts[index - 1] + counts[index - 1] * pitch)
        if gap > MERGE_GAP * pitch:
            groups.append((first, index))
            first = index

    groups.append((first, len(counts)))
    return groups


def segment_page_blocks(scan: str, paragraph_counts: list[int]) -> tuple[PageSegmentation | None, list[int]]:
    """
    Returns the segmentation and, for every curve, the index of the transcription line it traces.
    """
    ink = clear_page_edges(drop_junk_components(binarize(cv2.imread(str(SCAN_DIR / f"{scan}.jpg")))))
    blocks = find_text_blocks(ink)
    pitch0 = estimate_pitch(ink, max(blocks, key=lambda block: block[2] * block[3]))
    x0 = min(b[0] for b in blocks)
    x1 = max(b[0] + b[2] for b in blocks)
    profile = gaussian_filter1d(ink[:, x0:x1].sum(1).astype(float), 6)
    profile = np.minimum(profile, 2 * np.median(profile[profile > 0]))
    placements = [(*place_paragraphs(profile, paragraph_counts, pitch0 + delta), pitch0 + delta) for delta in PITCH_SEARCH]
    starts, _, pitch = max(placements, key=lambda item: item[1])
    groups = group_paragraphs(starts, paragraph_counts, pitch)
    curves, rows = [], []
    block_ink = np.zeros_like(ink)
    for first, last in groups:
        top = int(starts[first] - 0.5 * pitch)
        count = sum(paragraph_counts[first:last])
        height = int((starts[last - 1] + paragraph_counts[last - 1] * pitch) - top)
        group_ink = np.zeros_like(ink)
        group_ink[top : top + height, x0:x1] = ink[top : top + height, x0:x1]
        block_ink += group_ink
        traced = trace_lines(group_ink, (x0, top, x1 - x0, height), count)
        if len(traced) != count:
            traced = [
                LineCurve(np.array([0.0, starts[paragraph] + k * pitch]), x0, x1)
                for paragraph in range(first, last)
                for k in range(paragraph_counts[paragraph])
            ]

        curves += traced
        rows += list(range(sum(paragraph_counts[:first]), sum(paragraph_counts[:first]) + count))

    if not curves:
        return None, []

    count, labels, stats, _ = cv2.connectedComponentsWithStats(block_ink, connectivity=8)
    components = assign_components(labels, stats, curves)
    for _ in range(RECENTRE_ROUNDS):
        curves = recentre_curves(curves, components)
        components = assign_components(labels, stats, curves)

    print(scan, "pitch", pitch, "paragraphs", paragraph_counts, "starts", starts, "traced", len(rows), flush=True)
    return PageSegmentation(scan, block_ink, labels, (x0, min(starts), x1 - x0, 0), curves, components), rows
