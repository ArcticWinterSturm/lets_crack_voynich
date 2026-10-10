"""
The 'long form of seven words' (places 1 to 3 and 6 to 7 alike, 4 to 5 free) and 'the leaf then writes the
table's first entry', against pairs of lines that are NOT two writings of one thing.

The first run measured the two lines beyond the third word on whole words (rank 168 of 513). The proposal adds
the cut: starts off, one spelling. So the same count on rests at level L2 (the reader's own spelling).

1 RANK     f66r.50 against every other first line of a paragraph with nine words or more (513): mean likeness
           of the rests at places 4 to 9; the rank of f86v5.7. The same for places 6 and 7 alone.
2 PATTERN  what the proposal reads in the pair: two places among 4 to 9 with likeness at least 0.5, one of
           them at least 0.75 (the pair has 0.50 at place 6 and 0.75 at place 7). Counted three ways: any two
           places (ANY), two neighbouring places (NEXT), exactly places 6 and 7 (SIX-SEVEN).
           a  f66r.50 against each of the 513 lines
           b  f86v5.7 against each of the other first lines
           c  every pair of the 514 first lines (control: pairs that are not two writings)
           d  every pair of lines of the book (any line of text, nine words or more) whose first three rests
              are equal at L2, the two paragraph lines left out (control: same opening, not held to be one text)
3 WORD 7   the rest of place 7 in f86v5.7 against its own place 3; first lines in which a rest of places 4 to
           9 is like the rest of place 3 (at least 0.75): how usual a second word of the same build is.
           And: first lines with a word like the wheel's fourth word shes (rest ches) in places 4 to 9.
4 ENTRY    'cholpchd okedals' as the entry [o d] > o.ke: words that end in d, by hand, on f66r, at the end of a
           line; pairs 'word ending in d, then start o and rest beginning k or t and e' in the book; of the
           words o.ke, how many follow a word ending in d. And the dealt control: the mark groups of ring 3
           (and of both rings) dealt anew among the gaps: how often the group before okeeod ends in d.
5 PAIRS    every neighbouring pair of f66r.50 read as an entry 'end > start.first glyph of rest': is there a
           group on rings 1 and 3 whose last mark is that end and whose word has that start and first glyph?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > b_tail_run.txt
"""

from __future__ import annotations

import re
import base
import itertools
from collections import Counter
from collections import defaultdict

LEVEL = "L2"
CACHE: dict[tuple[str, str], float] = {}


