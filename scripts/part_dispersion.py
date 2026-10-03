"""
Which part of the Voynich word carries the page: the prefix, the core or the ending?

Every word is cut into prefix + core + ending (core_matching.py). Inside one section written by one hand:
- information a page gives about each part (plug-in mutual information minus the same text shuffled, millibits),
- the same for the ending once the core is known (endings shuffled among words with the same core) and for
  the core once the ending is known,
- relative swing of the most frequent values of each part between neighbouring blocks: how many percent the
  underlying rate moves beyond coin-toss noise.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/part_dispersion.py
"""

from __future__ import annotations

import math
import random
import statistics
from pages import Page
from burst import reshuffle
from gen_a import generate
from pages import voynich_pages
from collections import Counter
from lm_gain import read_text
from word_parts import parts
from collections import defaultdict
from burst import page_information
from bruteforce import encipher_text
from lines import voynich_paragraphs

GROUPS = (("S", "B", "3"), ("H", "A", "1"), ("B", "B", "2"))
SHUFFLES = 30
SIZE = 200
TOP = 8
LIMIT = 6000
BLOCKS = (100, 400)
WORKS = (
    "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "latin_herbarium_egerton747",
    "latin_macer_floridus",
    "latin_platearius_practica",
    "castilian_macer_herbolario_ms",
    "oldczech_herbar_se_zdravovedou",
    "occitan_vertutz_de_las_herbas_princeton",
    "italianmed_ricettario_galante_sec16",
)

Word = tuple[str, ...]
Parts = tuple[str, str, str]


def main() -> None:
    rng = random.Random(9)
    pages = voynich_pages()
    for group in GROUPS:
        members = [p for p in pages if (p.section, p.language, p.hand) == group and len(p.words) >= 40]
        tokens = [[parts(w) for w in p.words] for p in members]
        print(f"\n=== section {group[0]}, language {group[1]}, hand {group[2]}: {len(members)} pages, {sum(map(len, tokens))} words")
        report_information(tokens, rng)
        report_swing(tokens, rng)
    report_calibration(pages, rng)


def report_calibration(pages: list[Page], rng: random.Random) -> None:
    """
    Page information of a 16-valued ending and a 7-valued start in equal blocks: Voynich against real herbals,
    the content-free generator and the simulated letter cipher.
    """
    streams = {}
    for group in GROUPS:
        words = [parts(w) for p in pages if (p.section, p.language, p.hand) == group for w in p.words]
        streams[f"Voynich {'/'.join(group)}"] = ([t[2] for t in words], [t[0] for t in words])
    template = voynich_paragraphs("B")
    generated = {
        "generator gen_a": generate(template, random.Random(101)),
        "cipher b1 Italian k=4 nulls 0.5": encipher_text(("italian", "letter", 4, "fit", 0.5, False, 6, "copy2"), random.Random(5)),
    }
    for name, text in generated.items():
        words = [parts(w) for p in text for line in p for w in line]
        streams[name] = ([t[2] for t in words], [t[0] for t in words])
    for name in WORKS:
        words = [w for w in read_text(name) if len(w) > 1]
        streams[name.split("_", 1)[1][:30]] = (coarse([w[-2:] for w in words], 15), coarse([w[0] for w in words], 6))

    print(f"\n=== calibration: information of a block about the ending (16 values) and the start (7 values), first {LIMIT} words, millibits above shuffled")
    print(f"  {'':<34}" + "".join(f"{f'ending/{size}':>14}{f'start/{size}':>12}" for size in BLOCKS))
    for name, (endings, starts) in streams.items():
        cells = ""
        for size in BLOCKS:
            for stream in (endings, starts):
                blocks = [stream[i : i + size] for i in range(0, min(len(stream), LIMIT) - size + 1, size)]
                nulls = [page_information(reshuffle(blocks, rng)) for _ in range(10)]
                cells += f"{1000 * (page_information(blocks) - statistics.fmean(nulls)):>12.0f}"
            cells += "  "
        print(f"  {name:<34}{cells}", flush=True)


def coarse(values: list[str], keep: int) -> list[str]:
    top = {v for v, _ in Counter(values).most_common(keep)}
    return [v if v in top else "*" for v in values]


def report_information(tokens: list[list[Parts]], rng: random.Random) -> None:
    views = {
        "whole word": lambda t: t,
        "prefix": lambda t: t[0],
        "core": lambda t: t[1],
        "ending": lambda t: t[2],
        "prefix + core": lambda t: t[:2],
        "core + ending": lambda t: t[1:],
    }
    print(f"  information of the page about a part (millibits above shuffled, ± sd of {SHUFFLES} shuffles; values = number of distinct values)")
    for name, view in views.items():
        observed = page_information([[view(t) for t in page] for page in tokens])
        nulls = [page_information(reshuffle([[view(t) for t in page] for page in tokens], rng)) for _ in range(SHUFFLES)]
        values = len({view(t) for page in tokens for t in page})
        print(f"     {name:<16}{1000 * (observed - statistics.fmean(nulls)):8.0f} ±{1000 * statistics.stdev(nulls):3.0f}   values {values}")

    for name, keep, move in (("ending given core", 1, 2), ("core given ending", 2, 1), ("prefix given core", 1, 0)):
        observed = page_information([[(t[keep], t[move]) for t in page] for page in tokens])
        nulls = [page_information(swap_within(tokens, keep, move, rng)) for _ in range(SHUFFLES)]
        print(f"     {name:<16}{1000 * (observed - statistics.fmean(nulls)):8.0f} ±{1000 * statistics.stdev(nulls):3.0f}")


def swap_within(tokens: list[list[Parts]], keep: int, move: int, rng: random.Random) -> list[list]:
    """
    Shuffle the `move` part among all words sharing the `keep` part; pages keep their `keep` parts.
    """
    pool = defaultdict(list)
    for page in tokens:
        for t in page:
            pool[t[keep]].append(t[move])
    for values in pool.values():
        rng.shuffle(values)
    return [[(t[keep], pool[t[keep]].pop()) for t in page] for page in tokens]


def report_swing(tokens: list[list[Parts]], rng: random.Random) -> None:
    flat = [t for page in tokens for t in page]
    print(f"  swing of the rate between neighbouring blocks of {SIZE} words, most frequent values (percent; shuffled in brackets)")
    for index, name in enumerate(("prefix", "core", "ending")):
        stream = [t[index] for t in flat]
        shuffled = rng.sample(stream, len(stream))
        cells = []
        for value, count in Counter(stream).most_common(TOP):
            cells.append(f"{value} {swing(stream, value):.0%} ({swing(shuffled, value):.0%})")
        print(f"     {name:<8}" + "  ".join(cells))


def swing(stream: list[str], value: str) -> float:
    """
    Relative standard deviation of the underlying rate: sqrt((dispersion - 1) / mean count).
    """
    counts = [stream[i : i + SIZE].count(value) for i in range(0, len(stream) - SIZE + 1, SIZE)]
    terms = [(a - b) ** 2 / (a + b) for a, b in zip(counts, counts[1:]) if a + b > 0]
    excess = statistics.fmean(terms) - 1
    return math.sqrt(max(excess, 0) / statistics.fmean(counts))


if __name__ == "__main__":
    main()
