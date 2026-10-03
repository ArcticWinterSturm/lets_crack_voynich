"""
What makes the frequent Voynich words bursty (dispersion.py): the page, a slow drift, or short runs?

Inside one section written by one hand:
1. dispersion of every frequent type on its own (which words burst),
2. halves of the same page against the facing halves of neighbouring pages (is the page the unit?),
3. which frequent types rise and fall together over pages, and whether partners look alike
   (a letter cipher with a drifting choice of homophone predicts rivals only: words of one letter push
   each other out; topic or a writing habit predicts companions).

Controls: the same words shuffled inside the group.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/burst_structure.py
"""

from __future__ import annotations

import math
import random
import statistics
from pages import Page
from pages import voynich_pages
from collections import Counter

GROUPS = (("S", "B", "3"), ("H", "A", "1"), ("B", "B", "2"))
TOP = 30
SIZE = 200
SHUFFLES = 30
MINIMUM = 4

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(3)
    pages = voynich_pages()
    for group in GROUPS:
        members = [p for p in pages if (p.section, p.language, p.hand) == group and len(p.words) >= 40]
        print(f"\n=== section {group[0]}, language {group[1]}, hand {group[2]}: {len(members)} pages, {sum(len(p.words) for p in members)} words")
        report_types(members, rng)
        report_page_unit(members, rng)
        report_partners(members, rng)


def report_types(pages: list[Page], rng: random.Random) -> None:
    words = [w for p in pages for w in p.words]
    top = [w for w, _ in Counter(words).most_common(TOP)]
    shuffles = [rng.sample(words, len(words)) for _ in range(SHUFFLES)]
    print(f"  1. dispersion per type, blocks of {SIZE} (shuffled mean ± sd)")
    rows = []
    for t in top:
        null = [type_dispersion(s, t) for s in shuffles]
        value = type_dispersion(words, t)
        rows.append((value, "".join(t), words.count(t), statistics.fmean(null), statistics.stdev(null)))
    for value, name, count, mean, sd in sorted(rows, reverse=True):
        print(f"     {name:<10}{count:>5}  {value:5.2f}   ({mean:4.2f} ±{sd:4.2f})  z {(value - mean) / sd:5.1f}")


def type_dispersion(words: list[Word], target: Word) -> float:
    counts = [words[i : i + SIZE].count(target) for i in range(0, len(words) - SIZE + 1, SIZE)]
    terms = [(a - b) ** 2 / (a + b) for a, b in zip(counts, counts[1:]) if a + b >= MINIMUM]
    return statistics.fmean(terms) if terms else float("nan")


def report_page_unit(pages: list[Page], rng: random.Random) -> None:
    """
    Compare half-pages: the two halves of one page, and the last half of a page with the first half of the next.
    """
    halves = []
    for p in pages:
        words = p.words
        halves.append((words[: len(words) // 2], words[len(words) // 2 :]))
    top = [w for w, _ in Counter(w for p in pages for w in p.words).most_common(TOP)]

    def contrast(pairs: list[tuple[list[Word], list[Word]]]) -> float:
        terms = []
        for left, right in pairs:
            scale = len(left) / len(right)
            a, b = Counter(left), Counter(right)
            for t in top:
                x, y = a[t], b[t] * scale
                if x + y >= 2:
                    terms.append((x - y) ** 2 / (x + y))
        return statistics.fmean(terms)

    within = contrast(halves)
    across = contrast([(halves[i][1], halves[i + 1][0]) for i in range(len(halves) - 1)])
    far = contrast([(halves[i][1], halves[(i + len(halves) // 2) % len(halves)][0]) for i in range(len(halves))])
    nulls = []
    for _ in range(SHUFFLES):
        words = [w for p in pages for w in p.words]
        rng.shuffle(words)
        feed = iter(words)
        fake = [([next(feed) for _ in left], [next(feed) for _ in right]) for left, right in halves]
        nulls.append(contrast(fake))
    print(f"  2. half-pages, top {TOP} types: same page {within:.2f}, next page {across:.2f}, far page {far:.2f}, shuffled {statistics.fmean(nulls):.2f} ±{statistics.stdev(nulls):.2f}")


def report_partners(pages: list[Page], rng: random.Random) -> None:
    words = [w for p in pages for w in p.words]
    top = [w for w, _ in Counter(words).most_common(TOP)]
    observed = association(pages, top)
    nulls = []
    for _ in range(SHUFFLES):
        shuffled = words[:]
        rng.shuffle(shuffled)
        feed = iter(shuffled)
        fake = [[next(feed) for _ in p.words] for p in pages]
        nulls.append(association([FakePage(f) for f in fake], top))
    pairs = sorted(observed, key=lambda pair: observed[pair])
    sd = statistics.stdev(v for null in nulls for v in null.values())
    companions = [pair for pair in pairs if observed[pair] > 3 * sd]
    rivals = [pair for pair in pairs if observed[pair] < -3 * sd]
    print(f"  3. partners over pages (correlation of standardized page residuals; shuffled sd {sd:.3f}, {len(pairs)} pairs)")
    print(f"     companions (> +3 sd): {len(companions)}, rivals (< -3 sd): {len(rivals)}; shuffled runs: {statistics.fmean(sum(1 for v in null.values() if v > 3 * sd) for null in nulls):.1f} / {statistics.fmean(sum(1 for v in null.values() if v < -3 * sd) for null in nulls):.1f}")
    print("     strongest companions: " + ", ".join(f"{''.join(a)}+{''.join(b)} {observed[a, b]:+.2f}" for a, b in reversed(pairs[-12:])))
    print("     strongest rivals:     " + ", ".join(f"{''.join(a)}/{''.join(b)} {observed[a, b]:+.2f}" for a, b in pairs[:12]))
    for name, group in (("companions", companions), ("rivals", rivals), ("all pairs", pairs)):
        if group:
            print(f"     mean edit distance of {name}: {statistics.fmean(edit_distance(a, b) for a, b in group):.2f} ({len(group)} pairs); same ending {statistics.fmean(a[-1] == b[-1] for a, b in group):.2f}; same start {statistics.fmean(a[0] == b[0] for a, b in group):.2f}")


class FakePage:
    def __init__(self, words: list[Word]):
        self.words = words


def association(pages: list, top: list[Word]) -> dict[tuple[Word, Word], float]:
    """
    Correlation over pages of (count - expected) / sqrt(expected) for every pair of types.
    """
    total = sum(len(p.words) for p in pages)
    overall = Counter(w for p in pages for w in p.words)
    residuals = {t: [] for t in top}
    for p in pages:
        counts = Counter(p.words)
        for t in top:
            expected = len(p.words) * overall[t] / total
            residuals[t].append((counts[t] - expected) / math.sqrt(expected))
    out = {}
    for i, a in enumerate(top):
        for b in top[i + 1 :]:
            out[a, b] = statistics.correlation(residuals[a], residuals[b])
    return out


def edit_distance(a: Word, b: Word) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            previous, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, previous + (x != y))
    return row[-1]


if __name__ == "__main__":
    main()
