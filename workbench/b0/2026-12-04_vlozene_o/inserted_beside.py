"""
POST HOC, after the look at the manuscript rows of inserted_held.py: where do the pairs of different bodies with the
`o` in both words sit? The registered unit (B hands 2 and 3) has none over the null; all hands of B have twice as
many. This lists the same values for the pages outside hands 2 and 3 and for single pages. A description, no verdict:
these units are far under the size the control was passed on.

Measure   inserted_held.measure as it is (`both` of pairs of different and of the same body, 1 to 10 words apart).
Nulls     c (the order of the `o` of every body of a page turned), n and a of inserted_common; 1000 draws.
Control   none here; the planted texts of inserted_held.py were read on 5786 pairs, not on units of this size.
Merged    as inserted_common; every page as box.sources gives it (f66r from remotefox/cteni, not from paper).

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_vlozene_o/inserted_beside.py
"""

from __future__ import annotations

import random
import collections

import edit_common as edit
import inserted_held as held
import inserted_common as inserted
from box import sources

SEED = 120408
DRAWS = 1000
NULLS = ("c", "n", "a")
MAIN_HANDS = ("2", "3")
PAGES = ("f57r", "f66r", "f104r", "f113r", "f105r", "f86v3")


def main() -> None:
    book = sources.pages(language="B")
    print(sources.banner(book))
    print(
        f"inserted_beside: POST HOC, no verdict; {DRAWS} draws a null, seed {SEED}; both = the share of pairs of words"
        f" with the sign, 1 to {inserted.DISTANCES} words apart on a page, with the o in both words"
    )
    corpus = edit.manuscript_corpus("B", book)
    hand_of = {page.name: page.hand for page in book}
    outside = sorted({name for name, hand in hand_of.items() if hand not in MAIN_HANDS})
    print(
        f"pages of language B outside hands 2 and 3: {', '.join(f'{name} (hand {hand_of[name]})' for name in outside)}"
    )
    print(per_page(corpus, hand_of))

    units = {
        "B outside hands 2 and 3": outside,
        "B hand 5": [name for name in outside if hand_of[name] == "5"],
        "B hand 5 without f57r and f66r": [name for name in outside if hand_of[name] == "5" and name not in PAGES[:2]],
        **{name: [name] for name in PAGES},
    }
    for label, names in units.items():
        chosen = edit.Corpus(label, corpus.components, tuple(t for t in corpus.tokens if t.page in names))
        values = held.measure(held.Case(chosen, "nothing", NULLS, DRAWS), random.Random(f"{SEED} {label}"))
        print(f"\nUNIT {label} ({len(names)} pages, {len(chosen.tokens)} words)")
        print(unit_lines(values))


def per_page(corpus: edit.Corpus, hand_of: dict[str, str]) -> str:
    """Per hand the pairs of different bodies with the `o` in both words, and the pages that have any."""
    field = inserted.field_of(corpus)
    gauge = inserted.gauge_of(field, "different")
    near = gauge.cell >= 0
    both = near & (field.long[gauge.pairs.first] == 1) & (field.long[gauge.pairs.second] == 1)
    pages = [corpus.tokens[at].page for at in gauge.pairs.first[both].tolist()]
    by_page = collections.Counter(pages)
    by_hand = collections.Counter(hand_of[page] for page in pages)
    lines = [
        "pairs of different bodies with the o in both words (bodies free in all of B), by hand: "
        + ", ".join(f"hand {hand} {count}" for hand, count in sorted(by_hand.items()))
    ]
    lines.append(
        "  by page: " + ", ".join(f"{page} (hand {hand_of[page]}) {count}" for page, count in by_page.most_common())
    )
    return "\n".join(lines)


def unit_lines(values: dict) -> str:
    lines = []
    for tag, label in (("", "different"), ("same ", "same")):
        cells = ", ".join(
            f"null {null} {values[f'{tag}both mean {null}']:.5f} (p {values[f'{tag}both p {null}']:.3f})"
            for null in NULLS
        )
        lines.append(
            f"  pairs of {label} bodies {values[f'{tag}pairs']}, with the o in one at least"
            f" {values[f'{tag}pairs with o']}, in both {values[f'{tag}pairs both o']}: both {values[f'{tag}both']:.5f};"
            f" {cells}; movable n {values[f'{tag}movable n']:.2f}"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    main()
