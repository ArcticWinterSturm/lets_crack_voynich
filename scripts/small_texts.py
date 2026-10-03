"""
Short texts made of "unknown words" (magical prayers and name lists, invented languages) against Voynich.

These texts have only 2-5 thousand words, too few for the scans. So everything is measured on the first
WORDS words, and the same is done with windows of WORDS words of Voynich and with the first WORDS words of
every period text, so that small-sample effects are the same for all.

Measures: bits per glyph, positional rigidity, share of one-off words, different/all words (forward.py
fingerprint); endings for 90 % of words and endings per stem (ending_typology.py); coupling of the last glyph
with the next first glyph above the same words shuffled (bits); the same word twice in a row.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/small_texts.py
"""

from __future__ import annotations

import re
import math
import random
import statistics
import unicodedata
from pathlib import Path
from collections import Counter
from lm_gain import read_text
from forward import fingerprint
from multiprocessing import Pool
from ending_typology import features
from lines import voynich_paragraphs

WORDS = 2000
NAMES = ("bits/glyph", "rigidity", "one-off", "different/all", "end. 90 %", "end./stem", "seam", "same twice")
CONTROLS = Path("controls")


def main() -> None:
    rows = {}
    for path in sorted(CONTROLS.glob("magic/*.txt")):
        text = unicodedata.normalize("NFD", path.read_text(encoding="utf-8").lower())
        words = re.findall(r"[^\W\d_]+", "".join(c for c in text if not unicodedata.combining(c)))
        if len(words) >= WORDS:
            rows[path.stem[:44]] = measure([tuple(w) for w in words[:WORDS]])

    voynich = {}
    for language in ("B", "A"):
        words = [w for p in voynich_paragraphs(language) for line in p for w in line]
        voynich[language] = [measure(words[i : i + WORDS]) for i in range(0, len(words) - WORDS + 1, WORDS)]

    with Pool(4) as pool:
        texts = [r for r in pool.imap_unordered(scan, sorted(Path("period").glob("*.txt"))) if r]

    print(f"  first {WORDS} words of every text\n  {'':<46}" + "".join(f"{n:>14}" for n in NAMES))
    for name, values in rows.items():
        print(f"  {name:<46}" + "".join(f"{v:>14.3f}" for v in values))
    for language, windows in voynich.items():
        for label, pick in (("minimum", min), ("median", statistics.median), ("maximum", max)):
            print(f"  {f'Voynich {language}, {len(windows)} windows: {label}':<46}" + "".join(f"{pick(w[k] for w in windows):>14.3f}" for k in range(len(NAMES))))
    for label, position in (("5 %", 0.05), ("median", 0.5), ("95 %", 0.95)):
        cells = ""
        for k in range(len(NAMES)):
            column = sorted(t[k] for t in texts)
            cells += f"{column[min(int(position * len(column)), len(column) - 1)]:>14.3f}"
        print(f"  {f'{len(texts)} period texts: {label}':<46}{cells}")


def scan(path: Path) -> tuple[float, ...] | None:
    words = read_text(path.stem)
    if len(words) < WORDS:
        return None
    return measure([tuple(w) for w in words[:WORDS]])


def measure(words: list[tuple[str, ...]]) -> tuple[float, ...]:
    rng = random.Random(1)
    print_ = fingerprint([list(w) for w in words])
    typology = features(words)
    pairs = [(a[-1], b[0]) for a, b in zip(words, words[1:])]
    shuffled = []
    for _ in range(5):
        order = rng.sample(words, len(words))
        shuffled.append(information([(a[-1], b[0]) for a, b in zip(order, order[1:])]))
    return (
        print_["bits_per_glyph"],
        print_["positional_rigidity"],
        print_["hapax_share"],
        print_["type_token"],
        typology[0],
        typology[3],
        information(pairs) - statistics.fmean(shuffled),
        sum(a == b for a, b in zip(words, words[1:])) / (len(words) - 1),
    )


def information(pairs: list[tuple[str, str]]) -> float:
    def entropy(counts: Counter) -> float:
        total = sum(counts.values())
        return -sum(c / total * math.log2(c / total) for c in counts.values())

    return entropy(Counter(a for a, _ in pairs)) + entropy(Counter(b for _, b in pairs)) - entropy(Counter(pairs))


if __name__ == "__main__":
    main()
