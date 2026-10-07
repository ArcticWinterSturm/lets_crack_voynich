"""
Two short counts round the glyph at the start of a line and of a label (TODO, point 2, from 5 Oct 2026).

1. Do lines of one and of two words carry the extra glyph? If the extra glyph marks the start of a line of
   text, short lines should carry it as often as long ones; if it is chosen by what follows the first word,
   lines with nothing after the first word should lack it.
   Measure: the share of lines with an extra glyph (corpus column letter) by the number of words in the line,
   lines that open a paragraph apart. The column is filled only in loci of more than one word, so for the
   one-word lines the rule of the corpus (corpus.enriched, corpus.letter_of) is put to them by hand; the
   first run read the column alone and took its blank for "no extra glyph" (review of 7 Oct 2026).

2. RemoteFox's bet: the first glyph of a label is the key to the rest of the word. Then the rests of labels
   under the same first glyph on one page should be more alike than under different first glyphs: the same
   setting, the same way of writing.
   Measure: for every pair of labels on one page the likeness of what is left after the first glyph (1 minus
   the edit distance over the longer length; and whether the last two glyphs agree), the mean over pairs with
   the same first glyph minus the mean over pairs with different ones. Null: the first glyphs dealt anew
   among the labels of the page (SHUFFLES times). Planted: the rest of every label rewritten by a table of
   its first glyph (the last glyph swapped by a rule of the first glyph) in half of the labels; the test
   must see it.
   Control: the first glyph of a word goes with its rest by the build of words alone (`o` stands before `k`
   and `t`), key or no key. So the same is counted on ordinary words: for every page as many words from
   inside the lines of the paragraph text as it has labels, drawn at random (SAMPLES times). The labels say
   something only if they stand out of these.

Labels: loci of the kind L, words of at least LEAST glyphs, pages with at least PAGE labels. Free variants
merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/label_first_glyph_key.py > label_first_glyph_key_run.txt
"""

from __future__ import annotations

import random
import corpus
import statistics
from collections import Counter
from collections import defaultdict

SHUFFLES = 1000
SAMPLES = 40
LEAST = 3
PAGE = 6
ENDS = ("y", "n", "l", "r", "s", "m", "o", "d")

Word = tuple[str, ...]


def main() -> None:
    short_lines()
    rng = random.Random(1)
    pages = labels()
    print(f"\nlabels: {sum(len(words) for words in pages.values())} on {len(pages)} pages")
    report("manuscript", pages, rng)
    report("planted: the last glyph set by the first in half of the labels", planted(pages, rng), rng)
    pool = [corpus.glyphs_of(token.written, True) for token in corpus.tokens() if token.kind == "P" and token.noise in ("-", "") and 1 < token.place < token.length]
    pool = [word for word in pool if len(word) >= LEAST]
    print(f"  control: ordinary words from inside lines in the place of the labels, {SAMPLES} draws from {len(pool)} words")
    for label, measure in (("likeness of the rests", likeness), ("the same last two glyphs", same_end)):
        drawn = [scored({page: rng.sample(pool, len(words)) for page, words in pages.items()}, measure, rng, 200) for _ in range(SAMPLES)]
        print(f"    {label:26} difference {statistics.mean(d for d, _ in drawn):+.4f} (from {min(d for d, _ in drawn):+.4f} to {max(d for d, _ in drawn):+.4f}); z {statistics.mean(z for _, z in drawn):+.1f} (from {min(z for _, z in drawn):+.1f} to {max(z for _, z in drawn):+.1f})")


