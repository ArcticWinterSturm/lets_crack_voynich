"""
Are the frequent words spread evenly through the text, or do they come in page-sized bursts?

A letter cipher (one word per plaintext letter, a fixed key) inherits the evenness of letter frequencies:
the count of a frequent word in a block of text varies like a coin toss. Topical text does not: counts of the
same word in two neighbouring blocks differ more than chance allows.

Measure, for the TOP most frequent types and blocks of SIZE consecutive words:
- adjacent: mean of (c1 - c2)^2 / (c1 + c2) over neighbouring blocks (1 = coin toss, local, immune to sections),
- global: mean variance / mean of the block counts (1 = coin toss, grows with section differences too).

Calibration: the same text shuffled (must give 1), the simulated letter cipher that passes the fact sieve
(bruteforce.py), the content-free generator (gen_a.py), real texts by word and by letter.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/dispersion.py
"""

from __future__ import annotations

import random
import statistics
from gen_a import generate
from burst import adjacent
from burst import overall
from pages import voynich_pages
from collections import Counter
from class_search import read_text
from bruteforce import encipher_text
from lines import voynich_paragraphs

TOP = 100
SIZES = (100, 200, 400)
BANDS = ((0, 20), (20, 100))
SHUFFLES = 20
GROUPS = (("S", "B", "3"), ("H", "A", "1"), ("B", "B", "2"))
CIPHERS = {
    "cipher b1 Italian k=4 nulls 0.5": ("italian", "letter", 4, "fit", 0.5, False, 6, "copy2"),
    "cipher b1 Latin k=8 nulls 0.5": ("latin", "letter", 8, "fit", 0.5, False, 6, "fresh"),
    "cipher b1 Italian k=4 no nulls": ("italian", "letter", 4, "fit", 0.0, False, 6, "fresh"),
    "cipher word Italian k=4 nulls 0.5": ("italian", "word", 4, "fit", 0.5, False, 6, "fresh"),
}
WORKS = {
    "Crescenzi (Italian)": "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
}


def main() -> None:
    rng = random.Random(7)
    texts = {}
    for language in ("B", "A"):
        texts[f"Voynich {language}"] = flatten(voynich_paragraphs(language))
    texts["Voynich B shuffled"] = rng.sample(texts["Voynich B"], len(texts["Voynich B"]))
    template = voynich_paragraphs("B")
    texts["generator gen_a"] = flatten(generate(template, random.Random(101)))
    for name, config in CIPHERS.items():
        texts[name] = flatten(encipher_text(config, random.Random(5)))
    for name, work in WORKS.items():
        words = read_text(work)[:30_000]
        texts[f"{name} words"] = words
        texts[f"{name} letters"] = [c for w in words for c in w if c.isalpha()][:30_000]

    header = "".join(f"{f'adj {size}':>10}{f'glob {size}':>10}" for size in SIZES)
    for low, high in BANDS:
        print(f"\n  types ranked {low + 1}–{high}\n  {'':<36}{'tokens':>8}{header}")
        for name, words in texts.items():
            cells = "".join(f"{adjacent(words, size, low, high):10.2f}{overall(words, size, low, high):10.2f}" for size in SIZES)
            print(f"  {name:<36}{len(words):>8}{cells}", flush=True)

    report_groups(rng)


def report_groups(rng: random.Random) -> None:
    """
    The same measure inside one section written by one hand, against that text shuffled.
    """
    pages = voynich_pages()
    print(f"\n  inside one section and hand, adjacent blocks, types ranked 1–20 (shuffled: mean ± sd of {SHUFFLES})")
    print(f"  {'':<28}{'tokens':>8}" + "".join(f"{f'adj {size}':>10}{'shuffled':>14}" for size in SIZES))
    for section, language, hand in GROUPS:
        words = [w for p in pages if (p.section, p.language, p.hand) == (section, language, hand) for w in p.words]
        cells = ""
        for size in SIZES:
            null = [adjacent(rng.sample(words, len(words)), size, 0, 20) for _ in range(SHUFFLES)]
            cells += f"{adjacent(words, size, 0, 20):10.2f}{statistics.fmean(null):8.2f} ±{statistics.stdev(null):4.2f}"
        print(f"  {f'{section} / {language} / hand {hand}':<28}{len(words):>8}{cells}", flush=True)


def flatten(paragraphs: list) -> list:
    return [w for p in paragraphs for line in p for w in line]


if __name__ == "__main__":
    main()
