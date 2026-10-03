"""
Label test on plant pairs chosen beforehand from the pictures alone (plants/rating/).

Pairs: plants/rating/labels.tsv (tier 1 = at least two of three blind raters agree with medium confidence,
tier 2 = all three agree, tier 3 = two of three agree; labels read on the scans afterwards).
Statistic as in label_test.py: the rank of the paired herbal page among all herbal pages by the smallest
normalized edit distance between the label and any word of the page (0 = closest, 0.5 = no relation), in
three forms of the words. p = share of random page assignments with a mean rank at least as low.
Control: the same pages with labels drawn from the other labels of the same pharma page.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/prereg_test.py
"""

from __future__ import annotations

import csv
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from variants import merge
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_HEADER
from pages import voynich_pages
from variants import FREE_VARIANTS
from plants.label_test import view
from plants.label_test import FORMS
from plants.label_test import distance

PERMUTATIONS = 20_000
KNOWN = {"f89v2_m12"}


def main() -> None:
    rng = random.Random(157)
    variants = dict(FREE_VARIANTS, sh="ch")
    herbal = {p.name: p.words for p in voynich_pages() if p.section == "H" and len(p.words) >= 20}
    names = list(herbal)
    rows = [r for r in csv.DictReader(open("plants/rating/labels.tsv"), delimiter="\t") if r["label"]]
    missing = [r["crop"] for r in rows if r["herbal_page"] not in herbal]
    rows = [r for r in rows if r["herbal_page"] in herbal]
    print(f"  {len(rows)} pairs with a label; paired page not among the herbal pages: {missing}")
    page_labels = pharma_labels(variants)

    tables = {}
    for form_index, form in enumerate(FORMS):
        views = {name: sorted({view(w, form_index) for w in words} - {()}) for name, words in herbal.items()}
        for r in rows:
            words = [tuple(GLYPHS.findall(merge(w, variants))) for w in r["label"].split()]
            tables[form, r["crop"]] = ranks(words, views, names, form_index)
            others = [w for w in page_labels[r["crop"].rsplit("_", 1)[0].removesuffix("_a").removesuffix("_b")] if w not in words]
            tables[form, r["crop"], "control"] = [ranks([w], views, names, form_index)[names.index(r["herbal_page"])] for w in others]

    print(f"\n  {'tier':<5}{'fragment':<13}{'label':<20}{'herbal':<7}" + "".join(f"{form:>16}" for form in FORMS))
    for r in rows:
        own = names.index(r["herbal_page"])
        print(f"  {r['tier']:<5}{r['crop']:<13}{r['label']:<20}{r['herbal_page']:<7}" + "".join(f"{tables[form, r['crop']][own]:>16.2f}" for form in FORMS) + ("   known" if r["crop"] in KNOWN else ""))

    groups = {
        "all tiers, new, one label only": [r for r in rows if r["crop"] not in KNOWN and " " not in r["label"]],
        "all tiers, new": [r for r in rows if r["crop"] not in KNOWN],
        "tiers 1 and 2, new": [r for r in rows if r["tier"] in "12" and r["crop"] not in KNOWN],
        "all tiers, with the known pair": rows,
    }
    print(f"\n  mean rank of the paired page (0.5 = no relation), p from {PERMUTATIONS} random assignments; in brackets the control with other labels of the pharma page")
    print(f"  {'':<34}{'pairs':>6}" + "".join(f"{form:>30}" for form in FORMS))
    for label, group in groups.items():
        cells = ""
        for form in FORMS:
            observed = statistics.fmean(tables[form, r["crop"]][names.index(r["herbal_page"])] for r in group)
            hits = sum(statistics.fmean(rng.choice(tables[form, r["crop"]]) for r in group) <= observed for _ in range(PERMUTATIONS))
            control = statistics.fmean(statistics.fmean(tables[form, r["crop"], "control"]) for r in group)
            cells += f"{f'{observed:.3f} (p {hits / PERMUTATIONS:.3f}) [{control:.2f}]':>30}"
        print(f"  {label:<34}{len(group):>6}{cells}")

    group = groups["all tiers, new, one label only"]
    print(f"\n  power on the {len(group)} one-label pairs: k of them get a word of their paired page with one glyph changed as label; mean rank and share of trials with p below 0.05 (as written)")
    form = FORMS[0]
    views = {name: sorted({view(w, 0) for w in words} - {()}) for name, words in herbal.items()}
    for k in (len(group), 5, 3, 2):
        means, hits = [], 0
        for _ in range(60):
            planted = set(rng.sample(range(len(group)), min(k, len(group))))
            own, pools = [], []
            for index, r in enumerate(group):
                if index in planted:
                    word = list(rng.choice([w for w in views[r["herbal_page"]] if len(w) >= 4]))
                    word[rng.randrange(len(word))] = rng.choice(("o", "e", "d", "l", "r", "y"))
                    table = ranks([tuple(word)], views, names, 0)
                else:
                    table = tables[form, r["crop"]]
                own.append(table[names.index(r["herbal_page"])])
                pools.append(table)
            observed = statistics.fmean(own)
            below = sum(statistics.fmean(rng.choice(pool) for pool in pools) <= observed for _ in range(400)) / 400
            means.append(observed)
            hits += below < 0.05
        print(f"     {k} of {len(group)} pairs real: mean rank {statistics.fmean(means):.2f}, detected in {hits / 60:.0%} of trials")


def ranks(label: list[tuple[str, ...]], views: dict, names: list[str], form: int) -> list[float]:
    """
    Rank of every herbal page for the label; a label of several words gets the mean of the ranks of its words
    (the smallest distance over the words would be decided by the commonest word).
    """
    total = [0.0] * len(names)
    for word in label:
        distances = [min(distance(view(word, form), w) for w in views[name]) for name in names]
        order = sorted(distances)
        for k, d in enumerate(distances):
            total[k] += (order.index(d) + (order.count(d) - 1) / 2) / (len(distances) - 1) / len(label)
    return total


def pharma_labels(variants: dict) -> dict[str, list[tuple[str, ...]]]:
    labels = {}
    page = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page = header.group(1)
            continue
        locus = LOCUS.match(raw)
        if locus and locus.group(4) == "L":
            for word in tokenize(locus.group(6)):
                if "?" not in word:
                    glyphs = tuple(GLYPHS.findall(merge(word, variants)))
                    if len(glyphs) >= 3:
                        labels.setdefault(page, []).append(glyphs)
    return labels


if __name__ == "__main__":
    main()
