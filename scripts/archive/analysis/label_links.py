"""
Does the text of a page talk about the things drawn on that page? Labels against paragraph text, with the sheet held fixed.

The words of the labels of a page are looked up in the paragraph text of
- the same page,
- the other pages of the same sheet (same writing session, other drawings),
- the other pages of the same section, language and hand.
Rate = occurrences of the label word per 1000 words of that text, averaged over labels. Three kinds of match:
the exact word, the word without its prefix (core + ending), and any word within one edit.
If the text refers to the labelled things, the own page must beat the sheet-mates.

Permutation test: the label sets of the pages of one sheet are dealt to those pages at random.
Also listed: how many label words occur in the paragraph text at all, and where the rare ones occur.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/label_links.py
"""

from __future__ import annotations

import random
import statistics
from pages import Page
from pages import voynich_pages
from collections import Counter
from word_parts import split
from collections import defaultdict
from burst_structure import edit_distance

MINIMUM_TEXT = 40
PERMUTATIONS = 2000
KINDS = ("exact", "without prefix", "within one edit")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(19)
    pages = [p for p in voynich_pages() if len(p.words) >= MINIMUM_TEXT]
    labelled = [p for p in pages if p.labels]
    print(f"  pages with labels and at least {MINIMUM_TEXT} words of text: {len(labelled)}; labels {sum(len(p.labels) for p in labelled)}")
    by_section = defaultdict(list)
    for p in labelled:
        by_section[p.section, p.language].append(p)
    for (section, language), members in sorted(by_section.items(), key=lambda item: -len(item[1])):
        if len(members) >= 4:
            report(f"section {section}, language {language}", members, pages, rng)
    report("all sections", labelled, pages, rng)


def report(name: str, members: list[Page], pages: list[Page], rng: random.Random) -> None:
    labels = {p.name: [w for line in p.labels for w in line if len(w) >= 2] for p in members}
    mates = {p.name: [q for q in pages if q is not p and (q.quire, q.sheet) == (p.quire, p.sheet)] for p in members}
    others = {p.name: [q for q in pages if (q.section, q.language, q.hand) == (p.section, p.language, p.hand) and (q.quire, q.sheet) != (p.quire, p.sheet)] for p in members}
    usable = [p for p in members if labels[p.name] and mates[p.name]]
    if len(usable) < 3:
        return
    index = {q.name: views(q) for q in pages}
    cache: dict[tuple[Word, str, int], int] = {}

    def hits(word: Word, q: Page, kind: int) -> int:
        key = (word, q.name, kind)
        if key not in cache:
            cache[key] = count(word, index[q.name], kind)
        return cache[key]

    def pooled(word: Word, group: list[Page], kind: int) -> float:
        total = sum(index[q.name][3] for q in group)
        return 1000 * sum(hits(word, q, kind) for q in group) / total if total else 0.0

    def rates(assignment: dict[str, list[Word]]) -> list[tuple[float, float, float]]:
        out = []
        for kind in range(len(KINDS)):
            own, mate, other = [], [], []
            for p in usable:
                for w in assignment[p.name]:
                    own.append(pooled(w, [p], kind))
                    mate.append(pooled(w, mates[p.name], kind))
                    if others[p.name]:
                        other.append(pooled(w, others[p.name], kind))
            out.append((statistics.fmean(own), statistics.fmean(mate), statistics.fmean(other) if other else float("nan")))
        return out

    observed = rates(labels)
    by_sheet = defaultdict(list)
    for p in usable:
        by_sheet[p.quire, p.sheet].append(p.name)
    exceed = [0] * len(KINDS)
    for _ in range(PERMUTATIONS):
        fake = dict(labels)
        for names in by_sheet.values():
            shuffled = rng.sample(names, len(names))
            for a, b in zip(names, shuffled):
                fake[a] = labels[b]
        permuted = rates(fake)
        for kind in range(len(KINDS)):
            exceed[kind] += permuted[kind][0] - permuted[kind][1] >= observed[kind][0] - observed[kind][1]
    multi = sum(1 for names in by_sheet.values() if len(names) > 1)
    print(f"\n  {name}: {len(usable)} pages, {sum(len(labels[p.name]) for p in usable)} label words, {multi} sheets with more than one labelled page")
    print(f"    {'':<18}{'own page':>10}{'sheet-mates':>13}{'rest of section':>17}{'own / mates':>13}{'p':>8}   (occurrences per 1000 words of text)")
    for kind, label in enumerate(KINDS):
        own, mate, other = observed[kind]
        print(f"    {label:<18}{own:>10.2f}{mate:>13.2f}{other:>17.2f}{own / mate if mate else float('nan'):>13.2f}{exceed[kind] / PERMUTATIONS:>8.3f}")

    everywhere = Counter(w for q in pages for w in q.words)
    words = [(w, p) for p in usable for w in labels[p.name]]
    found = [(w, p) for w, p in words if everywhere[w]]
    on_own = sum(1 for w, p in words if index[p.name][0][w])
    on_sheet = sum(1 for w, p in words if any(index[q.name][0][w] for q in mates[p.name]))
    once = sum(1 for w, _ in words if everywhere[w] == 1)
    print(f"    label words found in paragraph text anywhere: {len(found)} of {len(words)} ({len(found) / len(words):.0%}); on the own page {on_own / len(words):.0%}; on a sheet-mate page {on_sheet / len(words):.0%}; exactly once in the whole text {once / len(words):.0%}")
    rare = sorted(((everywhere[w], "".join(w), w, p) for w, p in found if everywhere[w] <= 5), key=lambda item: item[:2])[:16]
    for total, shown, w, p in rare:
        where = [q for q in pages if index[q.name][0][w]]
        tags = ("   <- own page" if p in where else "") + ("   <- same sheet" if any(q in mates[p.name] for q in where) else "")
        print(f"      label {shown:<12} on {p.name:<8} occurs {total}x in text: {' '.join(q.name for q in where)}{tags}")


def views(page: Page) -> tuple[Counter, Counter, list[Word], int]:
    words = page.words
    return Counter(words), Counter(stem(w) for w in words), sorted(set(words)), len(words)


def stem(word: Word) -> Word:
    _, core, ending = split(word)
    return core + ending


def count(word: Word, view: tuple, kind: int) -> int:
    exact, stems, types, _ = view
    if kind == 0:
        return exact[word]
    if kind == 1:
        return stems[stem(word)]
    return sum(exact[t] for t in types if abs(len(t) - len(word)) <= 1 and edit_distance(t, word) <= 1)


if __name__ == "__main__":
    main()
