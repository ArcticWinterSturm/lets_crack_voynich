"""
Do runs of `i` in the transcription (i, ii, iii) correspond to that many strokes in the image?

For every run of i glyphs whose crops passed the gates, the crops are joined into one strip and the vertical
strokes are counted as peaks of the column ink profile. The count is read from the ink, not from the cuts inside the run.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/iruns2.py
"""

from __future__ import annotations

import numpy as np
from collections import Counter
from glyphs.crop import GlyphCrop
from glyphs.analysis2 import TIERS
from collections import defaultdict
from glyphs.gates import gate_crops
from scipy.signal import find_peaks
from glyphs.crops2 import load_crops2
from scipy.ndimage import gaussian_filter1d

PEAK_PROMINENCE = 0.3
SMOOTHING = 1.2
ADJACENT = 3


def find_runs(crops: list[GlyphCrop]) -> list[list[GlyphCrop]]:
    by_line = defaultdict(list)
    for crop in crops:
        if crop.label == "i":
            by_line[(crop.page, crop.line)].append(crop)

    runs = []
    for members in by_line.values():
        members.sort(key=lambda crop: crop.span[0])
        current = [members[0]]
        for crop in members[1:]:
            previous = current[-1]
            if crop.position == previous.position + 1 and crop.word == previous.word and crop.span[0] - previous.span[1] <= ADJACENT:
                current.append(crop)
            else:
                runs.append(current)
                current = [crop]

        runs.append(current)

    return runs


def run_length_in_word(run: list[GlyphCrop]) -> int:
    word, position = run[0].word, run[0].position
    length = 0
    while position + length < len(word) and word[position + length] == "i":
        length += 1

    return length


def stroke_count(run: list[GlyphCrop]) -> tuple[int, float]:
    mask = np.hstack([crop.mask for crop in run])
    profile = np.pad(gaussian_filter1d(mask.sum(0).astype(float), SMOOTHING), 2)
    peaks, _ = find_peaks(profile, prominence=PEAK_PROMINENCE * profile.max())
    return len(peaks), mask.shape[1]


def main() -> None:
    for tier, (word_deviation, glyph_band) in TIERS.items():
        crops = gate_crops(load_crops2(), word_deviation=word_deviation, glyph_band=glyph_band)
        print(f"\ntier {tier}")
        for scribe in ("all", "1", "2", "3", "5"):
            chosen = crops if scribe == "all" else [c for c in crops if c.scribe == scribe]
            table = defaultdict(Counter)
            widths = defaultdict(list)
            for run in find_runs(chosen):
                length = run_length_in_word(run)
                if len(run) != length or length > 3:
                    continue

                strokes, width = stroke_count(run)
                table[length][min(strokes, 4)] += 1
                widths[length].append(width)

            cells = []
            for length in (1, 2, 3):
                total = sum(table[length].values())
                if total >= 10:
                    exact = table[length][length] / total
                    cells.append(f"run {length}: n={total}, strokes 1/2/3/4+ = " + "/".join(f"{table[length][k] / total:.2f}" for k in (1, 2, 3, 4)) + f", exact {exact:.2f}, median width {np.median(widths[length]):.0f}")

            print(f"  scribe {scribe}: " + " | ".join(cells))


if __name__ == "__main__":
    main()