def main() -> None:
    lines, meta = base.read()
    text = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and not locus.startswith("f57v.")}
    first = {locus: words for locus, words in text.items() if meta[locus]["opens"] and len(words) >= 3}
    nine = {locus: base.rests(words, LEVEL) for locus, words in first.items() if len(words) >= 9}
    print(f"paragraph openings of three words or more: {len(first)}; of nine words or more: {len(nine)}")
    leaf, other = nine["f66r.50"], nine["f86v5.7"]

    print("\n1 RANK of f86v5.7 among first lines, likeness of rests to f66r.50")
    for name, places in (("places 4 to 9", range(3, 9)), ("places 6 and 7", (5, 6)), ("places 1 to 3", range(0, 3))):
        scores = sorted(((sum(like(leaf[at], rests[at]) for at in places) / len(places), locus) for locus, rests in nine.items() if locus != "f66r.50"), reverse=True)
        mine = next(score for score, locus in scores if locus == "f86v5.7")
        rank = 1 + sum(score > mine for score, _ in scores)
        tied = sum(score >= mine for score, _ in scores)
        print(f"   {name}: f86v5.7 {mine:.3f}; rank {rank} of {len(scores)} (as high or higher: {tied}); best five: " + ", ".join(f"{locus} {score:.3f}" for score, locus in scores[:5]))

    print("\n2 PATTERN: two places among 4 to 9 alike (0.5 and 0.75)")
    print(f"   the pair itself: {shown(leaf, other)} -> {pattern(leaf, other)}")
    for label, base_line, name in (("a  f66r.50 against the others", leaf, "f66r.50"), ("b  f86v5.7 against the others", other, "f86v5.7")):
        found = Counter()
        hits = []
        for locus, rests in nine.items():
            if locus == name:
                continue
            got = pattern(base_line, rests)
            for key, value in got.items():
                found[key] += value
            if got["NEXT"]:
                hits.append(locus)
        total = len(nine) - 1
        print(f"   {label} ({total} lines): ANY {found['ANY']} = {found['ANY'] / total:.1%}; NEXT {found['NEXT']} = {found['NEXT'] / total:.1%}; SIX-SEVEN {found['SIX-SEVEN']} = {found['SIX-SEVEN'] / total:.1%}")
        print(f"      lines with NEXT: {', '.join(hits[:40])}")
    found, pairs = Counter(), 0
    for one, two in itertools.combinations(nine.values(), 2):
        pairs += 1
        for key, value in pattern(one, two).items():
            found[key] += value
    print(f"   c  every pair of first lines ({pairs} pairs): ANY {found['ANY'] / pairs:.1%}; NEXT {found['NEXT'] / pairs:.1%}; SIX-SEVEN {found['SIX-SEVEN'] / pairs:.2%}")
    long_lines = {locus: base.rests(words, LEVEL, True) for locus, words in text.items() if len(words) >= 9}
    by_opening = defaultdict(list)
    for locus, rests in long_lines.items():
        by_opening[tuple(rests[:3])].append(locus)
    twins = [(a, b) for loci in by_opening.values() for a, b in itertools.combinations(loci, 2) if {a, b} != {"f66r.50", "f86v5.7"}]
    found = Counter()
    for a, b in twins:
        for key, value in pattern(long_lines[a], long_lines[b]).items():
            found[key] += value
    groups = sum(len(loci) > 1 for loci in by_opening.values())
    print(f"   d  lines of text of nine words or more: {len(long_lines)}; three-rest openings held by two or more of them: {groups}; pairs: {len(twins)}")
    if twins:
        print(f"      of these pairs: ANY {found['ANY']} = {found['ANY'] / len(twins):.1%}; NEXT {found['NEXT']} = {found['NEXT'] / len(twins):.1%}; SIX-SEVEN {found['SIX-SEVEN']} = {found['SIX-SEVEN'] / len(twins):.1%}")
        tails = sorted(sum(like(long_lines[a][at], long_lines[b][at]) for at in range(3, 9)) / 6 for a, b in twins)
        mine = sum(like(leaf[at], other[at]) for at in range(3, 9)) / 6
        print(f"      mean likeness of places 4 to 9 over these pairs: median {tails[len(tails) // 2]:.3f}; the two paragraph lines {mine:.3f}; pairs as high or higher: {sum(value >= mine for value in tails)} of {len(tails)}")
        commonest = sorted(by_opening.items(), key=lambda item: -len(item[1]))[:8]
        print("      commonest shared openings: " + "; ".join(f"{' '.join(gram)} x{len(loci)}" for gram, loci in commonest))

    print("\n3 WORD 7")
    print(f"   f86v5.7: rest of place 3 '{other[2]}', rest of place 7 '{other[6]}': {'equal' if other[2] == other[6] else 'not equal'}; f66r.50: place 3 '{leaf[2]}', place 7 '{leaf[6]}', likeness {like(leaf[2], leaf[6]):.2f}")
    again = sum(any(like(rests[2], rests[at]) >= 0.75 for at in range(3, 9)) for rests in nine.values())
    print(f"   first lines in which a rest of places 4 to 9 is like the rest of place 3 (0.75 or more): {again} of {len(nine)} = {again / len(nine):.1%}")
    p_third = [rests for rests in nine.values() if rests[2].startswith("p")]
    again_p = sum(any(rest.startswith("p") for rest in rests[3:9]) for rests in p_third)
    print(f"   first lines whose third rest begins with p: {len(p_third)}; of them with another rest beginning with p in places 4 to 9: {again_p} = {again_p / len(p_third):.0%}")
    p_any = sum(any(rest.startswith("p") for rest in rests[3:9]) for rests in nine.values())
    print(f"   all first lines with a rest beginning with p in places 4 to 9: {p_any} of {len(nine)} = {p_any / len(nine):.0%}")
    all_first = [rest for rests in nine.values() for rest in rests[3:9]]
    inside = [base.bare(word, LEVEL) for locus, words in text.items() if not meta[locus]["opens"] for word in words[1:]]
    print(f"   share of rests beginning with p: places 4 to 9 of first lines {sum(rest.startswith('p') for rest in all_first) / len(all_first):.1%}; other lines {sum(rest.startswith('p') for rest in inside) / len(inside):.1%}")
    wheel4 = base.bare("shes", LEVEL)
    for floor in (0.75, 0.5):
        near = sum(any(like(wheel4, rest) >= floor for rest in rests[3:9]) for rests in nine.values())
        print(f"   first lines with a rest like the wheel's fourth word ({wheel4}) at {floor} or more in places 4 to 9: {near} of {len(nine)} = {near / len(nine):.1%}")
        exact7 = sum(like(wheel4, rests[6]) >= floor for rests in nine.values())
        print(f"      at place 7 exactly: {exact7} of {len(nine)} = {exact7 / len(nine):.1%}")

    print("\n4 ENTRY: a word ending in d, then o.ke")
    words_all = [(locus, at, word) for locus, words in text.items() for at, word in enumerate(words)]
    for label, keep in (("all text", lambda locus: True), ("hand 1", lambda locus: meta[locus]["hand"] == "1"), ("hand 2", lambda locus: meta[locus]["hand"] == "2"), ("hand 3", lambda locus: meta[locus]["hand"] == "3"), ("hand 5", lambda locus: meta[locus]["hand"] == "5"), ("f66r", lambda locus: locus.startswith("f66r.")), ("first lines of paragraphs", lambda locus: meta[locus]["opens"])):
        here = [(locus, at, word) for locus, at, word in words_all if keep(locus) and len(word) > 1]
        ends = sum(word.endswith("d") for _, _, word in here)
        last = [(locus, word) for locus, at, word in here if at == len(text[locus]) - 1]
        print(f"   {label}: words ending in d {ends} of {len(here)} = {ends / len(here):.2%}; of last words of lines {sum(word.endswith('d') for _, word in last)} of {len(last)} = {sum(word.endswith('d') for _, word in last) / max(len(last), 1):.2%}")
    oke = [(locus, at) for locus, at, word in words_all if at > 0 and is_oke(word)]
    after_d = [(locus, " ".join(text[locus][at - 1 : at + 1])) for locus, at in oke if text[locus][at - 1].endswith("d") and len(text[locus][at - 1]) > 1]
    print(f"   words 'o + k or t + e ...' that follow a word: {len(oke)}; of them after a word ending in d: {len(after_d)} = {len(after_d) / len(oke):.2%}: " + "; ".join(f"{locus} {pair}" for locus, pair in after_d))
    d_words = [(locus, at) for locus, at, word in words_all if word.endswith("d") and len(word) > 1 and at + 1 < len(text[locus])]
    next_oke = sum(is_oke(text[locus][at + 1]) for locus, at in d_words)
    print(f"   words ending in d that have a word after them: {len(d_words)}; the next word is o.ke in {next_oke} = {next_oke / len(d_words):.1%}; share of o.ke among all words that follow a word: {len(oke) / sum(len(words) - 1 for words in text.values()):.1%}")
    leaf_lines = {locus: words for locus, words in text.items() if locus.startswith("f66r.")}
    print("   words ending in d on f66r: " + "; ".join(f"{locus} {word} (word {at + 1} of {len(words)})" for locus, words in leaf_lines.items() for at, word in enumerate(words) if word.endswith("d") and len(word) > 1))
    for label, rings in (("ring 3", (base.RING3,)), ("rings 3 and 1", (base.RING3, base.RING1))):
        lasts = []
        for written in rings:
            group = []
            for token, is_mark in base.items(written) + [("", False)]:
                if is_mark:
                    group.append(token)
                elif group:
                    lasts.append(group[-1])
                    group = []
        print(f"   {label}: last marks of the groups {' '.join(lasts)}; groups that end in d: {sum(mark.endswith('d') for mark in lasts)} of {len(lasts)} = {sum(mark.endswith('d') for mark in lasts) / len(lasts):.0%} (the chance that a group dealt anew before okeeod ends in d)")

    print("\n5 PAIRS of f66r.50 read as entries of the rings")
    entries = defaultdict(list)
    for written in (base.RING3, base.RING1):
        tokens = base.items(written)
        for place, (token, is_mark) in enumerate(tokens):
            if is_mark and place + 1 < len(tokens) and not tokens[place + 1][1]:
                word = tokens[place + 1][0]
                start, first = base.shape(base.merged_glyphs(word))
                entries[base.merged_glyphs(token)[-1], start, first].append(f"[{token}] {word}")
    words = base.letter_off(lines["f66r.50"])
    for name, row in (("f66r.50", words), ("f86v5.7", base.letter_off(lines["f86v5.7"]))):
        hits = 0
        for before, word in zip(row, row[1:]):
            start, first = base.shape(base.merged_glyphs(word))
            end = base.merged_glyphs(before)[-1]
            found = entries.get((end, start, first), [])
            hits += bool(found)
            print(f"   {name}: {before} > {word}: end {end}, start {start}, first {first}: " + (", ".join(found) if found else "no group"))
        print(f"   {name}: {hits} of {len(row) - 1} neighbouring pairs are an entry of the rings")


def like(a: str, b: str) -> float:
    key = (a, b) if a <= b else (b, a)
    if key not in CACHE:
        CACHE[key] = base.likeness(a, b)
    return CACHE[key]


def pattern(one: list[str], two: list[str]) -> dict[str, bool]:
    values = [like(one[at], two[at]) for at in range(3, 9)]
    strong = [value >= 0.75 for value in values]
    fair = [value >= 0.5 for value in values]
    any_two = sum(fair) >= 2 and any(strong)
    nxt = any(fair[at] and fair[at + 1] and (strong[at] or strong[at + 1]) for at in range(5))
    return {"ANY": any_two, "NEXT": nxt, "SIX-SEVEN": fair[2] and strong[3]}


def shown(one: list[str], two: list[str]) -> str:
    return "  ".join(f"{at + 1}:{one[at]}~{two[at]} {like(one[at], two[at]):.2f}" for at in range(3, 9))


def is_oke(word: str) -> bool:
    return re.match(r"^o[kt]e", word) is not None


if __name__ == "__main__":
    main()
