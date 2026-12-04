"""
The chain of adjustments shown on words (a description, no registration, no verdict): under every word of f66r
lines 50 to 56 and of one line of f76r its stem, its S1 symbol (runs of e / ending) and the letter of the symbol by
frequency in B; the ten most frequent pairs of neighbouring S1 symbols in B against null a (adjustments dealt among
the words of the same stem within the page, DRAWS times); the five longest runs of words of one stem in B with their
adjustments, and how many runs of every length B has.

Letters   the S1 symbols of B (all hands) by frequency: a the most frequent, b the next ...; a symbol B has fewer
          than five times is `other` and gets `?`.
Merged    as chain_common: the stem N4, the first reading of a word.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_retez ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_show.py > results/2026-12-04_edit_sequence/show_run.txt
"""

from __future__ import annotations

import string
import itertools
import statistics
import collections

import numpy as np

import edit_common as edit
import chain_common as chains
from box import sources

SEED = 120406
DRAWS = 200
SHOWN_F66R = tuple(f"f66r.{number}" for number in range(50, 57))
OTHER_PAGE = "f76r"
LETTERS = string.ascii_lowercase + string.ascii_uppercase
TOP_PAIRS = 10
LONGEST = 5


def main() -> None:
    book = sources.pages(language="B")
    f66r = sources.page("f66r")
    f76r = sources.page(OTHER_PAGE)
    print(sources.banner(book, f66r, f76r))
    words = chains.words_of(edit.manuscript_corpus("B", book))
    chain = chains.chain_of(words, chains.MAIN_CHAIN)
    letter = {label: letter_of(k, chain) for k, label in enumerate(chain.labels)}
    print(f"\nB: {len(words.stem)} words. LETTERS of the S1 symbols (runs of e / ending) by frequency in B:")
    counts = np.bincount(chain.sym, minlength=chain.size)
    print("  " + ", ".join(f"{letter_of(k, chain)} = {chain.text(k)} ({counts[k]})" for k in range(chain.size)))

    print("\nWORDS: per word written | stem | S1 symbol | letter")
    shown = edit.manuscript_corpus("f66r", f66r).lines()
    show_lines([line for line in shown if line[0].locus in SHOWN_F66R], letter)
    show_lines([babbling_line(edit.manuscript_corpus(OTHER_PAGE, f76r).lines())], letter)

    show_pairs(words, chain)
    show_runs(words)


def letter_of(number: int, chain: chains.Chain) -> str:
    return "?" if chain.labels[number] == chains.OTHER or number >= len(LETTERS) else LETTERS[number]


def show_lines(lines: list[list[edit.Token]], letter: dict) -> None:
    for line in lines:
        cells = [
            (
                token.written,
                " ".join(token.stem),
                f"{token.parts[1]}/{token.parts[2]}",
                letter.get(token.parts[1:], "?"),
            )
            for token in line
        ]
        widths = [max(len(part) for part in cell) for cell in cells]
        print(f"  {line[0].locus}{' (first line of a paragraph)' if line[0].first_line else ''}")
        for row, title in enumerate(("word", "stem", "S1", "letter")):
            print(f"    {title:7s}" + "  ".join(cell[row].ljust(width) for cell, width in zip(cells, widths)))
        print(f"    chain  {''.join(cell[3] for cell in cells)}")


def babbling_line(lines: list[list[edit.Token]]) -> list[edit.Token]:
    """The first line of the page with two consecutive words of one stem; its fifth line when there is none."""
    for line in lines:
        if any(first.stem == second.stem for first, second in itertools.pairwise(line)):
            return line
    return lines[4]


def show_pairs(words: chains.Words, chain: chains.Chain) -> None:
    found = chains.layout(words)
    size = chain.size

    def pair_counts(sym: np.ndarray) -> np.ndarray:
        return np.bincount(sym[found.back[:, 0]] * size + sym[found.cur], minlength=size * size)

    real = pair_counts(chain.sym)
    rng = np.random.default_rng(SEED)
    nulls = np.array([pair_counts(chain.sym[chains.dealt_source(words, "page", rng)]) for _ in range(DRAWS)])
    print(
        f"\nPAIRS of neighbouring S1 symbols in B ({len(found.cur)} pairs inside lines), the {TOP_PAIRS} most frequent:"
        f" count, mean and sd of null a ({DRAWS} draws), z"
    )
    for at in np.argsort(-real)[:TOP_PAIRS]:
        first, second = divmod(int(at), size)
        mean, sd = nulls[:, at].mean(), nulls[:, at].std(ddof=1)
        print(
            f"  {chain.text(first):>8s} -> {chain.text(second):8s} ({letter_of(first, chain)}{letter_of(second, chain)})"
            f"  {real[at]:5d}  null a {mean:7.1f} sd {sd:5.1f}  "
            + (f"z {(real[at] - mean) / sd:+.1f}" if sd else "fixed by the stems")
        )
    same = np.arange(size) * size + np.arange(size)
    null_same = nulls[:, same].sum(1)
    print(
        f"  pairs of the same symbol: {real[same].sum()} of {len(found.cur)}; null a {null_same.mean():.1f} sd"
        f" {null_same.std(ddof=1):.1f}, z {(real[same].sum() - null_same.mean()) / null_same.std(ddof=1):+.1f}"
    )


def show_runs(words: chains.Words) -> None:
    runs = []
    for _, found in itertools.groupby(words.tokens, key=lambda token: (token.line, token.stem)):
        run = list(found)
        if len(run) >= 2:
            runs.append(run)
    sizes = collections.Counter(len(run) for run in runs)
    print(
        f"\nRUNS of consecutive words of one stem in B: {len(runs)} runs, {sum(len(run) - 1 for run in runs)} pairs; by"
        f" length: " + ", ".join(f"{size} words {count}" for size, count in sorted(sizes.items()))
    )
    print(
        f"  mean length {statistics.fmean(len(run) for run in runs):.2f}; the {LONGEST} longest (adjustment = prefix/e/ending):"
    )
    for run in sorted(runs, key=lambda run: (-len(run), run[0].locus))[:LONGEST]:
        print(
            f"  {run[0].locus}, stem {' '.join(run[0].stem)}, {len(run)} words: {' '.join(token.written for token in run)}"
        )
        print(f"      {'  '.join('/'.join(token.parts) for token in run)}")


if __name__ == "__main__":
    main()
