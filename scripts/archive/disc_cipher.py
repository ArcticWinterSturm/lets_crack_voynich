"""
Would a cipher disc of cores and endings, turned once a sheet, leave a trace of the order of the letters?

The device (figure images/mechanismus/m1_kotouce.svg): a word is two letters, the first gives the core from a
fixed ring, the second the ending from a disc that is turned by a random step every 300 words. Every text of
data/period is written with it (its 18 commonest letters, the cores by frequency) and the stream of cores is
measured as in core_gain.py: what the core of a word says about the core of the next word. The same for the
letters shuffled before writing, and for the manuscript.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/disc_cipher.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from core_gain import gain
from core_gain import cores
from lm_gain import read_text
from collections import Counter
from lines import voynich_paragraphs
from mechanism_figures import DISC_CORES

LETTERS = 18
WORDS = 12000
SHEET = 300
LINE = 10


def main() -> None:
    for language in "AB":
        print(f"  Voynich {language}: core -> next core {gain(cores(voynich_paragraphs(language))):.3f}", flush=True)
    real, mixed, even = [], [], []
    for path in sorted(Path("period").glob("*.txt")):
        letters = [c for word in read_text(path.stem) for c in word][: 2 * WORDS]
        if len(letters) < 2 * WORDS:
            continue
        common = [c for c, _ in Counter(letters).most_common(LETTERS)]
        letters = [c for c in letters if c in common]
        real.append((measure(letters, common), path.stem))
        shuffled = list(letters)
        random.Random(1).shuffle(shuffled)
        mixed.append(measure(shuffled, common))
    values = sorted(v for v, _ in real)
    print(f"  {len(values)} texts written with the disc: lowest {values[0]:.3f}   5 % {values[len(values) // 20]:.3f}   median {statistics.median(values):.3f}   highest {values[-1]:.3f}   at most 0.005 in {sum(v <= 0.005 for v in values)}")
    print(f"  the same letters shuffled: median {statistics.median(mixed):.3f}   highest {max(mixed):.3f}")
    print("  lowest: " + "; ".join(f"{name[:30]} {v:.3f}" for v, name in sorted(real)[:6]))


def measure(letters: list[str], common: list[str]) -> float:
    stream = [DISC_CORES[common.index(first)] or "-" for first in letters[::2]]
    return gain([stream[i : i + LINE] for i in range(0, len(stream), LINE)])


if __name__ == "__main__":
    main()
