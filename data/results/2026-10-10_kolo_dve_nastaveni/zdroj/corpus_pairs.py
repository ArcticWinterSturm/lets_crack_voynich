"""
Do neighbouring words of the rings of f57v stand side by side on the leaf f66r more often than on other pages?

Pair      Two words of a line that follow each other, the first like a word of a ring and the second like the
          next word of the same ring clockwise (marks skipped); likeness L1 strict (the ring word lies in the
          word of the line with at most one change in four glyphs), and "exact": it lies in it unchanged
          (still L1: k/t, p/f, ch/sh, runs of e and i, final edy as ey). Anticlockwise pairs counted apart.
Null      Every other page of the book with paragraph text (f57v itself left out): its number of such pairs
          and its rate per pair of neighbouring words. The whole leaf f66r is read as the project reads it.
Single    The rate of single words that are like some word of the rings, per page, to see whether pairs
          only follow the vocabulary.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import q_marker
import zdroj_common as common
from pathlib import Path
from collections import Counter
from collections import defaultdict

RINGS = ("ring1", "ring3", "ring4")
LEAST_PAIRS = 60


def main() -> None:
    for exact in (False, True):
        print("EXACT (the ring word lies in the word unchanged)" if exact else "STRICT (one change in four glyphs allowed)")
        report(exact)
        print()


def is_like(cell: str, word: str, exact: bool) -> bool:
    if exact:
        return len(common.norm(cell, "L1")) >= 3 and common.lying_in(common.norm(cell, "L1"), common.norm(word, "L1")) == 0

    return common.text_likeness(cell, word, "L1", "strict") > 0


def report(exact: bool) -> None:
    cells = [(name, at, item["text"]) for name in RINGS for at, item in enumerate(common.ring_words(name))]
    following = {(name, at): (name, (at + 1) % len(common.ring_words(name))) for name, at, _ in cells}
    like: dict[str, set[tuple[str, int]]] = {}
    pairs: Counter = Counter()
    back: Counter = Counter()
    hits: Counter = Counter()
    singles: Counter = Counter()
    words_of: Counter = Counter()
    where = defaultdict(list)
    for line in q_marker.read_lines(Path("ZL3b-n.txt")):
        if line.locus_type != "P" or line.page == "f57v":
            continue

        for word in line.words:
            if word not in like:
                like[word] = {(name, at) for name, at, text in cells if is_like(text, word, exact)}
        words_of[line.page] += len(line.words)
        singles[line.page] += sum(bool(like[word]) for word in line.words)
        for first, second in zip(line.words, line.words[1:]):
            pairs[line.page] += 1
            forward = [cell for cell in like[first] if following[cell] in like[second]]
            if forward:
                hits[line.page] += 1
                where[line.page].append((line.number, first, second, forward[0]))
            if any(following[cell] in like[first] for cell in like[second]):
                back[line.page] += 1

    pages = [page for page in pairs if pairs[page] >= LEAST_PAIRS]
    rates = sorted(((hits[page] / pairs[page], page) for page in pages), reverse=True)
    print(f"pages with at least {LEAST_PAIRS} pairs of neighbouring words: {len(pages)}; pairs like a clockwise pair of ring words in the whole book: {sum(hits.values())} of {sum(pairs.values())}")
    print("the ten pages with the highest rate: " + "; ".join(f"{page} {hits[page]}/{pairs[page]} ({rate:.3f})" for rate, page in rates[:10]))
    rank = [page for _, page in rates].index("f66r") + 1
    print(f"f66r: {hits['f66r']} of {pairs['f66r']} pairs ({hits['f66r'] / pairs['f66r']:.3f}), rank {rank} of {len(pages)}; anticlockwise {back['f66r']}; single words like a ring word {singles['f66r']} of {words_of['f66r']} ({singles['f66r'] / words_of['f66r']:.3f})")
    single_rates = sorted(((singles[page] / words_of[page], page) for page in pages), reverse=True)
    print(f"f66r by single words: rank {[page for _, page in single_rates].index('f66r') + 1} of {len(pages)}; the book: {sum(singles.values())} of {sum(words_of.values())} ({sum(singles.values()) / sum(words_of.values()):.3f})")
    ring = {name: common.ring_words(name) for name in RINGS}
    for number, first, second, (name, at) in where["f66r"]:
        print(f"  f66r.{number}: {first} {second}  <  {name} {ring[name][at]['text']} {ring[name][(at + 1) % len(ring[name])]['text']}")


if __name__ == "__main__":
    main()
