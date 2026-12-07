"""
What the grouped edit reader of grouped_run.py writes from f66r.50 .. f66r.55, f57r.1 .. f57r.6, the first lines of
f76r (a learning page of hand 2) and of f75v (a held-out page of hand 2): per line the words, their digits, the
letters the key of hand 2 gives the groups, and the same letters as the battery's solver relabels them (its
substitution found on the held-out pages of hand 2).

The key is the one stored with the manuscript row of the view (found on the learning pages of hand 2; f66r and f57r
are not pages of the hand: they are read with a key from elsewhere). Letters are classes of letters: the solver
relabels them, `a` is not a claim about a. The letter of a group stands under the first word of the group; `.` is a
word inside a group or one that carries nothing there, `?` a symbol the learning pages never had, `-` (digits) a word
skipped on the axis `carriers` or with an edit the hand's learning pages do not have.

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_skupiny ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_skupiny/grouped_show.py > results/2026-12-07_grouped_edit_reader/show_run.txt
"""

from __future__ import annotations

import numpy as np

import grouped_run as grouped
from box.battery import models
from box.battery import decrypt
from box.battery import edit_digits
from box.battery import many_to_one
from box.plaintext import folded17

HAND = "hand 2"
FIRST_LINES = 4
SHOWN = {
    "f66r": tuple(f"f66r.{line}" for line in range(50, 56)),
    "f57r": tuple(f"f57r.{line}" for line in range(1, 7)),
    "f76r": FIRST_LINES,
    "f75v": FIRST_LINES,
}


def main() -> None:
    rows = grouped.done(grouped.OUT / "manuscript.jsonl")
    shape = grouped.manuscript(HAND)
    carrying = {stem for stem, kept in zip(shape.stems, grouped.carriers(shape)) if kept}
    for name, row in rows.items():
        cell = grouped.Cell.named(name)
        if cell.hand != HAND:
            continue
        view = grouped.hand_views(HAND)[cell.view]
        key = np.array(row["key"])
        solver = solver_letters(shape, view, cell, row["phase"], key)
        added = (f", key under {cell.language}" if cell.language != grouped.LANGUAGE else "") + (
            ", only carrying stems (other words skipped)" if cell.carrier else ""
        )
        print(f"== {view.rule()}; reset by {cell.reset}, phase {row['phase']}{added}")
        print(
            f"   held-out pages: C {row['c']:.3f} E {row['e']:.3f}; draws under the text {row['above']}; read {row['read']}"
        )
        print(f"   solver on the held-out pages: {row['latin'][:120]}")
        for page, loci in SHOWN.items():
            show_page(page, loci, view, cell, row["phase"], key, solver, carrying)
        print()


def solver_letters(
    shape: grouped.Text, view: edit_digits.View, cell: grouped.Cell, phase: int, key: np.ndarray
) -> np.ndarray:
    """Per letter class of the key the Latin letter the battery's solver gives it on the held-out pages."""
    chains, _ = grouped.page_symbols(shape, view, cell.reset, phase, cell.carrier)
    seen = np.bincount(np.concatenate(chains[0::2]), minlength=view.size) > 0
    letters = many_to_one.apply(key, [np.where(seen[chain], chain, -1) for chain in chains[1::2]])
    reading = decrypt.Reading([[(int(letter),) for letter in page] for page in letters if len(page)])
    return decrypt.solve(reading, shifts=False).mapping


def show_page(
    page: str,
    loci: tuple[str, ...] | int,
    view: edit_digits.View,
    cell: grouped.Cell,
    phase: int,
    key: np.ndarray,
    solver: np.ndarray,
    carrying: set,
) -> None:
    text = grouped.text_of(page, (page,))
    digits = safe_digits(view, text.edits)
    if cell.carrier:
        digits = np.where([stem in carrying for stem in text.stems], digits, -1)
    carried = ["."] * len(text)
    solved = ["."] * len(text)
    weights = view.states ** np.arange(view.k - 1, -1, -1)
    for segment in text.segments(cell.reset)[0]:
        if cell.carrier:
            segment = segment[digits[segment] >= 0]
        for group in grouped.grouped_words(segment[phase:], view.k):
            if (digits[group] < 0).any():
                carried[group[0]] = solved[group[0]] = "?"
                continue
            letter = int(key[int(digits[group] @ weights)])
            carried[group[0]] = folded17.LETTERS[letter]
            solved[group[0]] = models.LATIN[int(solver[letter])]
    if isinstance(loci, int):
        loci = tuple(dict.fromkeys(text.loci))[:loci]
    for locus in loci:
        at = [k for k in range(len(text)) if text.loci[k] == locus]
        print(f"   {locus:<8} " + " ".join(text.written[k] for k in at))
        print(f"   {'digits':<8} " + " ".join("-" if digits[k] < 0 else str(digits[k]) for k in at))
        print(f"   {'key':<8} " + "".join(carried[k] for k in at) + "     solver: " + "".join(solved[k] for k in at))


def safe_digits(view: edit_digits.View, edits) -> np.ndarray:
    """The digits of words; -1 where the view's text had no such value of a part."""
    out = []
    for edit in edits:
        try:
            out.append(view.digit(edit))
        except KeyError:
            out.append(-1)
    return np.array(out, dtype=np.int64)


if __name__ == "__main__":
    main()
