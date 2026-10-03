"""
"If there is no information in it, it must be too random or not random enough." (RemoteFox, 1 Oct 2026)

Where does the richness of the Voynich vocabulary come from, if not from a message? People inventing text out
of their heads are poor random sources. Compared in windows of WINDOW consecutive words (the size of the
shortest human samples):
- different words / all words,
- share of the different words that occur once,
- share of the most frequent word,
- the same word twice in a row,
- word pairs that occur more than once in the window,
- bits per word (entropy of the word counts inside the window; at most log2(WINDOW)).

Texts: the human gibberish of Gaskell & Bowern 2022 (data/gibberish, one person per file), the three large
Voynich groups, the content-free generator, Voynich B words shuffled over the whole text (dice with the right
word frequencies), and every period text of at least 12k words (median of its windows).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/human_randomness.py
"""

from __future__ import annotations

import re
import math
import random
import statistics
from pathlib import Path
from gen_a import generate
from pages import voynich_pages
from collections import Counter
from lm_gain import read_text
from lines import voynich_paragraphs

WINDOW = 150
MINIMUM = 12_000
GROUPS = (("H", "A", "1"), ("S", "B", "3"), ("B", "B", "2"))
NAMES = ("different/all", "one-off", "top word", "same twice", "repeated pairs", "bits/word")


def main() -> None:
    people = {}
    for path in sorted(Path("gibberish").glob("*.txt")):
        words = re.findall(r"[^\W\d_]+", path.read_text(encoding="utf-8", errors="replace").lower())
        if len(words) >= WINDOW:
            people[path.stem] = windows(words)
    example = sorted(Path("gibberish").glob("*.txt"))[0]
    print(f"  example of human gibberish ({example.name}): {example.read_text(encoding='utf-8', errors='replace')[:160]!r}\n")

    pages = voynich_pages()
    rows = {}
    for group in GROUPS:
        rows[f"Voynich {'/'.join(group)}"] = windows([w for p in pages if (p.section, p.language, p.hand) == group for w in p.words])
    B = [w for p in voynich_paragraphs("B") for line in p for w in line]
    rows["Voynich B shuffled (dice)"] = windows(random.Random(1).sample(B, len(B)))
    rows["generator gen_a"] = windows([w for p in generate(voynich_paragraphs("B"), random.Random(101)) for line in p for w in line])

    texts = {}
    for path in sorted(Path("period").glob("*.txt")):
        words = read_text(path.stem)
        if len(words) >= MINIMUM:
            texts[path.stem] = windows(words[:6000])

    print(f"  windows of {WINDOW} words; median over windows\n  {'':<30}" + "".join(f"{n:>16}" for n in NAMES))
    for name, values in rows.items():
        print(f"  {name:<30}" + "".join(f"{v:>16.3f}" for v in values))
    for label, group in (("human gibberish", people), ("real texts", texts)):
        print(f"  {label}: {len(group)} samples")
        for position, tag in ((0.05, "5 %"), (0.5, "median"), (0.95, "95 %")):
            cells = ""
            for k in range(len(NAMES)):
                column = sorted(v[k] for v in group.values())
                cells += f"{column[min(int(position * len(column)), len(column) - 1)]:>16.3f}"
            print(f"  {'    ' + tag:<30}{cells}")

    low = min(v[0] for name, v in rows.items() if name.startswith("Voynich ") and "shuffled" not in name)
    print(f"\n  people whose share of different words reaches the lowest Voynich group ({low:.3f}): {sum(v[0] >= low for v in people.values())} of {len(people)}")
    print("  people, different/all sorted: " + " ".join(f"{v[0]:.2f}" for v in sorted(people.values())))


def windows(words: list) -> tuple[float, ...]:
    measured = [measure(words[i : i + WINDOW]) for i in range(0, len(words) - WINDOW + 1, WINDOW)]
    return tuple(statistics.median(m[k] for m in measured) for k in range(len(NAMES)))


def measure(words: list) -> tuple[float, ...]:
    counts = Counter(words)
    pairs = Counter(zip(words, words[1:]))
    return (
        len(counts) / len(words),
        sum(1 for c in counts.values() if c == 1) / len(counts),
        counts.most_common(1)[0][1] / len(words),
        sum(a == b for a, b in zip(words, words[1:])) / (len(words) - 1),
        sum(c for c in pairs.values() if c > 1) / (len(words) - 1),
        -sum(c / len(words) * math.log2(c / len(words)) for c in counts.values()),
    )


if __name__ == "__main__":
    main()
