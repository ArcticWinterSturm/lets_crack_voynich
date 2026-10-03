"""
Two layers in the Voynich word? Which glyphs keep a steady rate through the text and which drift with the sheet.

1. Per glyph: swing of its rate between blocks of SIZE words beyond what shuffling the words gives
   (relative standard deviation of the underlying rate, percent), inside one section and hand.
2. Words reduced to a skeleton (only the glyphs of a chosen set kept): are the frequent skeletons spread
   like a coin toss (adjacent-block dispersion 1), unlike the frequent whole words?

Calibration of 2: Italian and Latin words reduced to consonants or to vowels, the content-free generator
and the simulated letter cipher reduced like Voynich.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/layers.py
"""

from __future__ import annotations

import math
import random
import statistics
from gen_a import generate
from burst import adjacent
from pages import voynich_pages
from collections import Counter
from lm_gain import read_text
from bruteforce import encipher_text
from lines import voynich_paragraphs

GROUPS = (("H", "A", "1"), ("S", "B", "3"), ("B", "B", "2"))
SIZE = 200
SHUFFLES = 40
FILLER = ("e", "o", "a", "y", "q", "i")
REDUCTIONS = {
    "whole word": lambda w: w,
    "skeleton (no e o a y q i)": lambda w: tuple(g for g in w if g not in FILLER),
    "skeleton without e only": lambda w: tuple(g for g in w if g != "e"),
    "filler only (e o a y q i)": lambda w: tuple(g for g in w if g in FILLER),
    "gallows + bench pattern": lambda w: tuple(g for g in w if g in ("k", "p", "ckh", "cph", "ch")),
}
WORKS = {
    "Crescenzi (Italian)": "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "Platearius (Latin)": "latin_platearius_practica",
    "Herbarium Egerton (Latin)": "latin_herbarium_egerton747",
}

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(41)
    pages = voynich_pages()
    texts = {f"Voynich {'/'.join(group)}": [w for p in pages if (p.section, p.language, p.hand) == group for w in p.words] for group in GROUPS}
    report_glyphs(texts, rng)

    template = voynich_paragraphs("B")
    texts["generator gen_a"] = [w for p in generate(template, random.Random(101)) for line in p for w in line]
    cipher = encipher_text(("italian", "letter", 4, "fit", 0.5, False, 6, "copy2"), random.Random(5))
    texts["cipher b1"] = [w for p in cipher for line in p for w in line]
    print(f"\n  dispersion of the 20 most frequent values in neighbouring blocks of {SIZE} words (1 = coin toss); in brackets: distinct values, share of words covered by the 20")
    print(f"  {'':<26}" + "".join(f"{name[:26]:>30}" for name in REDUCTIONS))
    for name, words in texts.items():
        print(f"  {name:<26}" + "".join(f"{cell(list(map(reduce, words))):>30}" for reduce in REDUCTIONS.values()), flush=True)

    print(f"\n  calibration on real texts (first 10 000 words)\n  {'':<26}{'whole word':>30}{'consonants only':>30}{'vowels only':>30}")
    for name, work in WORKS.items():
        words = read_text(work)[:10_000]
        consonants = ["".join(c for c in w if c not in "aeiouy") for w in words]
        vowels = ["".join(c for c in w if c in "aeiouy") for w in words]
        print(f"  {name:<26}" + "".join(f"{cell(stream):>30}" for stream in (words, consonants, vowels)), flush=True)


def cell(stream: list) -> str:
    counts = Counter(stream)
    covered = sum(c for _, c in counts.most_common(20)) / len(stream)
    return f"{adjacent(stream, SIZE, 0, 20):.2f} ({len(counts)}, {covered:.0%})"


def report_glyphs(texts: dict[str, list[Word]], rng: random.Random) -> None:
    glyphs = [g for g, _ in Counter(g for words in texts.values() for w in words for g in w).most_common(18)]
    print(f"  swing of a glyph's rate between blocks of {SIZE} words, percent beyond shuffled words (glyph share of all glyphs in brackets)")
    print(f"  {'':<8}" + "".join(f"{name:>22}" for name in texts))
    rows = []
    for glyph in glyphs:
        cells, swings = [], []
        for words in texts.values():
            value = swing(words, glyph, rng)
            share = sum(w.count(glyph) for w in words) / sum(map(len, words))
            swings.append(value)
            cells.append(f"{value:.0%} ({share:.1%})")
        rows.append((statistics.fmean(swings), glyph, cells))
    for _, glyph, cells in sorted(rows):
        print(f"  {glyph:<8}" + "".join(f"{c:>22}" for c in cells))


def swing(words: list[Word], glyph: str, rng: random.Random) -> float:
    def variance(sequence: list[Word]) -> tuple[float, float]:
        counts = [sum(w.count(glyph) for w in sequence[i : i + SIZE]) for i in range(0, len(sequence) - SIZE + 1, SIZE)]
        return statistics.variance(counts), statistics.fmean(counts)

    observed, mean = variance(words)
    null = statistics.fmean(variance(rng.sample(words, len(words)))[0] for _ in range(SHUFFLES))
    return math.sqrt(max(observed - null, 0)) / mean


if __name__ == "__main__":
    main()
