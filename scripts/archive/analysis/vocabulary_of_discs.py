"""
How could two small discs give the vocabulary of the manuscript? (RemoteFox, 3 Oct 2026)

Two discs of 17 places and a ring of 3 write at most 867 words; Voynich B has some 3300 different words in
20 000 and two thirds of them stand once. Four ways to get there are counted on the syllables of real texts,
without building the words themselves: only how many different written words come out and how many stand once.
- one setting a syllable (the 867 commonest syllables have a setting, the others share them),
- the same, but a syllable without a setting of its own is spelled with two settings written as one word,
- the same, and the scribe writes every setting in one of a few free shapes (two free choices of two shapes,
  taken 70 : 30 and 80 : 20, as the pairs k/t and ain/aiin run in the manuscript),
- one written word for every word of the text: the settings of its syllables written together.
For every way: different words in the first 20 000, the share standing once, and the settings in a written word.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/vocabulary_of_discs.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from collections import Counter
from lm_gain import read_text
from syllable_id import syllabify
from lines import voynich_paragraphs

SETTINGS = 867
WORDS = 20000
VOWELS = "aeiouy"
WAYS = ("one setting a syllable", "rare syllables spelled with two settings", "the same with free shapes", "one written word for a word of the text", "the same with free shapes ")


def main() -> None:
    for language in "AB":
        words = ["".join(w) for p in voynich_paragraphs(language) for line in p for w in line][:WORDS]
        print(f"  Voynich {language}: {len(words)} words, {report(words)}")
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    rows = {way: [] for way in WAYS}
    plain_rows = []
    for name in sorted(groups.values()):
        plain = [w for w in read_text(name) if w]
        if sum(c in "abcdefghijklmnopqrstuvwxyz" for w in plain[:4000] for c in w) < 0.9 * sum(len(w) for w in plain[:4000]):
            continue
        rng = random.Random(name)
        split = [syllabify(w, VOWELS) for w in plain[: 3 * WORDS]]
        rank = {s: i for i, (s, _) in enumerate(Counter(s for w in split for s in w).most_common())}
        plain_rows.append(measure(plain[:WORDS]))

        def setting(syllable: str) -> tuple[int, ...]:
            r = rank[syllable]
            return (r,) if r < SETTINGS else (r % SETTINGS, (r // SETTINGS) % SETTINGS)

        def shape(word: tuple) -> tuple:
            return word + (rng.random() < 0.3, rng.random() < 0.2)

        streams = {
            WAYS[0]: [(rank[s] % SETTINGS,) for w in split for s in w],
            WAYS[1]: [setting(s) for w in split for s in w],
            WAYS[3]: [tuple(x for s in w for x in setting(s)) for w in split],
        }
        streams[WAYS[2]] = [shape(w) for w in streams[WAYS[1]]]
        streams[WAYS[4]] = [shape(w) for w in streams[WAYS[3]]]
        for way, stream in streams.items():
            if len(stream) >= WORDS:
                kinds, once = measure(stream[:WORDS])
                size = statistics.mean(len([x for x in w if not isinstance(x, bool)]) for w in stream[:WORDS])
                rows[way].append((kinds, once, size))
    print(f"\n  {len(plain_rows)} texts in Latin script; the words of the texts themselves: different words median {statistics.median(k for k, _ in plain_rows):.0f}, standing once {statistics.median(o for _, o in plain_rows):.0%}")
    for way, values in rows.items():
        kinds, once, size = (sorted(v[k] for v in values) for k in range(3))
        print(f"   {way:<42}{len(values)} texts   different words: median {statistics.median(kinds):6.0f} ({kinds[0]:.0f} .. {kinds[-1]:.0f})   standing once: median {statistics.median(once):.0%} ({once[0]:.0%} .. {once[-1]:.0%})   settings in a word {statistics.median(size):.2f}")


def measure(words: list) -> tuple[int, float]:
    seen = Counter(words)
    return len(seen), sum(n == 1 for n in seen.values()) / len(seen)


def report(words: list) -> str:
    kinds, once = measure(words)
    return f"different words {kinds}, standing once {once:.0%}"


if __name__ == "__main__":
    main()
