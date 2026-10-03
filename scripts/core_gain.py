"""
Does the order of the keywords survive the keyword abbreviation in the cores of the written words? (review 5, 2 Oct 2026)

The abbreviation of scripts/keyword_cipher.py writes the beginning of a keyword as the core of the word and lets
a free ending and a seam beginning break the word into many shapes, so the gain measured on whole words drops
under its threshold. The core is the part the cipher keeps. Measured here on the stream of cores alone: what the
core of a word says about the core of the next word (class gain minus word gain of lm_gain, the class of a core
is its first glyph, "ch" and "sh" together). For one text of every language group written with the abbreviation
(common words as 8 marks; common words left out), with the words in their order and with the same words
shuffled before writing, and for the manuscript.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/core_gain.py
"""

from __future__ import annotations

import random
import statistics
import keyword_cipher
from pathlib import Path
from lm_gain import evaluate
from lm_gain import read_text
from word_parts import split
from label_pages import read
from multiprocessing import Pool
from lines import voynich_paragraphs

MENDS = ("ordered, common 200 as 8 marks", "ordered, content 200")
ORDERS = ("real", "shuffled")


def main() -> None:
    for language in "AB":
        print(f"  Voynich {language}: {gain(cores(voynich_paragraphs(language))):.3f}", flush=True)
    for hand in "123":
        lines = [[core(w) for w in line.words] for page in read().values() if page.hand == hand for line in page.lines if line.kind.startswith("P")]
        print(f"  hand {hand}: {gain(lines):.3f}", flush=True)
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    jobs = [(name, mend, order) for name in sorted(groups.values()) for mend in MENDS for order in ORDERS]
    with Pool(3) as pool:
        rows = [r for r in pool.imap_unordered(run, jobs) if r]
    for mend in MENDS:
        for order in ORDERS:
            values = sorted(v for _, m, o, v in rows if m == mend and o == order)
            print(f"  {mend:<34}{order:<10}{len(values)} texts   lowest {values[0]:.3f}   5 % {values[len(values) // 20]:.3f}   median {statistics.median(values):.3f}   highest {values[-1]:.3f}   at most 0.005 in {sum(v <= 0.005 for v in values)}   at most 0.010 in {sum(v <= 0.010 for v in values)}", flush=True)
        low = sorted((v, name) for name, m, o, v in rows if m == mend and o == "real")[:6]
        print("     lowest with the real order: " + "; ".join(f"{name[:30]} {v:.3f}" for v, name in low), flush=True)


def run(job: tuple[str, str, str]) -> tuple[str, str, str, float] | None:
    name, mend, order = job
    keyword_cipher.read_text = mixed if order == "shuffled" else read_text
    paragraphs = keyword_cipher.write((name, "two+last", mend))
    if paragraphs is None:
        return None
    return name, mend, order, gain(cores(paragraphs))


def mixed(name: str) -> list[str]:
    words = read_text(name)
    random.Random(name).shuffle(words)
    return words


def core(word) -> str:
    return "".join(split(word)[1]) or "-"


def cores(paragraphs) -> list[list[str]]:
    return [[core(w) for w in line] for paragraph in paragraphs for line in paragraph if line]


def gain(lines: list[list[str]]) -> float:
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    _, by_class, by_word = evaluate(train, test, lambda s: "ch" if s.startswith(("ch", "sh")) else s[:1])
    return by_class - by_word


if __name__ == "__main__":
    main()
