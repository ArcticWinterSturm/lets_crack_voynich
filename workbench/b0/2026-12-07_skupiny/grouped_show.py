"""
What the grouped edit reader of grouped_run.py writes from f66r.50 .. f66r.55 and from the first lines of f76r: per
line the words, their digits, the letters the key of hand 2 gives the groups, and the same letters as the battery's
solver relabels them (its substitution found on the held-out pages of hand 2).

The key is the one stored with the manuscript row of the view (found on the learning pages of hand 2; f76r is one of
them, f66r is not a page of the hand). Letters are classes of letters: the solver relabels them, `a` is not a claim
about a. A group that starts in a line is shown under that line; `.` is a word that carries nothing there, `?` a symbol
the learning pages never had.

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
SHOWN = {
    "f66r": ("f66r.50", "f66r.51", "f66r.52", "f66r.53", "f66r.54", "f66r.55"),
    "f76r": ("f76r.1", "f76r.2", "f76r.3", "f76r.4"),
}


def main() -> None:
    rows = grouped.done(grouped.OUT / "manuscript.jsonl")
    shape = grouped.manuscript(HAND)
    for name, row in rows.items():
        cell = name.split(" | ")
        if not cell[1].startswith(HAND):
            continue
        view_name, reset = cell[2].split()
        view = grouped.hand_views(HAND)[view_name]
        key = np.array(row["key"])
        solver = solver_letters(shape, view, reset, row["phase"], key)
        print(
            f"== {view.rule()}; reset by {reset}, phase {row['phase']}; C {row['c']:.3f} E {row['e']:.3f} read {row['read']}"
        )
        print(f"   solver on the held-out pages: {row['latin'][:120]}")
        for page, loci in SHOWN.items():
            show_page(page, loci, view, reset, row["phase"], key, solver)
        print()


def solver_letters(shape: grouped.Text, view: edit_digits.View, reset: str, phase: int, key: np.ndarray) -> np.ndarray:
    """Per letter class of the key the Latin letter the battery's solver gives it on the held-out pages."""
    chains, _ = grouped.page_symbols(shape, view, reset, phase)
    seen = np.bincount(np.concatenate(chains[0::2]), minlength=view.size) > 0
    letters = many_to_one.apply(key, [np.where(seen[chain], chain, -1) for chain in chains[1::2]])
    reading = decrypt.Reading([[(int(letter),) for letter in page] for page in letters if len(page)])
    return decrypt.solve(reading, shifts=False).mapping


def show_page(
    page: str,
    loci: tuple[str, ...],
    view: edit_digits.View,
    reset: str,
    phase: int,
    key: np.ndarray,
    solver: np.ndarray,
) -> None:
    text = grouped.text_of(page, (page,))
    digits = safe_digits(view, text.edits)
    carried = ["."] * len(text)
    solved = ["."] * len(text)
    for segment in text.segments(reset)[0]:
        full = max(0, len(segment) - phase) // view.k
        for number in range(full):
            group = segment[phase + number * view.k : phase + (number + 1) * view.k]
            if (digits[group] < 0).any():
                carried[group[0]] = solved[group[0]] = "?"
                continue
            symbol = int(digits[group] @ view.states ** np.arange(view.k - 1, -1, -1))
            carried[group[0]] = folded17.LETTERS[int(key[symbol])]
            solved[group[0]] = models.LATIN[int(solver[int(key[symbol])])]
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
