"""
Do Voynich endings carry grammar? Government test.

In a language with inflection, a word decides the ending of the word after it
(Latin "in" -> -e/-o/-am, Italian "la" -> -a). Measured: information (millibits,
above the same pairs re-paired at random) that the identity of the previous word
(top 50 words + "other") carries about the last glyph of the current word, and the
other way round: what the last glyph of a word says about the identity of the next word.
Both also relative to the information in the ending itself (share of its entropy).

Controls on Italian: "stamp" (every token's ending drawn at random: must be ~0) and
"codebook" (every word type gets one fixed random ending: only what word identity carries).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_government.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from forward import abjad
from collections import Counter
from period_battery import voynich_words
from period_battery import load_period_samples

TOP_WORDS = 50
SHUFFLES = 10
LANGUAGES_WITH_ABJAD = ("italian", "latin", "castilian", "mhg", "oldczech")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(23)
    samples = load_period_samples(Path("period"))
    texts: dict[str, list[Word]] = {f"Voynich {k}": [tuple(w) for w in voynich_words(k)] for k in ("A", "B")}
    texts.update({language: [tuple(w) for w in words] for language, words in samples.items()})
    for language in LANGUAGES_WITH_ABJAD:
        texts[f"{language} H14 abjad+finals"] = [tuple(abjad(w, final_forms=True)) for w in samples[language]]

    italian = texts["italian"]
    texts["control: stamp"] = stamp(italian, rng)
    texts["control: codebook"] = codebook(italian, rng)

    print("== previous word -> LAST glyph of this word | previous word -> FIRST glyph of this word | last glyph -> next word")
    print("   (millibits above shuffled; share of that glyph's entropy)")
    rows = []
    for name, words in texts.items():
        top = top_words(words)
        bucket = lambda w: key(w) if key(w) in top else "<other>"
        pairs = [(a, b) for a, b in zip(words, words[1:]) if len(a) > 1 and len(b) > 1]
        to_last = [(bucket(a), b[-1]) for a, b in pairs]
        to_first = [(bucket(a), b[0]) for a, b in pairs]
        last_to_next = [(a[-1], bucket(b)) for a, b in pairs]

        last_share = excess_information(to_last, rng) / 1000 / entropy(Counter(e for _, e in to_last))
        first_share = excess_information(to_first, rng) / 1000 / entropy(Counter(s for _, s in to_first))
        rows.append((last_share, name, excess_information(to_last, rng), first_share, excess_information(to_first, rng), excess_information(last_to_next, rng)))

    for last_share, name, last, first_share, first, onward in sorted(rows, reverse=True):
        print(f"  {name:<28}{last:6.0f} mbit {last_share:5.1%}   | {first:6.0f} mbit {first_share:5.1%}   | {onward:6.0f} mbit")


def key(word: Word) -> str:
    return "".join(word)


def top_words(words: list[Word]) -> set[str]:
    return {w for w, _ in Counter(key(w) for w in words).most_common(TOP_WORDS)}


def stamp(words: list[Word], rng: random.Random) -> list[Word]:
    endings, weights = ending_distribution(words)
    return [w[:-1] + (rng.choices(endings, weights)[0],) if len(w) > 1 else w for w in words]


def codebook(words: list[Word], rng: random.Random) -> list[Word]:
    endings, weights = ending_distribution(words)
    fixed: dict[Word, str] = {}
    output = []
    for w in words:
        if len(w) <= 1:
            output.append(w)
            continue

        if w not in fixed:
            fixed[w] = rng.choices(endings, weights)[0]
        output.append(w[:-1] + (fixed[w],))

    return output


def ending_distribution(words: list[Word]) -> tuple[list[str], list[int]]:
    counts = Counter(w[-1] for w in words if len(w) > 1)
    return list(counts), list(counts.values())


def excess_information(pairs: list[tuple[str, str]], rng: random.Random) -> float:
    firsts = [a for a, _ in pairs]
    seconds = [b for _, b in pairs]
    null = [mutual_information(list(zip(firsts, rng.sample(seconds, len(seconds))))) for _ in range(SHUFFLES)]
    return 1000 * (mutual_information(pairs) - statistics.mean(null))


def mutual_information(pairs: list[tuple[str, str]]) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


if __name__ == "__main__":
    main()
