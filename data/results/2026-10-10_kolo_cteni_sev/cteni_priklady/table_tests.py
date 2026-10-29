"""
The rings of f57v read as a table of examples: what the table covers, in what order, and which words it uses.

1 ENDS   The last mark of every group as an end: which ends of the text the table has and which it leaves out,
         next to how often each end closes a word in the text (hand 1, hands 2 and 3). The same for the single
         signs of ring 4 and for the sign column of f66r.
2 ORDER  The ends in the order of the table against (a) their place in the row of seventeen and (b) how common
         they are as ends in the text: rank correlation, and how often the same marks in shuffled order give as
         much (5000 shuffles).
3 WORDS  How common in the book (all loci but f57v, words as written) the word right after a group is, the
         later words of an entry are, the words of the header are; against draws of as many words from hand 1.
4 WALK   Does the set of words walk through the pieces of a word? Among the different words of a list: pairs
         one glyph apart (one glyph put in, left out or changed), and rests (word without its start) that stand
         with two or more different starts. Against draws of as many word tokens from hand 1 inside lines, from
         first words of lines, from ring texts (C) and from labels (L): 3000 draws each.
         Unseen lists: the word column of f66r, the centre of f57v, and every ring text of the book taken as a
         list (its place among the others is printed for f67v1 and f68v1).

Glyphs as written (k and t, f and p, sh and ch apart) in 3 and 4; merged for 1 and 2 as in the seam table.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > table_tests_run.txt
"""

from __future__ import annotations

import corpus
import common
import random
import statistics
from collections import Counter

SEED = 20261010
SHUFFLES = 5000
DRAWS = 3000


def main() -> None:
    rng = random.Random(SEED)
    ends_and_order(rng)
    how_common(rng)
    walk(rng)


def ends_and_order(rng: random.Random) -> None:
    text_ends = {}
    for hands in ("1", "23"):
        counts = Counter()
        for paragraph in corpus.paragraphs(("noise", "letters", "bucket", "merged"), hands=hands):
            for line in paragraph:
                for word in line[:-1]:
                    if len(word) > 1:
                        counts[word[-1]] += 1
        text_ends[hands] = counts
    print("1 ENDS: how often each glyph closes a word that has a word after it (bucket form), per cent")
    for hands, counts in text_ends.items():
        total = sum(counts.values())
        print(f"   hand(s) {hands}: " + ", ".join(f"{glyph} {times / total:.1%}" for glyph, times in counts.most_common(10)))
    for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1)):
        groups = [marks for marks, _ in common.entries(written) if marks]
        last = [common.glyphs(marks[-1])[-1] for marks in groups]
        first = [common.glyphs(marks[0])[0] for marks in groups if len(marks) > 1 or len(common.glyphs(marks[0])) > 1]
        print(f"   {name}: groups {' | '.join(' '.join(marks) for marks in groups)}")
        print(f"      last marks (the ends): {' '.join(last)}   -> {dict(Counter(last).most_common())}")
        print(f"      first marks of groups of two or more: {' '.join(first)}")
    singles4 = [common.glyphs(item)[-1] for item, is_mark in common.items(common.RING4) if is_mark] + ["n"]
    print(f"   ring 4 single signs (aiin counted as the end n): {dict(Counter(singles4).most_common())}")
    column = [common.glyphs(sign)[-1] for sign in common.COLUMN_SIGNS]
    print(f"   sign column of f66r: {dict(Counter(column).most_common())}")
    real = set("ynrlosdm")
    for name, signs in (("last marks, rings 1 and 3", [common.glyphs(marks[-1])[-1] for written in (common.RING3, common.RING1) for marks, _ in common.entries(written) if marks]), ("all marks, rings 1 and 3", [common.glyphs(mark)[-1] for written in (common.RING3, common.RING1) for marks, _ in common.entries(written) for mark in marks]), ("ring 4 singles", singles4), ("f66r column", column)):
        kept = [sign for sign in signs if sign in real]
        print(f"   {name}: {len(kept)} of {len(signs)} are glyphs that close words in the text; of the eight ends y n r l o s d m it has {''.join(sorted(set(kept), key='ynrlosdm'.index))}, lacks {''.join(end for end in 'ynrlosdm' if end not in kept)}")

    print("\n2 ORDER of the ends in the table")
    row_place = {sign: place for place, sign in enumerate(common.ROW, 1)}
    row_place["p"] = row_place["f"]
    row_place["t"] = 11
    for hands, counts in text_ends.items():
        common_rank = {glyph: rank for rank, (glyph, _) in enumerate(counts.most_common(), 1)}
        for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1), ("ring 3 then ring 1", common.RING3 + " " + common.RING1)):
            last = [common.glyphs(marks[-1])[-1] for marks, _ in common.entries(written) if marks]
            for label, key in (("place in the row", row_place), (f"rank as an end, hand(s) {hands}", common_rank)):
                if label == "place in the row" and hands != "1":
                    continue
                kept = [key[sign] for sign in last if sign in key]
                if len(kept) < 5:
                    continue
                value = spearman(list(range(len(kept))), kept)
                dealt = []
                for _ in range(SHUFFLES):
                    mixed = rng.sample(kept, len(kept))
                    dealt.append(spearman(list(range(len(mixed))), mixed))
                print(f"   {name}, order against {label}: {len(kept)} ends, rho {value:+.2f}; shuffled |rho| as large in {sum(abs(x) >= abs(value) for x in dealt) / SHUFFLES:.1%}")


