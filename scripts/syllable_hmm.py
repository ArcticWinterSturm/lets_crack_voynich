"""
Hypothesis (b) with syllables: every Voynich word writes one plaintext syllable, with free filler.

Same attack as letter_hmm.py, with hidden states = the TOP most frequent syllables of a candidate language
plus one state for all other syllables, transitions fixed to that language's syllable bigrams. Calibration:
a simulated syllable cipher (Italian syllables, every Voynich B word type assigned to one state).
Compared: real minus the same text shuffled inside paragraphs.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/syllable_hmm.py
"""

from __future__ import annotations

import random
import numpy as np
from pathlib import Path
from collections import Counter
from letter_hmm import normalize
from collections import defaultdict
from lexical_share import syllabify
from letter_hmm import held_out_gain
from lines import voynich_paragraphs
from period_battery import load_period_samples

TOP = 150
LANGUAGES = ("italian", "latin", "castilian", "mhg", "oldczech")


def main() -> None:
    rng = random.Random(71)
    samples = load_period_samples(Path("period"))
    streams = {name: syllable_stream(samples[name]) for name in LANGUAGES}
    models = {name: transitions(stream) for name, stream in streams.items()}

    B = [[["".join(w) for w in line] for line in p] for p in voynich_paragraphs("B")]
    texts = {
        "syllable cipher sim (Italian)": cipher(B, streams["italian"], rng),
        "Voynich B": [[w for line in p for w in line] for p in B],
    }
    for name in list(texts):
        texts[f"{name}, shuffled"] = [rng.sample(s, len(s)) for s in texts[name]]

    np_rng = np.random.default_rng(72)
    gains = {}
    for text_name, paragraphs in texts.items():
        train = [s for i, s in enumerate(paragraphs) if i % 2 == 0]
        test = [s for i, s in enumerate(paragraphs) if i % 2 == 1]
        vocabulary = {w: i for i, w in enumerate(sorted({w for s in paragraphs for w in s}))}
        gains[text_name] = {m: held_out_gain(train, test, vocabulary, t, s, np_rng) for m, (t, s) in models.items()}
        print(f"  {text_name:<40}" + "  ".join(f"{m} {g:+.3f}" for m, g in gains[text_name].items()), flush=True)
    for name in ("syllable cipher sim (Italian)", "Voynich B"):
        print(f"  {name + ' real − shuffled':<40}" + "  ".join(f"{m} {gains[name][m] - gains[name + ', shuffled'][m]:+.3f}" for m in models))


def syllable_stream(words: list[str]) -> list[str]:
    return [s for w in words for s in syllabify(normalize(w)) if s]


def transitions(stream: list[str]) -> tuple[np.ndarray, np.ndarray]:
    top = [s for s, _ in Counter(stream).most_common(TOP)]
    index = defaultdict(lambda: TOP, {s: i for i, s in enumerate(top)})
    states = [index[s] for s in stream]
    counts = np.full((TOP + 1, TOP + 1), 0.5)
    for a, b in zip(states, states[1:]):
        counts[a, b] += 1
    start = np.bincount(states, minlength=TOP + 1).astype(float) + 0.5
    return counts / counts.sum(1, keepdims=True), start / start.sum()


def cipher(template: list[list[list[str]]], stream: list[str], rng: random.Random) -> list[list[str]]:
    top = {s for s, _ in Counter(stream).most_common(TOP)}
    units = [s if s in top else "·" for s in stream]
    frequency = Counter(w for p in template for line in p for w in line)
    sets = defaultdict(list)
    for w in frequency:
        sets[rng.choice(sorted(top | {"·"}))].append(w)
    feed = iter(units)
    out = []
    for p in template:
        seq = []
        for line in p:
            for _ in line:
                options = sets[next(feed)] or list(frequency)
                seq.append(rng.choices(options, weights=[frequency[w] for w in options])[0])
        out.append(seq)
    return out


if __name__ == "__main__":
    main()
