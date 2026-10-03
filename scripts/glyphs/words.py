from __future__ import annotations

import sys
import numpy as np
from dataclasses import dataclass
from glyphs.eva_text import EvaLine
from glyphs.segment import segment_page
from glyphs.eva_text import read_page_lines
from glyphs.align import TRANSCRIPTION
from glyphs.align import find_ink_segments
from glyphs.align import merge_words_at_commas
from glyphs.align import remove_small_components

MAX_END_JUNK_WIDTH = 100
MIN_END_JUNK_GAP = 45
WIDTH_SIGMA = 0.35
WIDTH_SLACK = 8.0
GAP_SCALE = 20.0
BOUNDARY_GAP_CAP = 40.0
INNER_GAP_FREE = 6.0
LINE_SCALES = (0.85, 1.0, 1.15)
GLYPH_WIDTH_UNITS = {"i": 0.5, "l": 0.6, "r": 0.8, "s": 0.8, "m": 1.6, "n": 0.9}


@dataclass
class WordCandidate:
    page: str
    scribe: str
    line_number: int
    eva: str
    x_start: int
    x_end: int
    line_cost: float
    comma_merged: bool
    strip: np.ndarray

    def crop(self, margin: int = 3) -> np.ndarray:
        return self.strip[:, max(self.x_start - margin, 0) : self.x_end + margin]


def main() -> None:
    candidates = propose_page_words(sys.argv[1])
    print(len(candidates), "candidate words")


def propose_page_words(folio: str) -> list[WordCandidate]:
    eva_lines = read_page_lines(TRANSCRIPTION, folio)
    segmentation = segment_page(folio, len(eva_lines))
    if len(segmentation.curves) != len(eva_lines):
        print(folio, "curve count", len(segmentation.curves), "!= EVA lines", len(eva_lines))
        return []

    prepared = []
    for index, eva_line in enumerate(eva_lines):
        if eva_line.clean:
            strip = remove_small_components(segmentation.line_strip(index))
            prepared.append((eva_line, strip, find_ink_segments(strip)))

    unit = estimate_page_unit(prepared)
    candidates = []
    for eva_line, strip, segments in prepared:
        candidates += propose_line_words(eva_line, strip, segments, unit)

    return candidates


def estimate_page_unit(prepared: list) -> float:
    ratios = []
    for eva_line, _, segments in prepared:
        if len(segments) < 2:
            continue

        units = sum(GLYPH_WIDTH_UNITS.get(ch, 1.0) for word in eva_line.words for ch in word)
        ratios.append((segments[-1][1] - segments[0][0]) / (units + 0.6 * len(eva_line.words)))

    return float(np.percentile(ratios, 60))


def propose_line_words(eva: EvaLine, strip: np.ndarray, segments: list[tuple[int, int]], unit: float) -> list[WordCandidate]:
    if len(segments) < 2:
        return []

    variants = [(eva.words, False)]
    merged = merge_words_at_commas(eva)
    if len(merged) != len(eva.words):
        variants.append((merged, True))

    best = None
    for words, comma_merged in variants:
        for scale in LINE_SCALES:
            result = best_grouping(segments, words, unit * scale)
            if result is not None and (best is None or result[1] < best[1]):
                best = (result[0], result[1], words, comma_merged)

    if best is None:
        return []

    bounds, cost, words, comma_merged = best
    return [WordCandidate(eva.page, eva.scribe, eva.number, word, a, b, cost, comma_merged, strip) for word, (a, b) in zip(words, bounds)]


def best_grouping(segments: list[tuple[int, int]], words: list[str], unit: float) -> tuple[list[tuple[int, int]], float] | None:
    best = None
    for drop_first in (0, 1):
        for drop_last in (0, 1):
            kept = segments[drop_first : len(segments) - drop_last]
            if len(kept) < len(words):
                continue

            if drop_first and not is_end_junk(segments[0], segments[1]):
                continue

            if drop_last and not is_end_junk(segments[-1], segments[-2]):
                continue

            result = group_segments(kept, words, unit)
            if result is not None and (best is None or result[1] < best[1]):
                best = result

    return best


def is_end_junk(segment: tuple[int, int], neighbour: tuple[int, int]) -> bool:
    width = segment[1] - segment[0]
    gap = abs(neighbour[0] - segment[1]) if neighbour[0] > segment[0] else abs(segment[0] - neighbour[1])
    return width <= MAX_END_JUNK_WIDTH and gap >= MIN_END_JUNK_GAP


def group_segments(segments: list[tuple[int, int]], words: list[str], unit: float) -> tuple[list[tuple[int, int]], float] | None:
    count = len(segments)
    expected = np.array([sum(GLYPH_WIDTH_UNITS.get(ch, 1.0) for ch in word) for word in words]) * unit
    gaps = np.array([segments[i + 1][0] - segments[i][1] for i in range(count - 1)], dtype=float)
    cut_reward = np.minimum(np.maximum(gaps, 0), BOUNDARY_GAP_CAP) / GAP_SCALE
    inner_penalty = np.maximum(gaps - INNER_GAP_FREE, 0) / GAP_SCALE
    inner_prefix = np.concatenate([[0.0], np.cumsum(inner_penalty)])
    infinity = float("inf")
    table = np.full((len(words) + 1, count + 1), infinity)
    choice = np.zeros((len(words) + 1, count + 1), dtype=int)
    table[0][0] = 0.0
    for word in range(len(words)):
        for last in range(word, count):
            for first in range(word, last + 1):
                previous = table[word][first]
                if previous == infinity:
                    continue

                width = segments[last][1] - segments[first][0]
                deviation = (width - expected[word]) / (WIDTH_SIGMA * expected[word] + WIDTH_SLACK)
                cost = previous + deviation**2 + (inner_prefix[last] - inner_prefix[first])
                if word > 0:
                    cost -= cut_reward[first - 1]

                if cost < table[word + 1][last + 1]:
                    table[word + 1][last + 1] = cost
                    choice[word + 1][last + 1] = first

    if table[len(words)][count] == infinity:
        return None

    bounds = []
    end = count
    for word in range(len(words), 0, -1):
        first = int(choice[word][end])
        bounds.append((segments[first][0], segments[end - 1][1]))
        end = first

    bounds.reverse()
    return bounds, float(table[len(words)][count] / len(words))


if __name__ == "__main__":
    main()
