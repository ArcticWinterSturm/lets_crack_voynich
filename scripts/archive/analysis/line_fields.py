"""
Is a line a record with fields? Do the words inside a line depend on their place in the line?

If every line were a row of a table (name, value, value ...), each place would have its own vocabulary and
neighbouring words would not depend on each other, only on their place. Measured for the inner words of a line
(first and last word left out, they are known to be special): information between the place and the word
(the TOP most frequent words + other; also its ending and its first glyph), above the same line with its inner
words shuffled. Places are counted from the start of the line and, separately, from its end.

Calibration: the content-free generator gen_a; every period text in lines of 10 words gives zero by
construction, so real tabular layouts cannot be calibrated here.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_fields.py
"""

from __future__ import annotations

import math
import random
import statistics
from gen_a import generate
from pages import voynich_pages
from collections import Counter
from word_parts import split
from lines import voynich_paragraphs

TOP = 60
SHUFFLES = 30
PLACES = 6
GROUPS = (("S", "B", "3"), ("H", "A", "1"), ("B", "B", "2"))


def main() -> None:
    rng = random.Random(21)
    pages = voynich_pages()
    texts = {f"Voynich {'/'.join(g)}": [line for p in pages if (p.section, p.language, p.hand) == g for line in p.lines] for g in GROUPS}
    texts["generator gen_a"] = [line for p in generate(voynich_paragraphs("B"), random.Random(101)) for line in p]
    views = {"word": lambda w: w, "ending": lambda w: split(w)[2], "first glyph": lambda w: w[0], "length": lambda w: min(len(w), 8)}
    print(f"  millibits the place in the line tells about the inner words (mean of shuffles subtracted; ± sd of {SHUFFLES} shuffles)")
    print(f"  {'':<22}{'lines':>7}" + "".join(f"{f'{v}, from start':>24}{f'{v}, from end':>22}" for v in views))
    for name, lines in texts.items():
        lines = [line for line in lines if len(line) >= 6]
        cells = ""
        for view in views.values():
            for from_end in (False, True):
                observed = information(lines, view, from_end)
                nulls = []
                for _ in range(SHUFFLES):
                    shuffled = [line[:1] + rng.sample(line[1:-1], len(line) - 2) + line[-1:] for line in lines]
                    nulls.append(information(shuffled, view, from_end))
                cells += f"{1000 * (observed - statistics.fmean(nulls)):>14.1f} ±{1000 * statistics.stdev(nulls):>5.1f}"
        print(f"  {name:<22}{len(lines):>7}{cells}", flush=True)

    lines = [line for line in texts["Voynich H/A/1"] if len(line) >= 6]
    for target in ("dain", "chol", "chor", "s"):
        places = Counter()
        totals = Counter()
        for line in lines:
            for i, w in enumerate(line):
                place = "first" if i == 0 else "last" if i == len(line) - 1 else "second" if i == 1 else "second to last" if i == len(line) - 2 else "middle"
                totals[place] += 1
                places[place] += "".join(w) == target
        print(f"  herbal A, share of '{target}' by place: " + ", ".join(f"{p} {places[p] / totals[p]:.1%}" for p in ("first", "second", "middle", "second to last", "last")))


def information(lines: list, view, from_end: bool) -> float:
    pairs = []
    for line in lines:
        inner = line[1:-1]
        if from_end:
            inner = inner[::-1]
        pairs.extend((min(i, PLACES - 1), view(w)) for i, w in enumerate(inner))
    counts = Counter(v for _, v in pairs)
    top = {v for v, _ in counts.most_common(TOP)}
    pairs = [(i, v if v in top else "*") for i, v in pairs]
    return entropy(Counter(i for i, _ in pairs)) + entropy(Counter(v for _, v in pairs)) - entropy(Counter(pairs))


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


if __name__ == "__main__":
    main()
