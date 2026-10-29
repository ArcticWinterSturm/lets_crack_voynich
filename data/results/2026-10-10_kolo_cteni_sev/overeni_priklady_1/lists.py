"""
The steps of the proposal 'priklady' applied again to the unseen parts it names.

Question  Does the same come out as claimed for the word column of f66r (6 pairs of words one glyph apart
          among 15, 'built like a paradigm'), the centre of f57v, the words of ring 4 and the 57 ring texts of
          the book with 20 words or more (rings 1 and 3: 13 pairs among 44 different words, 13.7 in 1000,
          47 of 57 ring texts denser)?
Counted   Pairs of different words one glyph apart (one glyph put in, left out or changed; glyphs as written).
          Times in the book as written, the word itself not counted outside f57v.
Draws     DRAWS draws of as many word tokens from the reader's five pools.
Windows   The null the reader did not use: as many words standing one after another. Labels of a page in the
          order of the transcription, first words of the lines of a page, the words of the paragraphs of a
          hand, the words of a ring text. A list of things written one after another is the text that cannot
          be a paradigm table; if such windows have as many near pairs as the column, the column is not one.
          Every window for lists under LONG words, every STEP-th for longer ones.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > lists_run.txt
"""

from __future__ import annotations

import base
import corpus
import random
import statistics

SEED = 5703
DRAWS = 3000
LONG = 30
STEP = 4


def main() -> None:
    rng = random.Random(SEED)
    rings = base.rings()
    words_of = {name: [text for text, is_mark in rings[name] if not is_mark] for name in rings}
    lists = {
        "rings 1 and 3": words_of["ring3"] + words_of["ring1"],
        "f66r, word column": base.COLUMN,
        "f57v, centre": base.CENTRE,
        "ring 4": words_of["ring4"],
    }
    pools = draw_pools()
    rows = sequences()

    print("1 pairs of different words one glyph apart")
    for name, words in lists.items():
        near, pairs = one_apart(words)
        kinds = len(set(words))
        print(f"\n   {name} ({len(words)} words, {kinds} different): {near} pairs, {density(words):.1f} in 1000: {' '.join(pairs)}")
        print(f"      times in the book: {base.summary([base.times(word, 'written') - (1 if name.startswith('f66r') else 0) for word in words])}")
        for label, pool in pools.items():
            drawn = [one_apart(rng.sample(pool, len(words)))[0] for _ in range(DRAWS)]
            print(f"      draws from {label:28}: mean {statistics.mean(drawn):5.2f}; as many or more in {sum(n >= near for n in drawn) / DRAWS:6.1%}; as few or fewer in {sum(n <= near for n in drawn) / DRAWS:6.1%}")
        for label, found in rows.items():
            step = 1 if len(words) < LONG else STEP
            counted = [one_apart(row[at : at + len(words)])[0] for row in found for at in range(0, len(row) - len(words) + 1, step)]
            if not counted:
                print(f"      windows of {label:28}: none as long")
                continue

            print(f"      windows of {label:28}: {len(counted):5} windows, mean {statistics.mean(counted):5.2f}; as many or more in {sum(n >= near for n in counted) / len(counted):6.1%}; as few or fewer in {sum(n <= near for n in counted) / len(counted):6.1%}")

    print("\n2 every ring text of the book with 20 words or more as a list: pairs one glyph apart in 1000 pairs of different words")
    texts = [(density(row), page, len(row)) for page, row in ring_texts() if len(row) >= 20]
    texts.sort(reverse=True)
    value = density(lists["rings 1 and 3"])
    print(f"   {len(texts)} ring texts, median {statistics.median(row[0] for row in texts):.1f}, highest {texts[0][0]:.1f} ({texts[0][1]}, {texts[0][2]} words); rings 1 and 3 of f57v {value:.1f}, {sum(row[0] >= value for row in texts)} texts as dense or denser; word column {density(base.COLUMN):.1f}")
    for at, (found, page, size) in enumerate(texts, 1):
        if page.startswith("f68v1"):
            print(f"   {page}: {found:.1f} ({size} words), place {at} of {len(texts)}")

    print("\n3 ring 4: the words and what stands before them")
    items = rings["ring4"]
    for at, (text, is_mark) in enumerate(items):
        if not is_mark:
            print(f"   {text:8} after {'a mark' if items[at - 1][1] else 'a word'} ({items[at - 1][0]}): {base.times(text, 'written')} times in the book")

    print(f"\n4 centre of f57v: o in front of {sum(word.startswith('o') for word in base.CENTRE)} of {len(base.CENTRE)}")


def draw_pools() -> dict[str, list[str]]:
    inner, first, first_other = [], [], []
    for hands, firsts, inners in (("1", first, inner), ("235", first_other, None)):
        for paragraph in corpus.paragraph_tokens(hands=hands):
            for line in paragraph:
                for place, token in enumerate(line):
                    if token.noise != "-" or len(token.written) < 2:
                        continue

                    if place == 0:
                        firsts.append(token.written)
                    elif inners is not None:
                        inners.append(token.written)
    return {
        "hand 1, inside a line": inner,
        "hand 1, first in line": first,
        "ring texts (C)": base.pool("C"),
        "labels (L)": base.pool("L"),
        "hands 2, 3, 5, first in line": first_other,
    }


def sequences() -> dict[str, list[list[str]]]:
    """
    Words that stand one after another, by the kind of list: one row for a page (labels, first words of
    lines, ring texts) or for a paragraph.
    """
    labels: dict[str, list[str]] = {}
    firsts: dict[str, list[str]] = {}
    for token in corpus.tokens():
        if token.page == base.PAGE or token.noise != "-" or len(token.written) < 2:
            continue

        if token.kind == "L":
            labels.setdefault(token.page, []).append(token.written)
        elif token.kind == "P" and token.place == 1:
            firsts.setdefault(token.page, []).append(token.written)
    found = {"labels of a page": list(labels.values()), "first words of lines of a page": list(firsts.values())}
    for hands in ("1", "23"):
        found[f"paragraph text, hand {hands}"] = [[token.written for line in paragraph for token in line if token.noise == "-" and len(token.written) > 1] for paragraph in corpus.paragraph_tokens(hands=hands)]
    found["ring texts"] = [row for _, row in ring_texts()]
    return found


def ring_texts() -> list[tuple[str, list[str]]]:
    found: dict[tuple[str, str], list[str]] = {}
    for token in corpus.tokens():
        if token.kind == "C" and token.page != base.PAGE and token.noise == "-" and len(token.written) > 1:
            found.setdefault((token.page, token.locus), []).append(token.written)
    return [(f"{page}.{locus}", row) for (page, locus), row in found.items()]


def density(words: list[str]) -> float:
    kinds = len(set(words))
    return one_apart(words)[0] * 1000 / (kinds * (kinds - 1) / 2)


def one_apart(words: list[str]) -> tuple[int, list[str]]:
    kinds = sorted(set(words))
    cut = {word: base.glyphs(word) for word in kinds}
    pairs = [f"{one}/{other}" for place, one in enumerate(kinds) for other in kinds[place + 1 :] if near(cut[one], cut[other])]
    return len(pairs), pairs


def near(one: tuple[str, ...], other: tuple[str, ...]) -> bool:
    if abs(len(one) - len(other)) > 1:
        return False

    if len(one) == len(other):
        return sum(a != b for a, b in zip(one, other)) == 1

    short, long = (one, other) if len(one) < len(other) else (other, one)
    return any(long[:place] + long[place + 1 :] == short for place in range(len(long)))


if __name__ == "__main__":
    main()
