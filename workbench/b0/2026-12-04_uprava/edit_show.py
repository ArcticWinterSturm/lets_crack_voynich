"""
The capacity of the adjustment shown on words (a description, no registration and no verdict; run after
edit_capacity.py measured the manuscript).

Tables    1  the five most frequent stems of items of rings 1, 3, 4 in B: their adjustments with counts and the
             words they are written as.
          2  every word of f66r with the stem of `otey`: its line, the words beside it, and what the model said
             from the surroundings (stem, place, first line, earlier lines of the page) and after the earlier
             ciphertext too: per component the most probable value with its probability and the probability of the
             value written. The model never saw f66r: the page is in a held-out fold.
          3  pairs of lines of one page where the same stem stands in the same surroundings (place in the line,
             first line or not, the same unit before and the same unit after) with a different adjustment: the
             places where a message would sit. The three with the least probable written adjustments first.
          4  babble: consecutive words with the same stem: how often the two agree against two independent
             draws from the adjustments of the stem, and the first pairs that differ.
Text      B whole, all hands, by box.sources (f66r in his reading); the model of edit_common.cascade on page folds.
Merged    as edit_common: the stem N4 of stem_common, the first reading of a word.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_show.py > results/2026-12-04_stem_edit_capacity/show_run.txt
"""

from __future__ import annotations

import itertools
import collections

import numpy as np

import edit_common as edit
import stem_common as stems
from box import sources

SETS = (edit.UPPER, edit.AFTER_SURROUNDINGS, edit.AFTER_ALL)
STEMS_SHOWN = 5
ADJUSTMENTS_SHOWN = 14
PAIRS_SHOWN = 3
BABBLE_SHOWN = 20
OTEY = stems.stem(("o", "t", "e", "y"), edit.LEVEL)
PAGE = "f66r"


def main() -> None:
    whole_b = sources.pages(language="B")
    print(sources.banner(whole_b))
    corpus = edit.manuscript_corpus("B", whole_b)
    found = edit.cascade(corpus, sets=SETS, guesses=True)
    print(
        f"B: {len(corpus.tokens)} words; whole adjustment {found.bits('whole', edit.UPPER):.3f} bits after the stem,"
        f" {found.bits('whole', edit.AFTER_SURROUNDINGS):.3f} after the surroundings, {found.bits('whole', edit.AFTER_ALL):.3f}"
        " after the earlier ciphertext too"
    )
    show_stems(corpus)
    show_page_stem(found, PAGE, OTEY)
    show_pairs(found)
    show_babble(corpus)


def show_stems(corpus: edit.Corpus) -> None:
    wheel = [token for token in corpus.tokens if token.stem in edit.wheel_stems() and len(token.stem) > 1]
    counts = collections.Counter(token.stem for token in wheel)
    print(f"\nSTEMS: the {STEMS_SHOWN} most frequent stems of items of rings 1, 3, 4 in B (marks of one sign left out)")
    for stem, total in counts.most_common(STEMS_SHOWN):
        items = sorted(
            {
                f"{ring}:{''.join(item)}"
                for ring in edit.WHEEL_RINGS
                for item, of_item in zip(stems.order.items_of(ring), stems.ring_stems(ring, edit.LEVEL))
                if of_item == stem
            }
        )
        adjustments: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
        for token in wheel:
            if token.stem == stem:
                adjustments[token.parts][token.written] += 1
        ordered = sorted(adjustments.items(), key=lambda pair: -sum(pair[1].values()))
        print(f"  stem {' '.join(stem)} ({total} words, {len(ordered)} adjustments; items {', '.join(items)})")
        print(f"    {'prefix/e/ending':18s}{'count':>6}  written as")
        for parts, written in ordered[:ADJUSTMENTS_SHOWN]:
            words = ", ".join(f"{word} {count}" for word, count in written.most_common(4))
            print(f"    {'/'.join(parts):18s}{sum(written.values()):6d}  {words}")
        rest = ordered[ADJUSTMENTS_SHOWN:]
        if rest:
            print(f"    {len(rest)} more adjustments, {sum(sum(written.values()) for _, written in rest)} words")


def guess_cell(found: edit.Cascade, name: str, at: int) -> str:
    """Per component `most probable value (its probability; the probability of the value written)`."""
    cells = []
    for component in found.corpus.components:
        value, p_value, p_written = found.guess[component, name][at]
        cells.append(f"{component} {value} ({p_value:.2f}; written {p_written:.2f})")
    return ", ".join(cells)


