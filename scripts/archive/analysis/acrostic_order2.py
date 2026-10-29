"""
Acrostic or habit? Memory of the column of line-initial glyphs beyond one line.

A habit "look at the line above" has a memory of exactly one line. A stream of letters of a language still
depends on the letter before last when the last one is known. Held-out bits that the glyph two lines up adds
to the first glyph of a line when the glyph one line up is already known (lines 2+ of paragraphs).
Compared with: (a) simulations of a pure one-line habit with the transition table of the column itself,
(b) the letters of every period text, merged to the same number of classes with the same frequencies, cut to
the same lengths as the paragraphs. Also the positions inside a run of 3 or 4 symbols that occurs twice,
above the same stream shuffled, against the same three.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/acrostic_order2.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from collections import Counter
from repeats import covered
from lm_gain import read_text
from line_initials import read
from collections import defaultdict
from multiprocessing import Pool

ALPHA = 0.5
SIMULATIONS = 200


def main() -> None:
    for language in ("A", "B"):
        columns = [[g for g, _ in p[1:]] for _, lang, p in read() if lang == language and len(p) >= 4]
        observed = second_order(columns), runs(columns)
        rng = random.Random(149)
        table = defaultdict(Counter)
        starts = Counter()
        for c in columns:
            starts[c[0]] += 1
            for a, b in zip(c, c[1:]):
                table[a][b] += 1
        habit = []
        for _ in range(SIMULATIONS):
            fake = []
            for c in columns:
                out = [rng.choices(list(starts), weights=list(starts.values()))[0]]
                for _ in c[1:]:
                    row = table[out[-1]] or starts
                    out.append(rng.choices(list(row), weights=list(row.values()))[0])
                fake.append(out)
            habit.append((second_order(fake), runs(fake)))
        profile = [n for _, n in Counter(g for c in columns for g in c).most_common()]
        lengths = [len(c) for c in columns]
        with Pool(4) as pool:
            letters = [r for r in pool.imap_unordered(scan, [(p, profile, lengths) for p in sorted(Path("period").glob("*.txt"))]) if r]
        print(f"\n  language {language}: {sum(lengths)} lines in {len(columns)} paragraphs")
        for k, label in ((0, "bits added by the glyph two lines up, the one above known"), (1, "repeated runs of 3 above the shuffled stream (per 1000)"), (2, "repeated runs of 4 above the shuffled stream (per 1000)")):
            value = observed[0] if k == 0 else observed[1][k - 1]
            sims = sorted(h[0] if k == 0 else h[1][k - 1] for h in habit)
            texts = sorted(t[0] if k == 0 else t[1][k - 1] for t in letters)
            print(f"     {label:<58} column {value:>7.3f} | one-line habit: median {statistics.median(sims):.3f}, 95 % {sims[int(0.95 * len(sims))]:.3f}, share at least as high {sum(s >= value for s in sims) / len(sims):.2f} | letters of {len(texts)} texts: 5 % {texts[len(texts) // 20]:.3f}, median {statistics.median(texts):.3f}, share at most as high {sum(t <= value for t in texts) / len(texts):.2f}")


def second_order(columns: list[list]) -> float:
    """
    Held-out bits per symbol gained by knowing the symbol two back on top of the previous one (even columns train).
    """
    train = [(c[i - 2], c[i - 1], c[i]) for c in columns[::2] for i in range(2, len(c))]
    test = [(c[i - 2], c[i - 1], c[i]) for c in columns[1::2] for i in range(2, len(c))]
    symbols = {s for t in train + test for s in t}
    size = len(symbols)
    unigram = Counter(t[2] for t in train)
    total = sum(unigram.values())
    first = defaultdict(Counter)
    second = defaultdict(Counter)
    for a, b, c in train:
        first[b][c] += 1
        second[a, b][c] += 1
    saved = 0.0
    for a, b, c in test:
        p0 = (unigram[c] + ALPHA) / (total + ALPHA * size)
        row = first[b]
        p1 = (row[c] + ALPHA * size * p0) / (sum(row.values()) + ALPHA * size)
        deep = second[a, b]
        p2 = (deep[c] + ALPHA * size * p1) / (sum(deep.values()) + ALPHA * size)
        saved += math.log2(p2 / p1)
    return saved / max(len(test), 1)


def runs(columns: list[list]) -> tuple[float, float]:
    """
    Positions per 1000 inside a repeated run of 3 and of 4, above the same stream shuffled (a stream with
    fewer classes repeats more whatever its order, so the raw numbers of two streams cannot be compared).
    """
    rng = random.Random(163)
    flat = [s for c in columns for s in c + ["|"]]
    pool = [s for c in columns for s in c]
    base = [0.0, 0.0]
    for _ in range(6):
        rng.shuffle(pool)
        stream = iter(pool)
        mixed = [s for c in columns for s in [next(stream) for _ in c] + ["|"]]
        base[0] += covered(mixed, 3) / 6
        base[1] += covered(mixed, 4) / 6
    return covered(flat, 3) - base[0], covered(flat, 4) - base[1]


def scan(job: tuple[Path, list[int], list[int]]) -> tuple[float, tuple[float, float]] | None:
    path, profile, lengths = job
    words = read_text(path.stem)
    if len(words) < 30_000:
        return None
    letters = [c for w in words for c in w]
    counts = Counter(letters)
    share = [n / sum(profile) for n in profile]
    classes = [0.0] * len(profile)
    mapping = {}
    for letter, count in counts.most_common():
        target = max(range(len(profile)), key=lambda i: share[i] - classes[i])
        mapping[letter] = target
        classes[target] += count / len(letters)
    stream = iter(mapping[c] for c in letters)
    columns = [[next(stream) for _ in range(n)] for n in lengths]
    return second_order(columns), runs(columns)


if __name__ == "__main__":
    main()
