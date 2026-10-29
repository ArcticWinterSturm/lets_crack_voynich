"""
Which language does Voynich behave like as a sequence of words, independent of spelling?

Word-level features that survive any letter-level cipher or orthography: coverage of the
10 / 100 most frequent words (analytic vs synthetic languages), type/token and hapax share,
the decay of neighbour coupling with distance, and burstiness (how clumped repeated words are).

Voynich is measured as raw words and as cores (sandhi prefix and final glyph removed, see
log.md: the prefix is conditioned by the previous word, the ending carries no neighbour
information). Calibration: every language split into two interleaved halves; the method
must find a language's other half as its nearest neighbour.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/word_typology.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from collections import Counter
from lines import voynich_paragraphs
from ending_government import excess_information
from period_battery import load_period_samples

TOKENS = 12_000
CHUNK = 500
PREFIXES = (("q", "o"), ("o",), ("d",), ("y",), ("s",), ("q",))
FEATURES = ("top10", "top100", "type_token", "hapax", "coupling_1", "decay_2", "decay_4", "burstiness")

Word = str


def main() -> None:
    rng = random.Random(83)
    samples = load_period_samples(Path("period"))
    texts: dict[str, list[Word]] = {}
    for language, words in samples.items():
        halves = interleaved_halves(words)
        for index, half in enumerate(halves):
            texts[f"{language}#{index + 1}"] = half[:TOKENS]

    voynich = {}
    for language in ("A", "B"):
        lines = [line for p in voynich_paragraphs(language) for line in p]
        words = [w for line in lines for w in line]
        voynich[f"Voynich {language} words"] = ["".join(w) for w in words][:TOKENS]
        voynich[f"Voynich {language} cores"] = [core(w) for w in words][:TOKENS]

    rows = {name: measure(words, rng) for name, words in {**texts, **voynich}.items()}
    scale = {f: statistics.pstdev([r[f] for r in rows.values()]) or 1.0 for f in FEATURES}
    distance = lambda a, b: math.sqrt(sum(((a[f] - b[f]) / scale[f]) ** 2 for f in FEATURES))

    report_calibration(rows, texts, distance)
    print(f"\n  {'':<22}" + "".join(f"{f[:10]:>11}" for f in FEATURES))
    for name in list(voynich) + sorted(texts)[::2]:
        print(f"  {name:<22}" + "".join(f"{rows[name][f]:11.3f}" for f in FEATURES))

    for name in voynich:
        ranked = sorted(texts, key=lambda t: distance(rows[name], rows[t]))
        print(f"\n== nearest to {name}: " + ", ".join(f"{t} {distance(rows[name], rows[t]):.2f}" for t in ranked[:8]))


def interleaved_halves(words: list[str]) -> tuple[list[str], list[str]]:
    chunks = [words[i : i + CHUNK] for i in range(0, len(words), CHUNK)]
    return [w for c in chunks[0::2] for w in c], [w for c in chunks[1::2] for w in c]


def core(word: tuple[str, ...]) -> Word:
    prefix = next((p for p in PREFIXES if word[: len(p)] == p and len(word) > len(p) + 1), ())
    rest = word[len(prefix) :]
    return "".join(rest[:-1]) if len(rest) > 1 else "".join(rest)


def measure(words: list[Word], rng: random.Random) -> dict[str, float]:
    counts = Counter(words)
    ranked = [c for _, c in counts.most_common()]
    n = len(words)
    top = {w for w, _ in counts.most_common(50)}
    bucket = [w if w in top else "<other>" for w in words]
    coupling = {d: excess_information(list(zip(bucket, bucket[d:])), rng) for d in (1, 2, 4)}
    return {
        "top10": sum(ranked[:10]) / n,
        "top100": sum(ranked[:100]) / n,
        "type_token": len(counts) / n,
        "hapax": sum(1 for c in counts.values() if c == 1) / len(counts),
        "coupling_1": coupling[1] / 1000,
        "decay_2": coupling[2] / max(coupling[1], 1e-9),
        "decay_4": coupling[4] / max(coupling[1], 1e-9),
        "burstiness": burstiness(words, counts),
    }


def burstiness(words: list[Word], counts: Counter) -> float:
    """
    Mid-frequency words: coefficient of variation of the gaps between their occurrences (1 = random, >1 = clumped).
    """
    positions: dict[Word, list[int]] = {}
    for i, w in enumerate(words):
        if 5 <= counts[w] <= 50:
            positions.setdefault(w, []).append(i)
    values = []
    for occurrences in positions.values():
        gaps = [b - a for a, b in zip(occurrences, occurrences[1:])]
        mean = statistics.mean(gaps)
        values.append(statistics.pstdev(gaps) / mean)
    return statistics.mean(values)


def report_calibration(rows: dict, texts: dict, distance) -> None:
    names = sorted(texts)
    hits = 0
    misses = []
    for name in names:
        language, half = name.split("#")
        other = f"{language}#{'2' if half == '1' else '1'}"
        nearest = min((t for t in names if t != name), key=lambda t: distance(rows[name], rows[t]))
        hits += nearest == other
        if nearest != other:
            misses.append(f"{name}->{nearest}")
    print(f"== calibration: nearest neighbour of a half is the other half of the same language in {hits}/{len(names)}")
    print("  misses: " + ", ".join(misses))


if __name__ == "__main__":
    main()