def show_page_stem(found: edit.Cascade, page: str, stem: edit.Units) -> None:
    corpus = found.corpus
    print(f"\nPAGE {page}: every word with the stem {' '.join(stem)}; the page was held out when it was predicted")
    for at, token in enumerate(corpus.tokens):
        if token.page != page or token.stem != stem:
            continue
        line = [other for other in corpus.tokens if other.line == token.line]
        before = line[token.place - 1].written if token.place else "|"
        after = line[token.place + 1].written if token.place + 1 < len(line) else "|"
        bits = found.whole(edit.AFTER_SURROUNDINGS)[at], found.whole(edit.AFTER_ALL)[at]
        print(
            f"  {token.locus} word {token.place + 1} of {token.length}{', first line of a paragraph' if token.first_line else ''}:"
            f" {before} [{token.written}] {after}   written {'/'.join(token.parts)}"
        )
        print(f"    from the surroundings ({bits[0]:.2f} bits): {guess_cell(found, edit.AFTER_SURROUNDINGS, at)}")
        print(f"    with the earlier ciphertext ({bits[1]:.2f} bits): {guess_cell(found, edit.AFTER_ALL, at)}")


def surroundings_key(line: list[edit.Token], token: edit.Token) -> tuple:
    before = line[token.place - 1].units[-1] if token.place else "|"
    after = line[token.place + 1].units[0] if token.place + 1 < len(line) else "|"
    return (token.page, token.stem, edit.place_class(token), edit.third(token), token.first_line, before, after)


def show_pairs(found: edit.Cascade) -> None:
    """Table 3: the same stem in the same surroundings on one page with a different adjustment."""
    corpus = found.corpus
    lines = {line[0].line: line for line in corpus.lines()}
    groups: dict[tuple, list[int]] = collections.defaultdict(list)
    for at, token in enumerate(corpus.tokens):
        if token.stem in edit.wheel_stems() and len(edit.options(token.units)) > 1:
            groups[surroundings_key(lines[token.line], token)].append(at)

    surprise = found.whole(edit.AFTER_ALL)
    pairs = []
    for members in groups.values():
        for first, second in itertools.combinations(members, 2):
            if corpus.tokens[first].parts != corpus.tokens[second].parts:
                pairs.append((float(surprise[first] + surprise[second]), first, second))
    total = len(pairs)
    print(
        f"\nPAIRS: {total} pairs of words of one page with the same stem of an item, the same place class and third of"
        " the line, both or neither in a first line, the same unit before and after, and a different adjustment;"
        f" the {PAIRS_SHOWN} with the most bits after everything, one per stem"
    )
    seen: set = set()
    for bits, first, second in sorted(pairs, reverse=True):
        stem = corpus.tokens[first].stem
        if stem in seen:
            continue
        seen.add(stem)
        print(f"  stem {' '.join(stem)}, {bits:.2f} bits for the two after everything")
        for at in (first, second):
            token = corpus.tokens[at]
            words = [f"[{other.written}]" if other is token else other.written for other in lines[token.line]]
            print(f"    {token.locus:10s} {' '.join(words)}")
            print(
                f"      written {'/'.join(token.parts)}; with the earlier ciphertext: {guess_cell(found, edit.AFTER_ALL, at)}"
            )
        if len(seen) == PAIRS_SHOWN:
            return


def show_babble(corpus: edit.Corpus) -> None:
    """Table 4: the pairs, how often the two words agree against two draws from the adjustments of their stem."""
    mask = edit.babble_mask(corpus)
    of_stem: dict[edit.Units, collections.Counter] = collections.defaultdict(collections.Counter)
    for token in corpus.tokens:
        of_stem[token.stem][token.parts] += 1

    pairs = [(corpus.tokens[at - 1], corpus.tokens[at]) for at in np.flatnonzero(mask)]
    print(f"\nBABBLE: {len(pairs)} pairs of consecutive words with the same stem in B")
    print("  the two words agree: seen, and expected if the second took its adjustment from all words of its stem")
    for c, name in (*enumerate(corpus.components), (None, "whole adjustment")):
        seen = sum(
            first.parts == second.parts if c is None else first.parts[c] == second.parts[c] for first, second in pairs
        )
        expected = 0.0
        for first, _ in pairs:
            counts = of_stem[first.stem]
            same = sum(
                n for parts, n in counts.items() if (parts == first.parts if c is None else parts[c] == first.parts[c])
            )
            expected += same / sum(counts.values())
        print(f"    {name:18s} {seen / len(pairs):.3f} seen, {expected / len(pairs):.3f} expected")

    print(f"  the first {BABBLE_SHOWN} that differ")
    shown = 0
    for first, second in pairs:
        differs = [name for c, name in enumerate(corpus.components) if first.parts[c] != second.parts[c]]
        if not differs or shown == BABBLE_SHOWN:
            continue
        shown += 1
        print(
            f"  {second.locus:10s} {first.written:12s} {'/'.join(first.parts):12s} | {second.written:12s}"
            f" {'/'.join(second.parts):12s} differs in {', '.join(differs)}"
        )


if __name__ == "__main__":
    main()
