"""
Does the page "climate" (which endings, prefixes and words are in favour) follow the content or the sitting?

A quire is a stack of folded sheets. Two leaves of one sheet were on the scribe's desk together, but in the
bound book they are far apart (first and last leaf of the quire) and show different plants. If pages of one
sheet resemble each other more than pages of neighbouring leaves from other sheets, the climate belongs to the
writing session, not to what the page is about.

Pairs of pages inside one section, language and hand are sorted into:
  same leaf (recto and verso), same sheet other leaf, neighbouring leaves of different sheets,
  same quire elsewhere, other quire.
Distances (smaller = more alike; 1 = two samples of one distribution): contrast of ending counts, prefix counts
and counts of the group's 30 most frequent words. Rare vocabulary: cosine of word counts without the 30 most
frequent types (larger = more alike).

Permutation test: the sheets of every quire are reassigned to its leaves at random.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/sheet_test.py
"""

from __future__ import annotations

import math
import random
import statistics
from pages import Page
from pages import voynich_pages
from collections import Counter
from collections import defaultdict
from word_parts import parts

GROUPS = (("H", "A", "1"), ("S", "B", "3"), ("B", "B", "2"), ("H", "B", "2"), ("P", "A", "1"))
CATEGORIES = ("same leaf", "same sheet, other leaf", "neighbour leaf, other sheet", "same quire elsewhere", "other quire")
MEASURES = ("ending", "prefix", "top words", "rare vocabulary")
PERMUTATIONS = 2000
TOP = 30
MINIMUM_WORDS = 40


def main() -> None:
    rng = random.Random(17)
    pages = voynich_pages()
    for group in GROUPS:
        members = [p for p in pages if (p.section, p.language, p.hand) == group and len(p.words) >= MINIMUM_WORDS]
        if len(members) < 8:
            continue
        print(f"\n=== section {group[0]}, language {group[1]}, hand {group[2]}: {len(members)} pages in quires {''.join(sorted({p.quire for p in members}))}")
        report(members, rng)


def report(pages: list[Page], rng: random.Random) -> None:
    views = page_views(pages)
    leaf_order = leaf_positions(pages)
    distances = {}
    for i, a in enumerate(pages):
        for j in range(i + 1, len(pages)):
            distances[i, j] = tuple(measure(views[m][i], views[m][j], m) for m in MEASURES)

    sheets = {(p.quire, p.leaf): p.sheet for p in pages}
    table = summarize(pages, distances, sheets, leaf_order)
    print(f"  {'':<30}{'pairs':>7}" + "".join(f"{m:>17}" for m in MEASURES))
    for category in CATEGORIES:
        rows = table[category]
        if rows:
            print(f"  {category:<30}{len(rows):>7}" + "".join(f"{statistics.fmean(r[k] for r in rows):>17.3f}" for k in range(len(MEASURES))))

    observed = gap(table)
    exceed = [0] * len(MEASURES)
    by_quire = defaultdict(list)
    for (quire, leaf), sheet in sheets.items():
        by_quire[quire].append((leaf, sheet))
    for _ in range(PERMUTATIONS):
        fake = {}
        for quire, entries in by_quire.items():
            labels = [sheet for _, sheet in entries]
            rng.shuffle(labels)
            for (leaf, _), sheet in zip(entries, labels):
                fake[quire, leaf] = sheet
        permuted = gap(summarize(pages, distances, fake, leaf_order))
        for k in range(len(MEASURES)):
            sign = 1 if MEASURES[k] == "rare vocabulary" else -1
            exceed[k] += sign * permuted[k] >= sign * observed[k]
    print("  same sheet (other leaf) minus same quire, other sheet; share of permutations at least as alike:")
    print("  " + "   ".join(f"{m}: {observed[k]:+.3f} (p {max(exceed[k], 1) / PERMUTATIONS:.4f})" for k, m in enumerate(MEASURES)))
    report_faces(pages, distances, sheets)


def report_faces(pages: list[Page], distances: dict, sheets: dict) -> None:
    """
    Two leaves of one sheet: pages on the same face of the flat sheet (a recto with a verso) against pages on
    opposite faces (two rectos or two versos). In reading order the opposite-face pairs are never farther apart.
    """
    faces = {"same face": [], "opposite faces": []}
    for (i, j), values in distances.items():
        a, b = pages[i], pages[j]
        if a.quire == b.quire and a.leaf != b.leaf and sheets[a.quire, a.leaf] == sheets[b.quire, b.leaf]:
            faces["same face" if side(a) != side(b) else "opposite faces"].append(values)
    for name, rows in faces.items():
        if rows:
            print(f"  one sheet, {name:<16}{len(rows):>5}" + "".join(f"{statistics.fmean(r[k] for r in rows):>17.3f}" for k in range(len(MEASURES))))


def side(page: Page) -> str:
    return page.name.lstrip("f").lstrip("0123456789")[0]


def page_views(pages: list[Page]) -> dict[str, list[Counter]]:
    overall = Counter(w for p in pages for w in p.words)
    top = [w for w, _ in overall.most_common(TOP)]
    top_set = set(top)
    views = {m: [] for m in MEASURES}
    for p in pages:
        split = [parts(w) for w in p.words]
        views["ending"].append(Counter(t[2] for t in split))
        views["prefix"].append(Counter(t[0] for t in split))
        views["top words"].append(Counter(w for w in p.words if w in top_set))
        views["rare vocabulary"].append(Counter(w for w in p.words if w not in top_set))
    for k in ("ending", "prefix", "top words"):
        for counter, p in zip(views[k], pages):
            counter["<size>"] = len(p.words)
    return views


def measure(a: Counter, b: Counter, name: str) -> float:
    if name == "rare vocabulary":
        dot = sum(a[w] * b[w] for w in a if w in b)
        return dot / math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))
    scale = a["<size>"] / b["<size>"]
    terms = []
    for key in set(a) | set(b):
        if key == "<size>":
            continue
        x, y = a[key], b[key] * scale
        if x + y >= 2:
            terms.append((x - y) ** 2 / (x + y))
    return statistics.fmean(terms)


def leaf_positions(pages: list[Page]) -> dict[tuple[str, str], int]:
    """
    Position of every leaf inside its quire, in reading order.
    """
    order = {}
    for p in pages:
        key = (p.quire, p.leaf)
        if key not in order:
            order[key] = sum(1 for q, _ in order if q == p.quire)
    return order


def summarize(pages, distances, sheets, leaf_order) -> dict[str, list[tuple]]:
    table = {c: [] for c in CATEGORIES}
    for (i, j), values in distances.items():
        a, b = pages[i], pages[j]
        if a.quire != b.quire:
            category = "other quire"
        elif a.leaf == b.leaf:
            category = "same leaf"
        elif sheets[a.quire, a.leaf] == sheets[b.quire, b.leaf]:
            category = "same sheet, other leaf"
        elif abs(leaf_order[a.quire, a.leaf] - leaf_order[b.quire, b.leaf]) == 1:
            category = "neighbour leaf, other sheet"
        else:
            category = "same quire elsewhere"
        table[category].append(values)
    return table


def gap(table: dict[str, list[tuple]]) -> list[float]:
    same = table["same sheet, other leaf"]
    other = table["neighbour leaf, other sheet"] + table["same quire elsewhere"]
    if not same or not other:
        return [float("nan")] * len(MEASURES)
    return [statistics.fmean(r[k] for r in same) - statistics.fmean(r[k] for r in other) for k in range(len(MEASURES))]


if __name__ == "__main__":
    main()
