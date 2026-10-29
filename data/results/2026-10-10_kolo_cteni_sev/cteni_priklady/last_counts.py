"""
Two last counts for the table reading.

1 The sign before a line of f66r read as the table reads a mark (the end of what stands): the first word of
  the line has the commonest start of the text after that end. As the project counted it (8 of 21) and with
  the tall sign before d, ch, sh, o at the head of the five paragraphs (lines 50, 57, 63, 67, 70) taken off
  first. And sign by sign: what the rings show after that mark, what the leaf has after that sign.
2 Are the words of the rings that the book writes nowhere else two words written as one? Every cut of the
  word in two: both halves words that the book writes COMMON times or more (as written, all loci but f57v).
  For the words right after a group, right before a group, the other ring words; against words of hand 1 that
  the book writes once, of the same lengths (2000 draws).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > last_counts_run.txt
"""

from __future__ import annotations

import re
import corpus
import common
import random
from collections import Counter

SEED = 20261010
COMMON = 5
LEAF = "y pdaiin|o sair|s ykshedy|sh shdy|y qokeeody|d ykeeody|o dsheol|f tocpheey|169 dsholdaiir|x qocheky|air shor|d qokchey|sh ol|y pchof|f dalcheeeky|f dor|y shor|d psheody|s sair|f tosheo|c todeeey|172 saiir|x sshedy|o ysheeod|195 ydaiin|l tcheo|r daiin|t qokey|o dor|x sheol|p daiin|d lchey"
HEADS = {"pdaiin", "tocpheey", "pchof", "psheody", "todeeey"}


def main() -> None:
    starts = common.seam_table("123")
    print("1 the sign before a line of f66r as an end")
    for label, strip in (("as written", False), ("paragraph letter taken off", True)):
        fits = judged = 0
        shown = []
        for row in LEAF.split("|"):
            sign, word = row.split()
            if strip and word in HEADS:
                word = word[1:]
            end = "n" if sign == "air" else common.glyphs(sign)[-1]
            verdict = common.told(starts, end, word)[4]
            if verdict is not None:
                judged += 1
                fits += verdict
            shown.append(f"{sign}>{word}{'+' if verdict else '?' if verdict is None else '-'}")
        print(f"   {label}: {fits} of {judged}: " + " ".join(shown))
    after: dict[str, list[str]] = {}
    for written in (common.RING3, common.RING1):
        for marks, words in common.entries(written):
            if marks and words:
                start, rest = common.cut(words[0])
                after.setdefault(common.glyphs(marks[-1], False)[-1], []).append(f"{start or '·'}+{rest}")
    leaf: dict[str, list[str]] = {}
    for row in LEAF.split("|"):
        sign, word = row.split()
        if word in HEADS:
            word = word[1:]
        start, rest = common.cut(word)
        leaf.setdefault("172" if sign == "195" else sign, []).append(f"{start or '·'}+{rest}")
    print("   sign by sign: rings after that last mark | leaf after that sign")
    for sign in sorted(set(after) | set(leaf)):
        print(f"      {sign:4} rings: {', '.join(after.get(sign, ['-'])):40} leaf: {', '.join(leaf.get(sign, ['-']))}")

    print("\n2 ring words the book writes nowhere else: can they be cut into two words of the book?")
    counts = Counter()
    hand1 = []
    for token in corpus.tokens():
        if token.noise != "-" or " " in token.written:
            continue
        if token.page != "f57v":
            counts[token.written] += 1
        if token.kind == "P" and token.hand == "1":
            hand1.append(token.written)
    once = [word for word in set(hand1) if counts[word] == 1 and len(common.glyphs(word, False)) >= 4]
    parts = {"right after a group": [], "right before a group": [], "elsewhere on the rings": []}
    for written in (common.RING3, common.RING1):
        found = common.items(written)
        for place, (item, is_mark) in enumerate(found):
            if is_mark:
                continue
            if found[place - 1][1]:
                parts["right after a group"].append(item)
            elif found[(place + 1) % len(found)][1]:
                parts["right before a group"].append(item)
            else:
                parts["elsewhere on the rings"].append(item)
    rng = random.Random(SEED)
    for label, words in parts.items():
        rare = [word for word in words if counts[word] == 0]
        cuts = {word: two(word, counts) for word in rare}
        hit = sum(bool(found) for found in cuts.values())
        print(f"   {label}: {len(rare)} words written nowhere else; {hit} can be cut: " + "; ".join(f"{word} = {' | '.join(found) if found else 'no cut'}" for word, found in cuts.items()))
        if not rare:
            continue
        lengths = [len(common.glyphs(word, False)) for word in rare]
        dealt = []
        for _ in range(2000):
            drawn = [rng.choice([word for word in once if len(common.glyphs(word, False)) == min(max(length, 4), 9)] or once) for length in lengths]
            dealt.append(sum(bool(two(word, counts, own=True)) for word in drawn))
        print(f"      words of hand 1 written once, same lengths: {sum(dealt) / 2000:.1f} of {len(rare)} can be cut on average; as many as here in {sum(value >= hit for value in dealt) / 2000:.1%}; as few in {sum(value <= hit for value in dealt) / 2000:.1%}")


def two(word: str, counts: Counter, own: bool = False) -> list[str]:
    glyphs = common.glyphs(word, False)
    found = []
    for at in range(1, len(glyphs)):
        one, other = "".join(glyphs[:at]), "".join(glyphs[at:])
        if len(glyphs[:at]) >= 2 and len(glyphs[at:]) >= 2 and counts[one] >= COMMON and counts[other] >= COMMON:
            found.append(f"{one}+{other}")
    return found


if __name__ == "__main__":
    main()
