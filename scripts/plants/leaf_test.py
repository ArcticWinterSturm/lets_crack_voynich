"""
The same plant drawn twice, by the leaf: is the pharma label like a word on the other side of the herbal leaf?

A reader (docs/pozorovani/popisky_farmacie.md, 2 Oct 2026) saw twice that the word of a pharma label stood on
one side of a herbal leaf while the matching plant was drawn on the other side. label_test.py looks only at
the page of the paired plant. Here the same pairs and the same measure (the smallest normalized edit distance
between the label and any word, rank among all units, 0.5 = no relation) for three units: the paired page, the
other side of its leaf, and the whole leaf.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/leaf_test.py
"""

from __future__ import annotations

import re
import random
import statistics
from lines import GLYPHS
from variants import merge
from pages import voynich_pages
from plants.label_test import view
from plants.label_test import PAIRS
from variants import FREE_VARIANTS
from plants.label_test import distance

PERMUTATIONS = 20_000


def main() -> None:
    rng = random.Random(31)
    herbal = {p.name: p.words for p in voynich_pages() if p.section == "H" and len(p.words) >= 20}
    usable = [pair for pair in PAIRS if pair[4] in herbal]
    variants = dict(FREE_VARIANTS, sh="ch")
    labels = {pair[1]: [tuple(GLYPHS.findall(merge(w, variants))) for w in pair[3].split()] for pair in usable}
    leaves = {}
    for name, words in herbal.items():
        leaves.setdefault(leaf(name), {})[name] = words
    print(f"  {len(herbal)} herbal pages on {len(leaves)} leaves, {len(usable)} pairs; mean rank (0.5 = no relation), p = share of {PERMUTATIONS} random assignments at least as low")
    units = {
        "the paired page": lambda page: [page],
        "the other side of the leaf": lambda page: [name for name in leaves[leaf(page)] if name != page],
        "the whole leaf": lambda page: list(leaves[leaf(page)]),
    }
    groups = {"strong": [p for p in usable if p[0] == "strong"], "weak": [p for p in usable if p[0] == "weak"], "all": usable}
    for title, pages_of in units.items():
        print(f"\n   {title}")
        for form_index, form in enumerate(("as written", "without prefix")):
            types = {name: sorted({view(w, form_index) for w in words} - {()}) for name, words in herbal.items()}
            table = {}
            own = {}
            for pair in usable:
                distances = {}
                for page in herbal:
                    members = pages_of(page)
                    if members:
                        distances[page] = min(distance(view(label, form_index), w) for label in labels[pair[1]] for name in members for w in types[name])
                if pair[4] not in distances:
                    continue
                order = sorted(distances.values())
                ranks = {page: (order.index(d) + (order.count(d) - 1) / 2) / (len(order) - 1) for page, d in distances.items()}
                table[pair[1]] = list(ranks.values())
                own[pair[1]] = ranks[pair[4]]
            cells = []
            for name, group in groups.items():
                group = [p for p in group if p[1] in own]
                observed = statistics.fmean(own[p[1]] for p in group)
                hits = sum(statistics.fmean(rng.choice(table[p[1]]) for p in group) <= observed for _ in range(PERMUTATIONS))
                cells.append(f"{name} ({len(group)}) {observed:.3f}, p {hits / PERMUTATIONS:.3f}")
            print(f"     {form:<16}" + "   ".join(cells))


def leaf(page: str) -> str:
    return re.match(r"f\d+", page).group(0)


if __name__ == "__main__":
    main()
