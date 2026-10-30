"""
The same plant drawn twice: does its label in the pharma section resemble a word on its herbal page?

Pairs come from the literature (docs/reserse/pharma_herbal_matches.md); which label stands at which drawing was
checked on the scans (scans/hires, 1 Oct 2026) unless marked "tag" (Petersen number in the ZL transliteration).
Class "strong" = several independent proposers of the pair, "weak" = one proposer or "some similarity".

Statistic per pair: the smallest normalized edit distance between the label and any word of a herbal page,
and the rank of the paired page among all herbal pages (0 = closest, 1 = farthest, ties get the middle rank).
Mean rank 0.5 = no relation. Compared in three forms of the words: as written, without the prefix
(core + ending; a label is the form "on its own", in text the prefix follows the previous word), core only.
Permutation test: the paired pages are replaced by random herbal pages.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/label_test.py
"""

from __future__ import annotations

import random
import statistics
from lines import GLYPHS
from variants import merge
from pages import voynich_pages
from word_parts import split
from variants import FREE_VARIANTS
from box.language.edit_distance import edit_distance

PAIRS = (
    ("strong", 5, "f102r2", "koldarod", "f18v", "tag"),
    ("strong", 6, "f102r2", "odalydary", "f23r", "tag"),
    ("strong", 7, "f102v1", "loralody", "f19r", "tag"),
    ("strong", 9, "f89v2", "daseky", "f48r", "tag"),
    ("strong", 8, "f89v2", "chokam", "f48v", "scan: fifth plant of the top row"),
    ("weak", 10, "f99r", "tolsasy", "f96v", "tag"),
    ("weak", 11, "f100r", "sochorcfhy", "f96v", "tag"),
    ("weak", 12, "f100v", "ykchochdy", "f90v2", "tag"),
    ("weak", 13, "f100r", "otear", "f90v1", "tag"),
    ("weak", 14, "f99v", "otal chor olekor", "f90v1", "tag"),
    ("weak", 15, "f99v", "otal chor olekor", "f34v", "tag"),
    ("weak", 16, "f99r", "oaro", "f51r", "tag"),
    ("weak", 17, "f100v", "tolchd", "f3v", "tag"),
    ("weak", 18, "f88r", "ofaldo", "f90r2", "scan: second plant of the third row (new)"),
    ("weak", 19, "f88r", "sorory okol", "f15v", "scan: third plant of the second row has sorory to its right and okol above"),
    ("weak", 20, "f88v", "dararda", "f94v", "scan: confirmed"),
    ("weak", 21, "f89r1", "otoldy", "f57r", "scan: confirmed"),
    ("weak", 22, "f89r1", "ararchodaiin", "f43v", "scan: confirmed"),
    ("weak", 23, "f89r1", "otorain", "f30r", "scan: confirmed"),
    ("weak", 24, "f89r1", "sydarary rydarary", "f33r", "scan: confirmed, the root with faces"),
    ("weak", 25, "f89r2", "saloiinsheol", "f35v", "scan: confirmed"),
    ("weak", 26, "f89r2", "sodar", "f87v", "scan: first plant of the third row (new)"),
    ("weak", 27, "f89v2", "okam", "f10v", "scan: confirmed"),
    ("weak", 28, "f89v2", "chokaro", "f40v", "scan: corrected, was darcheor"),
    ("weak", 29, "f89v2", "dykaran", "f24r", "scan: confirmed"),
    ("weak", 30, "f89v1", "darshody", "f90v1", "scan: confirmed"),
    ("weak", 31, "f99v", "otoldy", "f44r", "tag"),
    ("weak", 32, "f100v", "opchor", "f13v", "tag"),
    ("weak", 38, "f102v2", "sarol", "f36r", "tag"),
)
PERMUTATIONS = 20_000
FORMS = ("as written", "without prefix", "core only")

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(29)
    herbal = {p.name: p.words for p in voynich_pages() if p.section == "H" and len(p.words) >= 20}
    missing = sorted({pair[4] for pair in PAIRS} - set(herbal))
    print(f"  {len(herbal)} herbal pages; paired pages not found among them: {missing}")
    usable = [pair for pair in PAIRS if pair[4] in herbal]

    variants = dict(FREE_VARIANTS, sh="ch")
    labels = {pair[1]: [tuple(GLYPHS.findall(merge(w, variants))) for w in pair[3].split()] for pair in usable}
    ranks = {form: {} for form in FORMS}
    nearest = {}
    for form_index, form in enumerate(FORMS):
        views = {name: sorted({view(w, form_index) for w in words} - {()}) for name, words in herbal.items()}
        for pair in usable:
            distances = {name: min(distance(view(label, form_index), w) for label in labels[pair[1]] for w in types) for name, types in views.items()}
            own = distances[pair[4]]
            below = sum(d < own for d in distances.values())
            equal = sum(d == own for d in distances.values())
            ranks[form][pair[1]] = (below + (equal - 1) / 2) / (len(distances) - 1)
            if form_index == 0:
                best = min(((distance(label, w), "".join(w)) for label in labels[pair[1]] for w in views[pair[4]]))
                nearest[pair[1]] = best

    print(f"\n  {'#':>3} {'class':<7}{'label':<20}{'herbal':<7}{'nearest word on that page':<28}" + "".join(f"{form:>16}" for form in FORMS) + "   how the label was assigned")
    for pair in usable:
        best = nearest[pair[1]]
        print(f"  {pair[1]:>3} {pair[0]:<7}{pair[3]:<20}{pair[4]:<7}{f'{best[1]} ({best[0]:.2f})':<28}" + "".join(f"{ranks[form][pair[1]]:>16.2f}" for form in FORMS) + f"   {pair[5]}")

    names = list(herbal)
    print(f"\n  mean rank of the paired page (0.5 = no relation); p = share of {PERMUTATIONS} random page assignments with a mean at least as low")
    print(f"  {'':<34}{'pairs':>6}" + "".join(f"{form:>24}" for form in FORMS))
    groups = {
        "strong": [p for p in usable if p[0] == "strong"],
        "strong, not used before (chokam)": [p for p in usable if p[1] == 8],
        "weak": [p for p in usable if p[0] == "weak"],
        "weak, label checked on the scan": [p for p in usable if p[0] == "weak" and p[5].startswith("scan")],
        "weak, label by tag": [p for p in usable if p[0] == "weak" and p[5] == "tag"],
        "all": usable,
    }
    for form_index, form in enumerate(FORMS):
        views = {name: sorted({view(w, form_index) for w in words} - {()}) for name, words in herbal.items()}
        table = {}
        for pair in usable:
            distances = [min(distance(view(label, form_index), w) for label in labels[pair[1]] for w in views[name]) for name in names]
            order = sorted(distances)
            table[pair[1]] = [(order.index(d) + (order.count(d) - 1) / 2) / (len(distances) - 1) for d in distances]
        ranks[form]["__table__"] = table
    for label, group in groups.items():
        if not group:
            continue
        cells = ""
        for form in FORMS:
            table = ranks[form]["__table__"]
            observed = statistics.fmean(ranks[form][p[1]] for p in group)
            hits = sum(statistics.fmean(rng.choice(table[p[1]]) for p in group) <= observed for _ in range(PERMUTATIONS))
            cells += f"{f'{observed:.3f} (p {hits / PERMUTATIONS:.3f})':>24}"
        print(f"  {label:<34}{len(group):>6}{cells}")


def view(word: Word, form: int) -> Word:
    if form == 0:
        return word
    _, core, ending = split(word)
    return core + ending if form == 1 else core


def distance(a: Word, b: Word) -> float:
    if not a or not b:
        return 1.0
    return edit_distance(a, b) / max(len(a), len(b))


if __name__ == "__main__":
    main()
