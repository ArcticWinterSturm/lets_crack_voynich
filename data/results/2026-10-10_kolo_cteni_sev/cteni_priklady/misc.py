"""
Small counts for the reading of rings 1 and 3 as a table of examples.

1 How common in the book the words of the word column of f66r are, and the words right before a mark group.
2 Single glyphs standing as words in ring and ray texts of other pages: as an end, does the next word carry
  the commonest start; is the next word without a start.
3 The first glyph of the rest right after a group: how many are the rare ones (o e l r p; f as p) against
  their share in the book (hand 1 inside lines, ring texts).
4 Words ending in s: rings against the book; and how many of them stand right before a group.
5 The start d before k, before ch, before d, before e: how often the book writes it (inside lines, first in
  line), for dkedar, dkals, dshdy, ddal, defo.
6 The start before a at the head of a line by hand, for [v] saly and [v] daiin.
7 Places of the row that serve as the last mark of a group.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > misc_run.txt
"""

from __future__ import annotations

import math
import corpus
import common
import statistics
from collections import Counter


def main() -> None:
    counts = Counter()
    for token in corpus.tokens():
        if token.noise == "-" and " " not in token.written and token.page != "f57v":
            counts[token.written] += 1
    print("1 times in the book outside f57v")
    column = common.COLUMN_WORDS
    print(f"   word column of f66r (the column itself counted once): median {statistics.median([counts[word] - 1 for word in column])}, nowhere else {sum(counts[word] <= 1 for word in column)} of {len(column)}: " + " ".join(f"{word} {counts[word] - 1}" for word in column))
    before = []
    for written in (common.RING3, common.RING1):
        found = common.items(written)
        for place, (item, is_mark) in enumerate(found):
            if is_mark and not found[place - 1][1]:
                before.append(found[place - 1][0])
    print(f"   words right before a group: median {statistics.median([counts[word] for word in before])}, nowhere else {sum(counts[word] == 0 for word in before)} of {len(before)}: " + " ".join(f"{word} {counts[word]}" for word in before))

    print("\n2 single glyphs as words in ring (C) and ray (R) texts of other pages")
    starts = common.seam_table("123")
    for kind in ("C", "R"):
        lines: dict[tuple[str, str], list[tuple[str, ...]]] = {}
        for token in corpus.tokens():
            if token.kind == kind and token.noise == "-" and token.page != "f57v":
                for part in token.written.split():
                    lines.setdefault((token.page, token.locus), []).append(common.glyphs(part))
        fits = judged = bare = seen = 0
        where = Counter()
        for (page, locus), words in lines.items():
            for one, word in zip(words, words[1:]):
                if len(one) == 1 and len(word) > 1:
                    seen += 1
                    where[page] += 1
                    bare += common.shape(word)[0] == "nic"
                    verdict = common.told(starts, one[0], "".join(word))[4]
                    if verdict is not None:
                        judged += 1
                        fits += verdict
        print(f"   {kind}: {seen} single glyphs before a word; as an end {fits} of {judged}; next word without a start {bare} of {seen}; pages: {dict(where.most_common(8))}")

    print("\n3 first glyph of the rest right after a group")
    after = [words[0] for written in (common.RING3, common.RING1) for marks, words in common.entries(written) if marks and words]
    firsts = [common.shape(common.glyphs(word))[1] for word in after]
    rare = set("oelrp")
    hits = sum(first in rare for first in firsts)
    print(f"   {len(after)} words; first glyphs {' '.join(firsts)}; rare ones (o e l r p) {hits}")
    for label, pool in (("hand 1 inside lines", inside("1")), ("hands 2, 3 inside lines", inside("23")), ("ring texts (C)", of_kind("C"))):
        share = sum(common.shape(word)[1] in rare for word in pool) / len(pool)
        print(f"   {label}: share of rare first glyphs {share:.1%}; {hits} or more of {len(after)} by chance {tail(len(after), hits, share):.2%}")

    print("\n4 words ending in s")
    for name, written in (("ring 1", common.RING1), ("ring 3", common.RING3)):
        found = common.items(written)
        words = [item for item, is_mark in found if not is_mark]
        with_s = [word for word in words if word.endswith("s")]
        before_group = [found[place][0] for place in range(len(found)) if not found[place][1] and found[place][0].endswith("s") and found[(place + 1) % len(found)][1]]
        print(f"   {name}: {len(with_s)} of {len(words)} end in s ({' '.join(with_s)}); right before a group: {' '.join(before_group)}")
    wheel_s, wheel_n = 8, 48
    for label, pool in (("hand 1 inside lines", inside("1")), ("ring texts (C)", of_kind("C")), ("labels (L)", of_kind("L"))):
        share = sum(word[-1] == "s" for word in pool) / len(pool)
        print(f"   {label}: {share:.1%} end in s; 8 or more of 48 by chance {tail(wheel_n, wheel_s, share):.3%}; ring 1 alone 6 or more of 30: {tail(30, 6, share):.3%}")
    groups = 21
    print(f"   words before the {groups} groups ending in s: 6; with the share of s among the 48 ring words (8 of 48) 6 or more of 21 by chance {tail(21, 6, 8 / 48):.1%}")

    print("\n5 the start d before a rest beginning with k, ch, d, e, a, y (hands 1, 2, 3)")
    table_inside: dict[str, Counter] = {}
    table_first: dict[str, Counter] = {}
    for paragraph in corpus.paragraph_tokens(hands="123"):
        for line in paragraph:
            for place, token in enumerate(line):
                if token.noise != "-" or " " in token.written:
                    continue
                word = common.glyphs(token.written)
                if len(word) < 2:
                    continue
                start, first = common.shape(word)
                (table_first if place == 0 else table_inside).setdefault(first, Counter())[start] += 1
    for first in ("k", "ch", "d", "e", "a", "y", "o"):
        a, b = table_inside[first], table_first[first]
        print(f"   before {first:2}: inside lines d {a['d']} of {sum(a.values())} = {a['d'] / sum(a.values()):.1%}, s {a['s'] / sum(a.values()):.1%}, y {a['y'] / sum(a.values()):.1%}; first in line d {b['d']} of {sum(b.values())} = {b['d'] / sum(b.values()):.1%}, s {b['s'] / sum(b.values()):.1%}, y {b['y'] / sum(b.values()):.1%}")

    print("\n6 the start before a at the head of a line, by hand (first lines of paragraphs left out)")
    for hands in ("1", "2", "3", "5", "123"):
        found = Counter()
        for paragraph in corpus.paragraph_tokens(hands=hands):
            for line in paragraph[1:]:
                token = line[0]
                if token.noise != "-" or " " in token.written:
                    continue
                word = common.glyphs(token.written)
                if len(word) > 1 and common.shape(word)[1] == "a":
                    found[common.shape(word)[0]] += 1
        total = sum(found.values())
        print(f"   hand {hands}: ({total}) " + ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(4)))

    print("\n7 places of the row among the last marks and among the first marks of groups")
    place = {sign: number for number, sign in enumerate(common.ROW, 1)}
    place["p"] = 9
    for name, pick in (("last", -1), ("first of two or more", 0)):
        signs = []
        for written in (common.RING3, common.RING1):
            for marks, _ in common.entries(written):
                if not marks:
                    continue
                glyphs = [glyph for mark in marks for glyph in common.glyphs(mark, False)]
                if pick == 0 and len(glyphs) < 2:
                    continue
                signs.append(glyphs[pick])
        print(f"   {name}: {' '.join(signs)} -> row places {sorted(set(place[s] for s in signs if s in place))}; not on the row: {sorted(set(s for s in signs if s not in place))}")


def inside(hands: str) -> list[tuple[str, ...]]:
    out = []
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for line in paragraph:
            for place, token in enumerate(line):
                if place and token.noise == "-" and " " not in token.written and len(token.written) > 1:
                    out.append(common.glyphs(token.written))
    return out


def of_kind(kind: str) -> list[tuple[str, ...]]:
    return [common.glyphs(token.written) for token in corpus.tokens() if token.kind == kind and token.noise == "-" and " " not in token.written and token.page != "f57v" and len(token.written) > 1]


def tail(size: int, hits: int, share: float) -> float:
    return sum(math.comb(size, k) * share**k * (1 - share) ** (size - k) for k in range(hits, size + 1))


if __name__ == "__main__":
    main()
