"""
Can the statistics of word endings tell the language? (RemoteFox: English has almost no endings, Czech has many.)

For samples of SIZE words, with the ending taken as the last one or two letters (glyphs for Voynich):
- endings to cover 90 %: how many different two-letter endings make up 90 % of the words,
- bits in the last letter, bits in the last two letters,
- endings per stem: for stems (word without its last letter) seen at least 5 times, how many different
  last letters they take,
- ending given stem: how uncertain the last letter is once the rest of the word is known (bits),
- families: share of word types that have a sibling differing only in the last letter.

Calibration: three disjoint samples per language group; a sample is assigned the language of its nearest
other sample. If that works, the measure sees the language; then see where Voynich falls.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_typology.py
"""

from __future__ import annotations

import math
import numpy as np
from pathlib import Path
from pages import voynich_pages
from collections import Counter
from collections import defaultdict
from period_battery import load_period_samples

SIZE = 10_000
NAMES = ("cover 90 %", "bits last", "bits last 2", "endings/stem", "ending|stem", "families")


def main() -> None:
    samples = {}
    for language, words in load_period_samples(Path("period")).items():
        for i in range(len(words) // SIZE):
            samples[language, i] = words[i * SIZE : (i + 1) * SIZE]
    pages = voynich_pages()
    voynich = {
        "Voynich B stars": [w for p in pages if (p.section, p.language) == ("S", "B") for w in p.words],
        "Voynich B balneo+rest": [w for p in pages if p.language == "B" and p.section != "S" for w in p.words],
        "Voynich A": [w for p in pages if p.language == "A" for w in p.words],
    }
    for name, words in voynich.items():
        samples[name, 0] = words[:SIZE]

    keys = list(samples)
    table = np.array([features(samples[k]) for k in keys])
    languages = [k for k in keys if not k[0].startswith("Voynich")]
    reference = np.array([table[keys.index(k)] for k in languages])
    mean, sd = reference.mean(0), reference.std(0)
    scaled = (table - mean) / sd

    hits = 0
    for k in languages:
        i = keys.index(k)
        others = [j for j, other in enumerate(keys) if other != k and not other[0].startswith("Voynich")]
        nearest = min(others, key=lambda j: np.linalg.norm(scaled[i] - scaled[j]))
        hits += keys[nearest][0] == k[0]
    print(f"  calibration: {hits}/{len(languages)} samples have a sample of the same language as nearest neighbour ({len({k[0] for k in languages})} languages)")

    print(f"\n  {'':<24}" + "".join(f"{n:>14}" for n in NAMES))
    by_language = defaultdict(list)
    for k in languages:
        by_language[k[0]].append(table[keys.index(k)])
    rows = [(np.mean(v, 0), name) for name, v in by_language.items()]
    for name in voynich:
        rows.append((table[keys.index((name, 0))], name))
    for values, name in sorted(rows, key=lambda row: row[0][4]):
        print(f"  {name:<24}" + "".join(f"{v:>14.2f}" for v in values))

    for name in voynich:
        i = keys.index((name, 0))
        distances = sorted((float(np.linalg.norm(scaled[i] - (np.mean(v, 0) - mean) / sd)), language) for language, v in by_language.items())
        print(f"\n  {name}: distance in standard deviations of the language spread; nearest " + ", ".join(f"{language} {d:.1f}" for d, language in distances[:5]))
        print("    how far outside the range of all languages each number is (0 = inside): " + ", ".join(f"{n} {outside(table[i][j], reference[:, j]):+.1f} sd" for j, n in enumerate(NAMES)))
    spread = [float(np.linalg.norm((a - b) / sd)) for v in by_language.values() for x, a in enumerate(v) for b in v[x + 1 :]]
    print(f"\n  for scale: two samples of the same language are {np.median(spread):.1f} apart (median), different languages {np.median([np.linalg.norm((np.mean(a, 0) - np.mean(b, 0)) / sd) for x, a in enumerate(by_language.values()) for b in list(by_language.values())[x + 1 :]]):.1f}")


def outside(value: float, reference: np.ndarray) -> float:
    if value > reference.max():
        return (value - reference.max()) / reference.std()
    if value < reference.min():
        return (value - reference.min()) / reference.std()
    return 0.0


def features(words: list) -> list[float]:
    words = [tuple(w) for w in words if len(w) >= 1]
    last2 = Counter(w[-2:] for w in words)
    covered, cover = 0, 0
    for _, count in last2.most_common():
        covered += count
        cover += 1
        if covered >= 0.9 * len(words):
            break

    stems = defaultdict(Counter)
    for w in words:
        if len(w) >= 3:
            stems[w[:-1]][w[-1]] += 1
    frequent = [endings for endings in stems.values() if sum(endings.values()) >= 5]
    total = sum(sum(endings.values()) for endings in stems.values())
    conditional = sum(sum(endings.values()) / total * entropy(endings) for endings in stems.values())
    types = {w for w in words if len(w) >= 3}
    family = sum(1 for w in types if len({v for v in stems[w[:-1]]}) > 1) / len(types)
    return [
        cover,
        entropy(Counter(w[-1] for w in words)),
        entropy(last2),
        sum(len(e) for e in frequent) / len(frequent),
        conditional,
        family,
    ]


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


if __name__ == "__main__":
    main()