def how_common(rng: random.Random) -> None:
    counts = Counter()
    hand1 = []
    for token in corpus.tokens():
        if token.noise != "-" or " " in token.written:
            continue
        if token.page != "f57v":
            counts[token.written] += 1
        if token.kind == "P" and token.hand == "1" and len(token.written) > 1:
            hand1.append(token.written)
    print("\n3 WORDS: times in the book outside f57v")
    parts = {"right after a group": [], "later in an entry": [], "header of ring 3": []}
    for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1)):
        for marks, words in common.entries(written):
            if not marks:
                parts["header of ring 3"] += words
                continue
            parts["right after a group"] += words[:1]
            parts["later in an entry"] += words[1:]
    for label, words in parts.items():
        values = [counts[word] for word in words]
        print(f"   {label:22} ({len(words):2}): median {statistics.median(values):5.1f}, nowhere else {sum(value == 0 for value in values):2}, at most five times {sum(value <= 5 for value in values):2}: " + " ".join(f"{word} {counts[word]}" for word in words))
    for label, size in (("right after a group", len(parts["right after a group"])), ("later in an entry", len(parts["later in an entry"]))):
        medians, rare = [], []
        for _ in range(DRAWS):
            drawn = [counts[word] - 1 for word in rng.sample(hand1, size)]
            medians.append(statistics.median(drawn))
            rare.append(sum(value == 0 for value in drawn))
        medians.sort()
        real_median = statistics.median([counts[word] for word in parts[label]])
        real_rare = sum(counts[word] == 0 for word in parts[label])
        print(f"   draws of {size} words of hand 1 (the word itself not counted): median of medians {medians[len(medians) // 2]:.0f}; a median as low as {real_median:.1f} in {sum(m <= real_median for m in medians) / DRAWS:.1%}; as many words found nowhere else ({real_rare}) in {sum(r >= real_rare for r in rare) / DRAWS:.1%}")


