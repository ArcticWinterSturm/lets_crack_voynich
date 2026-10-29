"""
Is a word of the manuscript a syllable, now that the glued words are cut apart? (RemoteFox, 4 Oct 2026)

"A word is a syllable" was put aside because syllables have a small closed vocabulary and the manuscript a large
open one (FAKTA C2: words written once 0.66 against 0.33, different words per word 0.19 against 0.08). That was
measured on the text as written. With the glued words cut apart the manuscript has half to a third of the
vocabulary, so the same measures are taken again, on streams of units of the same length:

manuscript  The words of language B in the four corpora of scripts/metrics.py.
syllables   The syllables of TEXTS texts in the Latin script, split at vowel nuclei (syllable_id.syllabify),
            written one after another without the spaces of the text. A cipher that writes one sign for a
            syllable has exactly these numbers.
words       The words of the same texts.

Measures, on the first SIZE units: different units in the first HALF and how many of them once; units written
once among all units; how the vocabulary grows from HALF to SIZE; entropy of a unit; the share of the ten
commonest; the length of a unit; and two measures of order: repeated pairs of neighbours against the stream
shuffled, and what a unit says about the next one (the COMMON commonest units and "other", bits above the
stream shuffled).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/syllable_units.py > syllable_units_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import statistics
from pathlib import Path
from metrics import STACKS
from lm_gain import read_text
from collections import Counter
from syllable_id import syllabify

SIZE = 20000
HALF = 10000
COMMON = 60
SHUFFLES = 5
TEXTS = 40
VOWELS = "aeiouy"
LATIN_SHARE = 0.97
TEXT_BYTES = 200_000
KEYS = ("different", "once", "once of all", "growth", "entropy", "top ten", "length", "pairs", "next")
HEAD = f"  {'':<40} {'diff.':>6} {'once':>5} {'of all':>6} {'growth':>6} {'entr.':>6} {'top10':>6} {'length':>6} {'pairs':>6} {'next':>6}"


def main() -> None:
    print(f"units: the first {SIZE}; different units and those written once in the first {HALF}; growth = different in {SIZE} / different in {HALF};")
    print(f"pairs = repeated pairs of neighbours against the stream shuffled; next = bits a unit says about the next one ({COMMON} commonest and other), above shuffled")
    print(HEAD)
    for stack, layers in STACKS.items():
        units = [w for paragraph in corpus.paragraphs(layers + ("merged",), language="B") for line in paragraph for w in line]
        print(told(f"manuscript B, {stack}", measured(units)))

    syllables, words = [], []
    for name in chosen_texts():
        text = read_text(name)
        stream = [s for word in text for s in syllabify(word, VOWELS)]
        if len(stream) < SIZE or len(text) < SIZE:
            continue

        syllables.append((name, measured(stream)))
        words.append((name, measured(text)))

    for label, rows in (("syllables", syllables), ("words", words)):
        print(f"\n{label} of {len(rows)} texts")
        print(HEAD)
        for name, row in sorted(rows, key=lambda item: item[1]["once"]):
            print(told(name[:40], row))
        for label_, pick in (("lowest", min), ("median", statistics.median), ("highest", max)):
            print(told(f"{label_} of the {label}", {key: pick(row[key] for _, row in rows) for key in KEYS}))


def chosen_texts() -> list[str]:
    large = sorted(p.stem for p in Path("period").glob("*.txt") if p.stat().st_size >= TEXT_BYTES)
    latin = [name for name in large if latin_share(name) >= LATIN_SHARE]
    return latin[:: max(len(latin) // TEXTS, 1)][:TEXTS]


def latin_share(name: str) -> float:
    sample = "".join(read_text(name)[:2000])
    return sum(c in "abcdefghijklmnopqrstuvwxyz" for c in sample) / max(len(sample), 1)


def measured(units: list) -> dict[str, float]:
    units = units[:SIZE]
    rng = random.Random(4)
    half, whole = Counter(units[:HALF]), Counter(units)
    return {
        "different": len(half),
        "once": sum(n == 1 for n in half.values()) / len(half),
        "once of all": sum(n == 1 for n in half.values()) / HALF,
        "growth": len(whole) / len(half),
        "entropy": -sum(n / len(units) * math.log2(n / len(units)) for n in whole.values()),
        "top ten": sum(n for _, n in whole.most_common(10)) / len(units),
        "length": statistics.fmean(len(u) for u in units),
        "pairs": repeated(units) / statistics.fmean(repeated(rng.sample(units, len(units))) for _ in range(SHUFFLES)),
        "next": information(units, whole) - statistics.fmean(information(rng.sample(units, len(units)), whole) for _ in range(SHUFFLES)),
    }


def repeated(units: list) -> float:
    seen, again = set(), 0
    for pair in zip(units, units[1:]):
        again += pair in seen
        seen.add(pair)
    return again / len(units)


def information(units: list, counts: Counter) -> float:
    common = {unit for unit, _ in counts.most_common(COMMON)}
    classes = [unit if unit in common else None for unit in units]
    pairs = Counter(zip(classes, classes[1:]))
    first, second = Counter(classes[:-1]), Counter(classes[1:])
    whole = len(classes) - 1
    return sum(n / whole * math.log2(n * whole / (first[a] * second[b])) for (a, b), n in pairs.items())


def told(label: str, row: dict[str, float]) -> str:
    return (
        f"  {label:<40} {row['different']:>6.0f} {row['once']:>5.0%} {row['once of all']:>6.1%} {row['growth']:>6.2f} {row['entropy']:>6.2f}"
        f" {row['top ten']:>6.0%} {row['length']:>6.2f} {row['pairs']:>6.2f} {row['next']:>6.3f}"
    )


if __name__ == "__main__":
    main()
