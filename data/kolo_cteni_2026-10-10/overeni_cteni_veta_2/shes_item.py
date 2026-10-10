"""
Check of the role ITEM: is 'shes' followed by something a list word would be followed by, more than any
word of its kind?

The reader's evidence: the word after 'shes' is short (mean 3.31 signs over 13 places against 4.29 after any
word; 1.4 % of draws as short), and the 13 places counted the ring itself (shes [o]), which the reading is
about. Here: the places in full; the same mean without the ring; and nulls that keep what is already known
of the text (after a word that ends in s the next word starts with a, and those are short words):
  A  words after any word (the reader's null)
  B  words after any word in a locus of the same kind (paragraph, ring, ray, label)
  C  words after a word that ends in s (not shes)
  D  words after a word that ends in es (not shes)
  E  words after ches, chees, shees (the sister words)
Draws: as many places as shes has, 20000 times, share of draws with a mean as short or shorter. The four
places of the one ring text f68v1.1 are also counted as one place (their mean), since they are one line.
Also: how often the word after is a single sign. Nothing is merged; glyphs by lines.GLYPHS.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import csv
import sys
import random
from lines import GLYPHS
from collections import defaultdict

DRAWS = 20000
SISTERS = ("ches", "chees", "shees")


def main() -> None:
    lines, kind = read()
    places = []
    pools = defaultdict(list)
    for locus, words in lines.items():
        if locus.startswith("f57v."):
            continue
        for at in range(len(words) - 1):
            size = len(GLYPHS.findall(words[at + 1]))
            pools["A"].append(size)
            pools["B", kind[locus]].append(size)
            if words[at] == "shes":
                places.append((locus, kind[locus], words[at + 1], size))
                continue
            if words[at].endswith("s"):
                pools["C"].append(size)
            if words[at].endswith("es"):
                pools["D"].append(size)
            if words[at] in SISTERS:
                pools["E"].append(size)
    print("places of shes outside f57v that have a word after them:")
    for locus, sort, word, size in places:
        print(f"   {locus:10s} {sort}  shes {word:9s} {size} signs   | {' '.join(lines[locus][:14])}")
    alone = [locus for locus, words in lines.items() if not locus.startswith("f57v.") and words and words[-1] == "shes"]
    print(f"   last in its line (nothing after it): {', '.join(alone)}")
    sizes = [size for *_, size in places]
    mean = sum(sizes) / len(sizes)
    with_ring = (sum(sizes) + 1) / (len(sizes) + 1)
    print(f"mean length of the word after shes: {mean:.2f} over {len(sizes)} places; with the ring's own 'o' counted as the reader did: {with_ring:.2f} over {len(sizes) + 1}")
    grouped = defaultdict(list)
    for locus, _, _, size in places:
        grouped[locus].append(size)
    per_line = [sum(v) / len(v) for v in grouped.values()]
    line_mean = sum(per_line) / len(per_line)
    print(f"one value for every line ({len(per_line)} lines): {line_mean:.2f}")
    print()
    rng = random.Random(7)
    kinds = [sort for _, sort, _, _ in places]
    for name, label in (("A", "after any word"), ("B", "after any word, same kind of locus"), ("C", "after a word that ends in s"), ("D", "after a word that ends in es"), ("E", "after ches, chees, shees")):
        if name == "B":
            pool_mean = sum(sum(pools["B", sort]) / len(pools["B", sort]) for sort in kinds) / len(kinds)
            draws = [sum(rng.choice(pools["B", sort]) for sort in kinds) / len(kinds) for _ in range(DRAWS)]
            line_kinds = [kind[locus] for locus in grouped]
            line_draws = [sum(rng.choice(pools["B", sort]) for sort in line_kinds) / len(line_kinds) for _ in range(DRAWS)]
            count = sum(len(pools["B", sort]) for sort in set(kinds))
        else:
            pool = pools[name]
            pool_mean = sum(pool) / len(pool)
            draws = [sum(rng.choice(pool) for _ in sizes) / len(sizes) for _ in range(DRAWS)]
            line_draws = [sum(rng.choice(pool) for _ in per_line) / len(per_line) for _ in range(DRAWS)]
            count = len(pool)
        share = sum(d <= mean for d in draws) / DRAWS
        line_share = sum(d <= line_mean for d in line_draws) / DRAWS
        print(f"null {name}, {label}: {count} words, mean {pool_mean:.2f}; draws as short as {mean:.2f}: {100 * share:.1f} %; by lines, as short as {line_mean:.2f}: {100 * line_share:.1f} %")
    print()
    single = sum(size == 1 for size in sizes)
    print(f"word after shes is a single sign: {single} of {len(sizes)}")
    for name, label in (("A", "after any word"), ("C", "after a word that ends in s"), ("D", "after a word that ends in es"), ("E", "after ches, chees, shees")):
        pool = pools[name]
        print(f"   {label}: {sum(s == 1 for s in pool)} of {len(pool)} = {100 * sum(s == 1 for s in pool) / len(pool):.1f} %")
    first = defaultdict(int)
    total = 0
    for locus, words in lines.items():
        if locus.startswith("f57v."):
            continue
        for at in range(len(words) - 1):
            if words[at].endswith("s") and words[at] != "shes":
                first[GLYPHS.findall(words[at + 1])[0]] += 1
                total += 1
    print("first sign of the word after a word that ends in s: " + ", ".join(f"{g} {100 * n / total:.0f} %" for g, n in sorted(first.items(), key=lambda item: -item[1])[:6]))
    print("first sign of the word after shes: " + " ".join(GLYPHS.findall(word)[0] for _, _, word, _ in places))


def read() -> tuple[dict[str, list[str]], dict[str, str]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    kind = {}
    for row in rows:
        locus = f"{row['page']}.{row['locus']}"
        lines[locus].append(row["written"])
        kind[locus] = row["kind"]
    return dict(lines), kind


if __name__ == "__main__":
    sys.exit(main())