def short_lines() -> None:
    lines: dict[tuple[str, str], list] = defaultdict(list)
    for token in corpus.tokens():
        if token.kind == "P" and token.noise in ("-", ""):
            lines[(token.page, token.locus)].append(token)

    counted: dict[tuple[bool, str], Counter] = defaultdict(Counter)
    for tokens in lines.values():
        first = tokens[0]
        size = str(len(tokens)) if len(tokens) < 4 else "4 to 6" if len(tokens) < 7 else "7 and more"
        counted[(bool(first.opens), size)]["with" if first.letter not in ("-", "") else "without"] += 1
    print("lines with an extra glyph before the first word, by the number of words in the line")
    for opens in (False, True):
        print(f"  {'lines that open a paragraph' if opens else 'lines inside a paragraph'}")
        for size in ("1", "2", "3", "4 to 6", "7 and more"):
            found = counted[(opens, size)]
            total = sum(found.values())
            if total:
                print(f"    {size:>10} words: {total:5} lines, with an extra glyph {found['with'] / total:6.1%}")

    text = [row for row in corpus.tokens() if row.kind == "P" and row.noise == "-" and row.length > 1]
    inside = Counter(row.written for row in text if row.place > 1)
    firsts = Counter(corpus.first_glyph(row.written) for row in text if row.place > 1)
    starts = [row for row in text if row.place == 1 and not row.opens]
    glyphs = corpus.enriched([row.written for row in starts], firsts)
    alone = [tokens[0] for tokens in lines.values() if len(tokens) == 1 and not tokens[0].opens]
    taken = [row.written for row in alone if corpus.letter_of(row.written, glyphs, inside)]
    print(f"  the column of the corpus is filled only in loci of more than one word ({sum(1 for row in alone if row.length == 1)} of the {len(alone)} one-word lines are loci of one word), so the table above cannot show one-word lines")
    print(f"  the rule of the corpus put to the lines by hand: lines of two words and more {sum(1 for row in starts if corpus.letter_of(row.written, glyphs, inside))} of {len(starts)}; one-word lines {len(taken)} of {len(alone)} ({' '.join(taken)})")


def labels() -> dict[str, list[Word]]:
    pages: dict[str, list[Word]] = defaultdict(list)
    for token in corpus.tokens():
        if token.kind != "L" or token.noise not in ("-", ""):
            continue

        word = corpus.glyphs_of(token.written, True)
        if len(word) >= LEAST:
            pages[token.page].append(word)
    return {page: words for page, words in pages.items() if len(words) >= PAGE}


def planted(pages: dict[str, list[Word]], rng: random.Random) -> dict[str, list[Word]]:
    rule: dict[str, str] = {}
    out = {}
    for page, words in pages.items():
        made = []
        for word in words:
            if rng.random() < 0.5:
                last = rule.setdefault(word[0], rng.choice(ENDS))
                word = (*word[:-1], last)
            made.append(word)
        out[page] = made
    return out


def report(name: str, pages: dict[str, list[Word]], rng: random.Random) -> None:
    print(f"  {name}")
    for label, measure in (("likeness of the rests", likeness), ("the same last two glyphs", same_end)):
        seen, z = scored(pages, measure, rng, SHUFFLES)
        print(f"    {label:26} difference {seen:+.4f}, z {z:+.1f} against the first glyphs dealt anew among the labels of the page")


def scored(pages: dict[str, list[Word]], measure, rng: random.Random, shuffles: int) -> tuple[float, float]:
    """
    The mean likeness of pairs with the same first glyph minus that of pairs with different ones, and its z
    against the first glyphs dealt anew among the words of every page.
    """
    tables = []
    for words in pages.values():
        pairs = [(i, j, measure(words[i][1:], words[j][1:])) for i in range(len(words)) for j in range(i + 1, len(words))]
        tables.append(([word[0] for word in words], pairs))

    seen = difference(tables, None)
    drawn = [difference(tables, rng) for _ in range(shuffles)]
    return seen, (seen - statistics.mean(drawn)) / statistics.pstdev(drawn)


def difference(tables: list[tuple[list[str], list[tuple[int, int, float]]]], rng: random.Random | None) -> float:
    same = other = 0.0
    same_pairs = other_pairs = 0
    for firsts, pairs in tables:
        if rng is not None:
            firsts = rng.sample(firsts, len(firsts))
        for i, j, value in pairs:
            if firsts[i] == firsts[j]:
                same += value
                same_pairs += 1
            else:
                other += value
                other_pairs += 1
    return same / same_pairs - other / other_pairs


def likeness(first: Word, second: Word) -> float:
    return 1 - distance(first, second) / max(len(first), len(second))


def same_end(first: Word, second: Word) -> float:
    return float(first[-2:] == second[-2:])


def distance(first: Word, second: Word) -> int:
    row = list(range(len(second) + 1))
    for i, a in enumerate(first, 1):
        previous, row[0] = row[0], i
        for j, b in enumerate(second, 1):
            previous, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, previous + (a != b))
    return row[-1]


if __name__ == "__main__":
    main()
