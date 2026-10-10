"""
What form do the words of the rings have that do NOT stand right after a mark group?

Three readings of a word W that follows a word V inside an entry opened by the mark group G:
  chain   W has the start the text gives after the last glyph of V (running text)
  list    W has the start the text gives after the last mark of G (a second example for the same end)
  alone   W has the start the text gives to the FIRST WORD OF A LINE before that first glyph of the rest
          (nothing stands before it: the word stands alone)
Each is counted as 'the written start is the commonest one of the text in that place', places with fewer than
FLOOR cases left out. The table for 'alone' is counted on the first words of lines as written (the extra sign
of the line start kept), paragraph text of hands 1, 2 and 3, first lines of paragraphs left out; free forms
merged as in the seam table (t as k, f as p, sh as ch).

Controls from the book, same count: words inside lines of hand 1 (they should fit 'chain' and not 'alone'),
first words of lines (they fit 'alone' by construction, shown as the ceiling), the words of ring texts and
labels of other pages (loci C, R, L).
Unseen parts: ring 4, the word column of f66r, the inscriptions of the centre.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > standing_form_run.txt
"""

from __future__ import annotations

import corpus
import common
import random
from collections import Counter

SEED = 20261010


def main() -> None:
    starts = common.seam_table("123")
    alone = line_first_table("123")
    print("the start of the first word of a line, by the first glyph of the rest (hands 1, 2, 3; not first lines of paragraphs)")
    for first, found in sorted(alone.items(), key=lambda item: -sum(item[1].values())):
        total = sum(found.values())
        if total >= 20:
            print(f"   before {first:4} ({total:4}): " + ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(4)))
    print("\nthe same inside lines, after any end, for comparison")
    inside = Counter()
    by_first: dict[str, Counter] = {}
    for (end, first), found in starts.items():
        by_first.setdefault(first, Counter()).update(found)
    for first, found in sorted(by_first.items(), key=lambda item: -sum(item[1].values())):
        total = sum(found.values())
        if total >= 100:
            print(f"   before {first:4} ({total:5}): " + ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(4)))

    print("\n== words of the rings that follow a word, three readings")
    for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1), ("ring 4", common.RING4)):
        tally = {"chain": [0, 0], "list": [0, 0], "alone": [0, 0]}
        shown = []
        for marks, words in common.entries(written):
            end = common.glyphs(marks[-1])[-1] if marks else None
            for place, word in enumerate(words):
                if place == 0 and marks:
                    continue
                if place == 0:
                    continue
                verdicts = {}
                verdicts["chain"] = common.told(starts, common.glyphs(words[place - 1])[-1], word)[4]
                verdicts["list"] = common.told(starts, end, word)[4] if end else None
                verdicts["alone"] = top(alone, word)
                for reading, fits in verdicts.items():
                    if fits is not None:
                        tally[reading][0] += fits
                        tally[reading][1] += 1
                shown.append(f"{word}[{''.join('+' if verdicts[r] else '?' if verdicts[r] is None else '-' for r in ('chain', 'list', 'alone'))}]")
        print(f"   {name}: " + "  ".join(f"{reading} {fits} of {judged}" for reading, (fits, judged) in tally.items()))
        print("      (chain, list, alone) " + " ".join(shown))

    print("\n== words right after a mark group: do they carry the form of a word that stands alone?")
    for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1), ("ring 4", common.RING4)):
        judged = [(word, top(alone, word)) for marks, words in common.entries(written) if marks and words for word in words[:1]]
        judged = [(word, fits) for word, fits in judged if fits is not None]
        print(f"   {name}: alone {sum(fits for _, fits in judged)} of {len(judged)}: " + " ".join(f"{word}[{'+' if fits else '-'}]" for word, fits in judged))

    print("\n== unseen lists of single words: the form of a word that stands alone")
    for name, words in (("word column of f66r", common.COLUMN_WORDS), ("centre of f57v", common.CENTRE), ("ring 4 words", "aiin dar teodar otodal sheky oteeody".split()), ("dairal", ["dairal"])):
        judged = [(word, top(alone, word)) for word in words]
        judged = [(word, fits) for word, fits in judged if fits is not None]
        print(f"   {name}: alone {sum(fits for _, fits in judged)} of {len(judged)}: " + " ".join(f"{word}[{'+' if fits else '-'}]" for word, fits in judged))

    print("\n== controls from the book (the same two counts)")
    rng = random.Random(SEED)
    for hands in ("1", "23"):
        text = corpus.paragraphs(("noise",), hands=hands)
        chain = [0, 0]
        stand = [0, 0]
        first_words = [0, 0]
        for paragraph in text:
            for line in paragraph[1:]:
                merged = [common.glyphs("".join(word)) for word in line]
                if merged and len(merged[0]) > 1:
                    fits = top(alone, "".join(merged[0]))
                    if fits is not None:
                        first_words[0] += fits
                        first_words[1] += 1
                for before, word in zip(merged, merged[1:]):
                    if len(before) < 2 or len(word) < 2:
                        continue
                    fits = common.told(starts, before[-1], "".join(word))[4]
                    if fits is not None:
                        chain[0] += fits
                        chain[1] += 1
                    fits = top(alone, "".join(word))
                    if fits is not None:
                        stand[0] += fits
                        stand[1] += 1
        print(f"   hand {hands}, words inside lines (as written): chain {chain[0]} of {chain[1]} = {chain[0] / chain[1]:.0%}; alone {stand[0]} of {stand[1]} = {stand[0] / stand[1]:.0%}")
        print(f"   hand {hands}, first words of lines: alone {first_words[0]} of {first_words[1]} = {first_words[0] / first_words[1]:.0%}")
    for kind, label in (("C", "ring texts (C)"), ("R", "ray texts (R)"), ("L", "labels (L)")):
        lines = corpus.lines(("noise",), kind=kind)
        chain = [0, 0]
        stand = [0, 0]
        opening = [0, 0]
        for line in lines:
            merged = [common.glyphs("".join(word)) for word in line]
            if merged and len(merged[0]) > 1:
                fits = top(alone, "".join(merged[0]))
                if fits is not None:
                    opening[0] += fits
                    opening[1] += 1
            for before, word in zip(merged, merged[1:]):
                if len(before) < 2 or len(word) < 2:
                    continue
                fits = common.told(starts, before[-1], "".join(word))[4]
                if fits is not None:
                    chain[0] += fits
                    chain[1] += 1
                fits = top(alone, "".join(word))
                if fits is not None:
                    stand[0] += fits
                    stand[1] += 1
        print(f"   {label}: words after a word: chain {chain[0]} of {chain[1]} = {chain[0] / max(chain[1], 1):.0%}; alone {stand[0]} of {stand[1]} = {stand[0] / max(stand[1], 1):.0%}; first words: alone {opening[0]} of {opening[1]} = {opening[0] / max(opening[1], 1):.0%}")


def line_first_table(hands: str) -> dict[str, Counter]:
    found: dict[str, Counter] = {}
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for line in paragraph[1:]:
            token = line[0]
            if token.noise != "-":
                continue
            word = common.glyphs(token.written.split()[0] if token.written.split() else token.written)
            if len(word) < 2:
                continue
            start, first = common.shape(word)
            found.setdefault(first, Counter())[start] += 1
    return found


def top(table: dict[str, Counter], word: str) -> bool | None:
    start, first = common.shape(common.glyphs(word))
    found = table.get(first, Counter())
    total = sum(found.values())
    if total < common.FLOOR:
        return None
    return found[start] == found.most_common(1)[0][1]


if __name__ == "__main__":
    main()
