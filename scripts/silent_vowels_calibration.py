"""
Scribes left out vowels only now and then, not all of them. Do the plain models without a silent set still see such
a text as a language?

Text      the held-out Latin of Language("latin", "medieval") (the last tenth of the group, never trained on), one
          window of WINDOW letters from a fixed seed; every vowel (the classes a e i o u of the medieval fold, u
          also v and w) dropped at random with probability p, p in 0, 0.1, 0.3, 0.6, 1 (one fixed seed per p).
Models    (a) Language.bits of the latin model without a silent set (interpolated trigram), on the window as classes;
          (b) floor 3's letter bigrams (kostra_alphabet.bigram_arrays, alphabet BASE, no silent set), the window
              folded onto BASE (kostra_alphabet.fold_word) and scored as one run;
          for comparison at p = 1 the same two with the silent set vowels (Language(silent="vowels"), the bigrams of
          kostra_alphabet --silent vowels).
Null      per model and text the 5 % quantile of the bits over DRAWS shuffles of the same letters
          (language_model.threshold); the text is above the threshold (looks like a language) when its bits are
          below it. Margin = threshold - bits.
Control   p = 0 under (a) and (b) must be well below its threshold (the detectors work on the full text).
Prediction (before the run): p = 0.1 still clearly a language for both, p = 0.3 still below the threshold with a
          smaller margin, p = 0.6 near or at the threshold for (b), still below for (a); p = 1 without the set
          barely or not, with the set clearly.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/silent_vowels_calibration.py > silent_vowels_calibration_run.txt
"""

from __future__ import annotations

import sys
import math
import random
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra_alphabet as p3  # noqa: E402
from language_model import VOWELS  # noqa: E402
from language_model import Language  # noqa: E402
from language_model import threshold  # noqa: E402

WINDOW = 4000
DRAWS = 100
PS = (0.0, 0.1, 0.3, 0.6, 1.0)
SEED = 18


def main() -> None:
    plain = Language("latin", "medieval")
    silent = Language("latin", "medieval", silent="vowels")
    window = plain.control(WINDOW + 2000, random.Random(SEED))
    print(f"== vowels dropped at random from {len(window)} held-out letters of latin (medieval fold), {DRAWS} shuffles per threshold (5 % quantile)")
    print(f"   {'p':>4} {'model':<34} {'letters':>7} {'bits':>6} {'threshold':>9} {'margin':>7}  language?")
    for p in PS:
        text = drop_vowels(window, p, random.Random(SEED * 1000 + int(p * 100)))[:WINDOW]
        report(p, "(a) trigram, no silent set", text, plain.bits)
        report(p, "(b) floor 3 bigrams BASE, no set", p3.fold_word("".join(text), p3.BASE), bigram_scorer("none"))
        if p == 1.0:
            report(p, "(a) trigram, silent vowels", text, silent.bits)
            report(p, "(b) floor 3 bigrams BASE, vowels", p3.fold_word("".join(text), p3.BASE), bigram_scorer("vowels"))


def drop_vowels(stream: list[str], p: float, rng: random.Random) -> list[str]:
    return [c for c in stream if c not in VOWELS or rng.random() >= p]


def bigram_scorer(silent: str):
    """Bits per letter of a stream folded onto BASE as one run under floor 3's bigrams."""
    start, pair = p3.bigram_arrays("latin", p3.BASE, silent)

    def bits(stream) -> float:
        codes = np.array([p3.BASE.index(c) for c in stream])
        if not len(codes):
            return math.inf
        return float((start[codes[0]] + pair[codes[:-1], codes[1:]].sum()) / len(codes))

    return bits


def report(p: float, name: str, text, score) -> None:
    rng = random.Random(SEED)
    bits = score(text)
    floor = threshold(score, text, rng, DRAWS, 0.05)
    print(f"   {p:>4.1f} {name:<34} {len(text):>7} {bits:>6.2f} {floor:>9.2f} {floor - bits:>+7.2f}  {'yes' if bits < floor else 'NO'}", flush=True)


if __name__ == "__main__":
    main()
