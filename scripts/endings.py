"""
Word endings: grammar, stamp, or scribal inertia?

For word pairs at distance d (same page, different core) measure how often both
words share the same ending, relative to the same page with its words shuffled.
Grammatical agreement gives a sharp peak at small d, an independent stamp gives
a flat 1.0, a scribe sticking to an ending gives a slow decay.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/endings.py
"""

from __future__ import annotations

import re
import random
import statistics
from pathlib import Path
from box.language.padding import la_ma
from variants import merge
from q_marker import read_lines
from collections import Counter
from variants import FREE_VARIANTS
from markov_match import plain_words

GLYPHS = re.compile(r"c[ktpf]h|ch|i+|.")
PAGE = 280
MAX_WORDS = 30_000
DISTANCES = (1, 2, 3, 5, 10)
SHUFFLES = 20

Word = tuple[str, ...]
Page = list[Word]


def main() -> None:
    rng = random.Random(1)
    italian = corpus_pages(plain_words(Path("italian_boccaccio.txt").read_text()))
    texts = {
        "Voynich A": voynich_pages("A"),
        "Voynich B": voynich_pages("B"),
        "Voynich A interior": voynich_pages("A", interior_only=True),
        "Voynich B interior": voynich_pages("B", interior_only=True),
        "Voynich A in-line": voynich_lines("A"),
        "Voynich B in-line": voynich_lines("B"),
        "Latin": corpus_pages(Path("latin_caesar.txt").read_text().lower().split()),
        "Italian": italian,
        "Czech": corpus_pages(plain_words(Path("czech_babicka.txt").read_text())),
        "Italian la/ma": corpus_pages([la_ma("".join(w)) for page in italian for w in page]),
    }

    for k in (1, 2, 3):
        texts_k = dict(texts)
        texts_k["control: stamp"] = stamp_endings(italian, k, rng)
        texts_k["control: inertia 0.5"] = sticky_endings(italian, k, 0.5, rng)

        print(f"\n== ending = last {k} glyph(s); same-ending rate observed / shuffled within page (± sd of shuffles)")
        print(f"  {'':<22}" + "".join(f"{'d=' + str(d):>14}" for d in DISTANCES) + "   pairs d=1")
        for name, pages in texts_k.items():
            report_profile(name, pages, k, rng)


def voynich_pages(language: str, interior_only: bool = False) -> list[Page]:
    variants = dict(FREE_VARIANTS, sh="ch")
    pages: dict[str, Page] = {}
    for line in read_lines(Path("ZL3b-n.txt")):
        if line.locus_type != "P" or line.language != language:
            continue

        words = line.words[1:-1] if interior_only else line.words
        words = [merge(w, variants) for w in words if "?" not in w]
        pages.setdefault(line.page, []).extend(tuple(GLYPHS.findall(w)) for w in words)

    return list(pages.values())


def voynich_lines(language: str) -> list[Page]:
    """
    Every paragraph line as its own "page", so shuffling keeps words on their line.
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    return [
        [tuple(GLYPHS.findall(merge(w, variants))) for w in line.words if "?" not in w]
        for line in read_lines(Path("ZL3b-n.txt"))
        if line.locus_type == "P" and line.language == language
    ]


def corpus_pages(words: list[str]) -> list[Page]:
    words = words[:MAX_WORDS]
    return [[tuple(w) for w in words[i : i + PAGE]] for i in range(0, len(words), PAGE)]


def stamp_endings(pages: list[Page], k: int, rng: random.Random) -> list[Page]:
    """
    Keep each core, replace its ending with one drawn independently from the ending frequencies.
    """
    endings = Counter(w[-k:] for page in pages for w in page if len(w) > k)
    population, weights = list(endings), list(endings.values())
    return [
        [w[:-k] + rng.choices(population, weights)[0] if len(w) > k else w for w in page]
        for page in pages
    ]


def sticky_endings(pages: list[Page], k: int, stickiness: float, rng: random.Random) -> list[Page]:
    """
    Like stamp_endings, but with probability `stickiness` the scribe repeats the previous ending.
    """
    endings = Counter(w[-k:] for page in pages for w in page if len(w) > k)
    population, weights = list(endings), list(endings.values())
    output = []
    for page in pages:
        previous = rng.choices(population, weights)[0]
        new_page = []
        for w in page:
            if len(w) <= k:
                new_page.append(w)
                continue

            if rng.random() >= stickiness:
                previous = rng.choices(population, weights)[0]
            new_page.append(w[:-k] + previous)
        output.append(new_page)

    return output


def report_profile(name: str, pages: list[Page], k: int, rng: random.Random) -> None:
    cells = []
    for d in DISTANCES:
        observed, _ = same_ending_rate(pages, k, d)
        null = [same_ending_rate(shuffled(pages, rng), k, d)[0] for _ in range(SHUFFLES)]
        mean = statistics.mean(null)
        cells.append(f"{observed / mean:6.2f} ±{statistics.stdev(null) / mean:4.2f}")

    pairs = same_ending_rate(pages, k, 1)[1]
    print(f"  {name:<22}" + "".join(f"{c:>14}" for c in cells) + f"   {pairs:>9}")


def same_ending_rate(pages: list[Page], k: int, d: int) -> tuple[float, int]:
    same = total = 0
    for page in pages:
        for a, b in zip(page, page[d:]):
            if len(a) <= k or len(b) <= k or a[:-k] == b[:-k]:
                continue

            total += 1
            same += a[-k:] == b[-k:]

    return same / total, total


def shuffled(pages: list[Page], rng: random.Random) -> list[Page]:
    return [rng.sample(page, len(page)) for page in pages]


if __name__ == "__main__":
    main()
