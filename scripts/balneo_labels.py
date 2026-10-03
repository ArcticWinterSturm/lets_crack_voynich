"""
Labels in the balneological section: do the labels of nymphs and the labels of tubes and water differ?

The ZL transliteration marks nymph labels (Ln) and tube labels (Lt); checked on the scan of f84r (labels above
the bathing figures are Ln, the label at the water spout is Lt). If a label names the thing it stands at, the
two kinds should differ in form, also inside one page.

1. Profile of both kinds: prefix, first glyph of the core, ending, length, how often the word occurs in the
   paragraph text, share of labels with two words.
2. Can the kind be guessed from the form? Naive Bayes on prefix, core start, ending and length class, tested
   by leaving one page out; null = the kinds shuffled inside every page (PERMUTATIONS times).
3. Per feature: difference between the kinds, with the same within-page shuffle.
4. Words used as labels of both kinds, and labels repeated across pages.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/balneo_labels.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from variants import merge
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from collections import Counter
from pages import voynich_pages
from word_parts import split
from q_marker import PAGE_HEADER
from collections import defaultdict
from variants import FREE_VARIANTS

PERMUTATIONS = 5000
KINDS = {"n": "nymph", "t": "tube"}

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(37)
    labels = read_labels()
    text = Counter(w for p in voynich_pages() for w in p.words)
    total = sum(text.values())
    print(f"  {len(labels)} label words: " + ", ".join(f"{KINDS[k]} {sum(1 for l in labels if l[1] == k)}" for k in KINDS) + f"; pages with both kinds: {sorted({p for p, _, _, _ in labels if {k for q, k, _, _ in labels if q == p} == set(KINDS)})}")

    print("\n  1. profile (share of the label words of that kind)")
    for name, feature in FEATURES.items():
        cells = []
        for kind in KINDS:
            counts = Counter(feature(w) for _, k, w, _ in labels if k == kind)
            size = sum(counts.values())
            cells.append(f"{KINDS[kind]}: " + " ".join(f"{v} {c / size:.0%}" for v, c in counts.most_common(6)))
        print(f"     {name:<12}" + "   |   ".join(cells))
    for kind in KINDS:
        words = [w for _, k, w, _ in labels if k == kind]
        loci = {(p, n) for p, k, _, n in labels if k == kind}
        double = sum(1 for locus in loci if sum(1 for p, k, _, n in labels if (p, n) == locus) > 1) / len(loci)
        print(f"     {KINDS[kind]:<6} mean length {statistics.fmean(map(len, words)):.2f}; in the paragraph text: never {sum(text[w] == 0 for w in words) / len(words):.0%}, once {sum(text[w] == 1 for w in words) / len(words):.0%}, median {statistics.median(text[w] for w in words):.0f} times; labels of two words {double:.0%}")

    observed = accuracy(labels)
    nulls = [accuracy(shuffled(labels, rng)) for _ in range(PERMUTATIONS)]
    print(f"\n  2. kind guessed from the form, one page left out: {observed:.1%} correct; kinds shuffled inside pages: mean {statistics.fmean(nulls):.1%}, 95 % {sorted(nulls)[int(0.95 * len(nulls))]:.1%}; share of shuffles at least as good: {sum(n >= observed for n in nulls) / len(nulls):.3f}")

    print("\n  3. single features, nymph labels minus tube labels (share), p from shuffles inside pages")
    tests = []
    for name, feature in FEATURES.items():
        values = Counter(feature(w) for _, _, w, _ in labels)
        for value, count in values.items():
            if count >= 12:
                tests.append((name, value, lambda rows, f=feature, v=value: gap(rows, lambda w: f(w) == v)))
    tests.append(("in text", "at least once", lambda rows: gap(rows, lambda w: text[w] > 0)))
    tests.append(("in text", "5 or more times", lambda rows: gap(rows, lambda w: text[w] >= 5)))
    permuted = [shuffled(labels, rng) for _ in range(PERMUTATIONS)]
    for name, value, statistic in tests:
        obs = statistic(labels)
        null = [statistic(rows) for rows in permuted]
        p = sum(abs(n) >= abs(obs) for n in null) / len(null)
        print(f"     {name:<12}{value:<18}{obs:+.2f}   p {p:.3f}")
    print(f"     ({len(tests)} tests; with that many, one p below {1 / len(tests):.2f} is expected by chance)")

    by_word = defaultdict(set)
    places = defaultdict(set)
    for page, kind, word, _ in labels:
        by_word[word].add(kind)
        places[word].add(page)
    both = sorted("".join(w) for w, kinds in by_word.items() if len(kinds) == 2)
    repeated = sorted(((len(pages), "".join(w), sorted(pages), sorted(KINDS[k] for k in by_word[w])) for w, pages in places.items() if len(pages) > 1), reverse=True)
    print(f"\n  4. words used for both kinds: {' '.join(both) or 'none'}")
    print("     labels on more than one page: " + "; ".join(f"{w} ({', '.join(pages)}; {'/'.join(kinds)})" for _, w, pages, kinds in repeated))
    expected = sum((sum(1 for l in labels if l[1] == 'n') / len(labels)) * 0 for _ in range(1))
    types = {kind: {w for _, k, w, _ in labels if k == kind} for kind in KINDS}
    overlap = len(types["n"] & types["t"])
    null_overlap = []
    for rows in permuted[:2000]:
        fake = {kind: {w for _, k, w, _ in rows if k == kind} for kind in KINDS}
        null_overlap.append(len(fake["n"] & fake["t"]))
    print(f"     word types shared by the two kinds: {overlap}; when the kinds are shuffled inside pages: mean {statistics.fmean(null_overlap):.1f}, 5 % {sorted(null_overlap)[int(0.05 * len(null_overlap))]}; share of shuffles with as few or fewer: {sum(n <= overlap for n in null_overlap) / len(null_overlap):.3f}")


def read_labels() -> list[tuple[str, str, Word, str]]:
    variants = dict(FREE_VARIANTS, sh="ch")
    rows = []
    section, page = None, None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            section, page = dict(PAGE_VAR.findall(header.group(2))).get("I"), header.group(1)
            continue
        locus = LOCUS.match(raw)
        if section != "B" or not locus or locus.group(4) != "L" or locus.group(5) not in KINDS:
            continue
        for word in tokenize(locus.group(6)):
            if "?" not in word:
                glyphs = tuple(GLYPHS.findall(merge(word, variants)))
                if len(glyphs) >= 2:
                    rows.append((page, locus.group(5), glyphs, locus.group(2)))
    return rows


def prefix(word: Word) -> str:
    return "".join(split(word)[0]) or "-"


def core_start(word: Word) -> str:
    return (split(word)[1] or ("-",))[0]


def ending(word: Word) -> str:
    return "".join(split(word)[2]) or "-"


FEATURES = {
    "first glyph": lambda w: w[0],
    "prefix": prefix,
    "core start": core_start,
    "ending": ending,
    "last glyph": lambda w: w[-1],
    "has e": lambda w: "e" if "e" in w else "no e",
    "length": lambda w: "short" if len(w) <= 4 else "long",
}


def shuffled(labels: list, rng: random.Random) -> list:
    by_page = defaultdict(list)
    for i, row in enumerate(labels):
        by_page[row[0]].append(i)
    out = list(labels)
    for indices in by_page.values():
        kinds = [labels[i][1] for i in indices]
        rng.shuffle(kinds)
        for i, kind in zip(indices, kinds):
            out[i] = (labels[i][0], kind, labels[i][2], labels[i][3])
    return out


def gap(rows: list, test) -> float:
    rates = {}
    for kind in KINDS:
        words = [w for _, k, w, _ in rows if k == kind]
        rates[kind] = sum(map(test, words)) / len(words)
    return rates["n"] - rates["t"]


def accuracy(rows: list) -> float:
    pages = sorted({r[0] for r in rows})
    correct = 0
    for held in pages:
        train = [r for r in rows if r[0] != held]
        prior = Counter(r[1] for r in train)
        tables = {name: {kind: Counter(f(r[2]) for r in train if r[1] == kind) for kind in KINDS} for name, f in FEATURES.items()}
        sizes = {name: len({f(r[2]) for r in rows}) for name, f in FEATURES.items()}
        for _, kind, word, _ in (r for r in rows if r[0] == held):
            scores = {}
            for k in KINDS:
                score = math.log(prior[k] + 1)
                for name, f in FEATURES.items():
                    score += math.log((tables[name][k][f(word)] + 0.5) / (prior[k] + 0.5 * sizes[name]))
                scores[k] = score
            correct += max(scores, key=scores.get) == kind
    return correct / len(rows)


if __name__ == "__main__":
    main()
