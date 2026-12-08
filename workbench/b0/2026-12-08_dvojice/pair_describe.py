"""
Where the rule of family B (pair_common.py: L1 = alphabet[pos of the anchor], L2 = alphabet[(pos + shift of the edit)
mod 17]) cannot write Latin with the words of a text: the pairs of letters no word of the text carries under the key
its plant was written with, and the anchors of the words beside the letters of the language. A description, no
reader; family A on the same text beside.

Question  which pairs of neighbouring letters of Latin have no word under a balanced key of the axis?
Measure   per axis: the share of the pairs of the plain text that have no word (by the language's shares of pairs),
          the TOP most frequent such pairs with their shares, and how many of the 289 pairs have a word; for family B
          the share of the words per anchor beside the shares of the most frequent letters of the language.
Null      none.
Control   the key is the one pair_common.planted fits (the same seeds as the plants of pair_run.py).
Merged    what pair_common says.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_describe.py > results/2026-12-08_two_letters_per_word/unwritten_pairs_run.txt
"""

from __future__ import annotations

import collections

import numpy as np

import pair_common as pair
from box import sources
from box.battery import stem_runs
from box.plaintext import folded17

UNIT = "hand 2"
PAGES = 12
AXES = (
    pair.Axis("B", "stem", "12", "tall"),
    pair.Axis("B", "stem", "12", "first"),
    pair.Axis("B", "stem", "12", "last"),
    pair.Axis("A", "stem", "12"),
)
TOP = 15
LANGUAGE = "latin"


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    shape = pair.manuscript(UNIT, PAGES, False, False)
    model = folded17.trained(LANGUAGE, folded17.held_out_text(LANGUAGE))
    shares = pair.pair_shares(model)
    letters = np.exp2(model.uni)
    top = np.argsort(-letters)[:6]
    print(f"{UNIT}, {PAGES} pages, {len(shape)} words; plain text {LANGUAGE}")
    print(
        "the most frequent letters of the language: "
        + ", ".join(f"{folded17.LETTERS[at]} {letters[at]:.3f}" for at in top)
    )
    for axis in AXES:
        units, weights = key_units(shape, axis)
        have = np.bincount(units, weights=weights, minlength=len(shares))
        missing = np.flatnonzero(have == 0)
        worst = missing[np.argsort(-shares[missing])][:TOP]
        print(f"\n== {axis}")
        print(
            f"   pairs of letters with a word: {int((have > 0).sum())} of {len(shares)}; share of the plain text's pairs with no word: {shares[missing].sum():.3f}"
        )
        print(
            "   the most frequent pairs with no word (share): "
            + ", ".join(f"{spelled(at)} {shares[at]:.4f}" for at in worst)
        )
        if axis.family == "B":
            show_anchors(shape, axis)


def key_units(shape: pair.Text, axis: pair.Axis) -> tuple[np.ndarray, np.ndarray]:
    """Per word class of the text the pair of letters it writes under the key of the plant of an axis, and its count."""
    kept: dict = {}
    fit = pair.balanced

    def remembering(key, weights, target, rng) -> float:
        found = fit(key, weights, target, rng)
        kept.update(key=key, weights=weights)
        return found

    pair.balanced = remembering
    try:
        pair.planted(shape, axis, LANGUAGE, 0.0, 1)
    finally:
        pair.balanced = fit
    return kept["key"].units(), kept["weights"]


def show_anchors(shape: pair.Text, axis: pair.Axis) -> None:
    text = pair.halved(shape, axis.split)
    places = {place: sign for sign, place in stem_runs.row_places().items() if sign != "p"}
    counts: collections.Counter = collections.Counter()
    for stem in text.first:
        place = stem_runs.anchor(pair.anchor_head(stem), axis.rule)
        counts[places[place] if place != stem_runs.BARE else "bare " + "".join(pair.anchor_head(stem))] += 1
    shown = ", ".join(f"{name} {count / len(text):.3f}" for name, count in counts.most_common(8))
    print(f"   the anchors of the words (share of words; each is ONE letter as L1): {shown}; {len(counts)} kinds")


def spelled(unit: int) -> str:
    return folded17.LETTERS[unit // pair.LETTERS] + folded17.LETTERS[unit % pair.LETTERS]


if __name__ == "__main__":
    main()