def walk(rng: random.Random) -> None:
    print("\n4 WALK: pairs of different words one glyph apart, and rests that stand with two or more starts")
    references = {}
    inner, first = [], []
    for paragraph in corpus.paragraph_tokens(hands="1"):
        for number, line in enumerate(paragraph):
            for place, token in enumerate(line):
                if token.noise != "-" or " " in token.written or len(token.written) < 2:
                    continue
                (first if place == 0 else inner).append(token.written)
    references["hand 1, inside a line"] = inner
    references["hand 1, first in line"] = first
    by_locus: dict[tuple[str, str], list[str]] = {}
    for kind, label in (("C", "ring texts (C)"), ("L", "labels (L)")):
        words = []
        for token in corpus.tokens():
            if token.kind == kind and token.noise == "-" and " " not in token.written and token.page != "f57v" and len(token.written) > 1:
                words.append(token.written)
                if kind == "C":
                    by_locus.setdefault((token.page, token.locus), []).append(token.written)
        references[label] = words
    first_23 = []
    for paragraph in corpus.paragraph_tokens(hands="235"):
        for line in paragraph:
            token = line[0]
            if token.noise == "-" and " " not in token.written and len(token.written) > 1:
                first_23.append(token.written)
    references["hands 2, 3, 5, first in line"] = first_23

    lists = {
        "rings 1 and 3": [word for written in (common.RING3, common.RING1) for word, is_mark in common.items(written) if not is_mark],
        "ring 1": [word for word, is_mark in common.items(common.RING1) if not is_mark],
        "ring 3": [word for word, is_mark in common.items(common.RING3) if not is_mark],
        "ring 1, first quarter": "saly soeos okees soefchees sos okey defo".split(),
        "f66r, word column": common.COLUMN_WORDS,
        "f57v, centre": common.CENTRE,
    }
    for name, words in lists.items():
        near, pairs = one_apart(words)
        shared, rests = glue_sets(words)
        print(f"   {name} ({len(words)} words, {len(set(words))} different): one glyph apart {near}: {' '.join(pairs)}")
        print(f"      rests with two or more starts {shared}: {' '.join(rests)}")
        for reference, pool in references.items():
            nears, shareds = [], []
            for _ in range(DRAWS):
                drawn = rng.sample(pool, len(words))
                nears.append(one_apart(drawn)[0])
                shareds.append(glue_sets(drawn)[0])
            print(f"      draws from {reference:28}: one glyph apart mean {statistics.mean(nears):5.2f}, as many in {sum(n >= near for n in nears) / DRAWS:6.1%}; rests with two starts mean {statistics.mean(shareds):4.2f}, as many in {sum(s >= shared for s in shareds) / DRAWS:6.1%}")

    print("\n   every ring text of the book with 20 words or more taken as a list: pairs one glyph apart for each 1000 pairs of different words")
    rows = []
    for (page, locus), words in by_locus.items():
        if len(words) >= 20:
            kinds = len(set(words))
            rows.append((one_apart(words)[0] * 1000 / (kinds * (kinds - 1) / 2), page, locus, len(words)))
    rows.sort(reverse=True)
    wheel = lists["rings 1 and 3"]
    kinds = len(set(wheel))
    value = one_apart(wheel)[0] * 1000 / (kinds * (kinds - 1) / 2)
    print(f"      f57v rings 1 and 3: {value:.1f}; of {len(rows)} ring texts {sum(row[0] >= value for row in rows)} have as many or more")
    for kept in ("ring 1", "ring 3", "f66r, word column"):
        words = lists[kept]
        kinds = len(set(words))
        print(f"      {kept}: {one_apart(words)[0] * 1000 / (kinds * (kinds - 1) / 2):.1f}")
    for density, page, locus, size in rows[:6]:
        print(f"      {page}.{locus}: {density:.1f} ({size} words)")
    for density, page, locus, size in rows:
        if page in ("f67v1", "f68v1"):
            print(f"      {page}.{locus}: {density:.1f} ({size} words), place {rows.index((density, page, locus, size)) + 1} of {len(rows)}")
    values = [row[0] for row in rows]
    print(f"      median of the ring texts {statistics.median(values):.1f}")


def one_apart(words: list[str]) -> tuple[int, list[str]]:
    kinds = sorted(set(words))
    cut = {word: common.glyphs(word, False) for word in kinds}
    pairs = []
    for place, one in enumerate(kinds):
        for other in kinds[place + 1 :]:
            if near(cut[one], cut[other]):
                pairs.append(f"{one}/{other}")
    return len(pairs), pairs


def near(one: tuple[str, ...], other: tuple[str, ...]) -> bool:
    if abs(len(one) - len(other)) > 1:
        return False
    if len(one) == len(other):
        return sum(a != b for a, b in zip(one, other)) == 1
    short, long = (one, other) if len(one) < len(other) else (other, one)
    return any(long[:place] + long[place + 1 :] == short for place in range(len(long)))


def glue_sets(words: list[str]) -> tuple[int, list[str]]:
    found: dict[str, set[str]] = {}
    for word in set(words):
        start, rest = common.cut(word)
        found.setdefault(rest, set()).add(start or "·")
    kept = [f"{rest}({','.join(sorted(starts))})" for rest, starts in sorted(found.items()) if len(starts) > 1]
    return len(kept), kept


def spearman(one: list[float], other: list[float]) -> float:
    def ranks(values: list[float]) -> list[float]:
        order = sorted(range(len(values)), key=lambda place: values[place])
        out = [0.0] * len(values)
        place = 0
        while place < len(order):
            stop = place
            while stop + 1 < len(order) and values[order[stop + 1]] == values[order[place]]:
                stop += 1
            for at in range(place, stop + 1):
                out[order[at]] = (place + stop) / 2
            place = stop + 1
        return out

    a, b = ranks(one), ranks(other)
    mean_a, mean_b = statistics.mean(a), statistics.mean(b)
    top = sum((x - mean_a) * (y - mean_b) for x, y in zip(a, b))
    bottom = (sum((x - mean_a) ** 2 for x in a) * sum((y - mean_b) ** 2 for y in b)) ** 0.5
    return top / bottom if bottom else 0.0


if __name__ == "__main__":
    main()
