"""
The tall signs of the text written as tables to look for on the wheel of f57v.

Table 1  what after what: the last glyph of a word against the tall sign of the next word (none, k, t, p, f,
         one set in a bench) and against where in the word it stands; neighbouring words inside a line, both
         longer than one glyph, first lines of paragraphs left out (they carry the ornate p and f). A cell is
         how many times more often than after any end.
Table 2  k against t after every end: the share of t among the words with k or t.
Table 3  the extra loop: do p (one leg, two loops) and t (two legs, two loops) keep company, and f with k?
         Lines, paragraphs and pages that hold one-legged and two-legged signs both.
Table 4  stretches: lines with four or more two-legged signs that hold only k or only t, against the same
         lines with the k and t of their page dealt anew among its places (DEALS times).

Nothing is merged (k, t, p, f, the benches stay as written). Forms of the text: bucket and as written.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import random
import corpus
import metrics
import statistics
from collections import Counter
from collections import defaultdict

TALL = ("k", "t", "p", "f")
BENCHED = ("ckh", "cth", "cph", "cfh")
STARTS = ("q", "o", "y", "d", "s")
BENCH = ("ch", "sh")
FLOOR = 150
DEALS = 200
ENOUGH = 4

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(1)
    for stack in ("bucket", "written"):
        for hands in ("1", "23", "2", "3"):
            found = corpus.paragraph_tokens(hands=hands)
            layers = metrics.LAYERS[stack]
            paragraphs = corpus.in_layers(found, layers)
            inner = [line for paragraph in paragraphs for line in paragraph[1:]]
            first = [paragraph[0] for paragraph in paragraphs]
            pairs = [(one, other) for line in inner for one, other in zip(line, line[1:]) if len(one) > 1 and len(other) > 1]
            print(f"\n########## {stack}, hand {hands}: {len(pairs)} pairs inside lines that are not the first of a paragraph")
            table("tall sign of the next word", pairs, tall_of)
            table("where the tall sign stands in the next word", pairs, where)
            share_of_t(pairs)
            if stack == "bucket":
                company(hands, paragraphs)
                stretches(hands, found, layers, rng)
                first_lines(first, inner)


def tall_of(word: Word) -> str:
    return next((glyph for glyph in word if glyph in TALL or glyph in BENCHED), "none")


def where(word: Word) -> str:
    place = next((index for index, glyph in enumerate(word) if glyph in TALL or glyph in BENCHED), None)
    if place is None:
        return "none"

    kind = "bench" if word[place] in BENCHED else "tall"
    before = word[:place]
    if not before:
        return f"{kind} first"

    if all(glyph in STARTS for glyph in before):
        return f"start+{kind}"

    if before[-1] in BENCH:
        return f"ch+{kind}"

    return f"deeper {kind}"


def table(name: str, pairs: list[tuple[Word, Word]], value_of) -> None:
    counts = Counter((one[-1], value_of(other)) for one, other in pairs)
    ends, values = Counter(), Counter()
    for (end, value), times in counts.items():
        ends[end] += times
        values[value] += times

    total = sum(counts.values())
    columns = [value for value, _ in values.most_common()]
    print(f"\n  == {name}; overall share: " + "  ".join(f"{value} {values[value] / total:.3f}" for value in columns))
    print("        " + "".join(f"{value:>13}" for value in columns) + "    pairs   any tall")
    for end, times in ends.most_common():
        if times < FLOOR:
            continue

        lifts = "".join(f"{counts[end, value] * total / (times * values[value]):13.2f}" for value in columns)
        print(f"    -{end:3}{lifts}{times:9}{1 - counts[end, 'none'] / times:10.3f}")
    print(f"    any {'':>{13 * len(columns) - 4}}{total:9}{1 - values['none'] / total:10.3f}")


def share_of_t(pairs: list[tuple[Word, Word]]) -> None:
    counts = Counter((one[-1], tall_of(other)) for one, other in pairs)
    ends = Counter(one[-1] for one, _ in pairs)
    print("\n  == share of t among next words with k or t (and of p among p or f), by the end before")
    for end, times in ends.most_common():
        if times < FLOOR:
            continue

        two = counts[end, "k"] + counts[end, "t"]
        one = counts[end, "p"] + counts[end, "f"]
        benched = counts[end, "ckh"] + counts[end, "cth"]
        print(
            f"    -{end:3} t {counts[end, 't']:5} of {two:5} = {counts[end, 't'] / two if two else 0:.3f}   "
            f"p {counts[end, 'p']:4} of {one:4} = {counts[end, 'p'] / one if one else 0:.3f}   "
            f"cth {counts[end, 'cth']:4} of {benched:4} = {counts[end, 'cth'] / benched if benched else 0:.3f}"
        )
    two = sum(counts[end, "k"] + counts[end, "t"] for end in ends)
    print(f"    any t {sum(counts[end, 't'] for end in ends)} of {two} = {sum(counts[end, 't'] for end in ends) / two:.3f}")


def company(hands: str, paragraphs: list[list[list[Word]]]) -> None:
    """
    Whether the sign with one leg has two loops (p) where the sign with two legs has two (t).
    """
    print("\n  == the extra loop: share of t among k and t in units that hold f only, p only, both")
    units = {
        "line (not first of paragraph)": [line for paragraph in paragraphs for line in paragraph[1:]],
        "first line of paragraph": [paragraph[0] for paragraph in paragraphs],
        "paragraph": [[word for line in paragraph for word in line] for paragraph in paragraphs],
    }
    for name, texts in units.items():
        sums = defaultdict(lambda: [0, 0, 0])
        for text in texts:
            glyphs = Counter(glyph for word in text for glyph in word)
            loops_one = glyphs["p"] + glyphs["cph"], glyphs["f"] + glyphs["cfh"]
            two = glyphs["t"] + glyphs["cth"], glyphs["k"] + glyphs["ckh"]
            if not sum(two):
                continue

            kind = "no p or f" if not sum(loops_one) else "p only" if not loops_one[1] else "f only" if not loops_one[0] else "p and f"
            sums[kind][0] += two[0]
            sums[kind][1] += sum(two)
            sums[kind][2] += 1
        print(f"    {name}: " + "   ".join(f"{kind}: t {t} of {both} = {t / both:.3f} ({units} units)" for kind, (t, both, units) in sorted(sums.items())))


def stretches(hands: str, found, layers, rng: random.Random) -> None:
    """
    Lines that hold only k or only t among ENOUGH or more two-legged signs, against the same lines with the k
    and t of their page dealt anew.
    """
    pages = defaultdict(list)
    for paragraph in found:
        for line in paragraph:
            words = [word for token in line for word in corpus.words_of(token, layers)]
            signs = [glyph for word in words for glyph in word if glyph in ("k", "t")]
            pages[line[0].page].append(signs)

    seen = pure(pages)
    dealt = []
    for _ in range(DEALS):
        again = {}
        for page, lines in pages.items():
            pool = [sign for line in lines for sign in line]
            rng.shuffle(pool)
            taken = iter(pool)
            again[page] = [[next(taken) for _ in line] for line in lines]
        dealt.append(pure(again)[0])
    print(f"\n  == stretches: lines with {ENOUGH}+ of k and t that hold one of them only: {seen[0]} of {seen[1]}; dealt anew within the page: mean {statistics.mean(dealt):.1f}, most {max(dealt)}")
    same = sum(1 for lines in pages.values() for one, other in zip(lines, lines[1:]) if len(one) >= 2 and len(other) >= 2 and majority(one) == majority(other) and majority(one) != "even")
    counted = sum(1 for lines in pages.values() for one, other in zip(lines, lines[1:]) if len(one) >= 2 and len(other) >= 2 and "even" not in (majority(one), majority(other)))
    print(f"     neighbouring lines (2+ signs each, each with a majority) with the same majority: {same} of {counted}")


def majority(signs: list[str]) -> str:
    k, t = signs.count("k"), signs.count("t")
    return "k" if k > t else "t" if t > k else "even"


def pure(pages: dict[str, list[list[str]]]) -> tuple[int, int]:
    long = [line for lines in pages.values() for line in lines if len(line) >= ENOUGH]
    return sum(1 for line in long if len(set(line)) == 1), len(long)


def first_lines(first: list[list[Word]], inner: list[list[Word]]) -> None:
    print("\n  == tall signs a word: first lines of paragraphs against the other lines")
    for name, lines in (("first lines", first), ("other lines", inner)):
        glyphs = Counter(glyph for line in lines for word in line for glyph in word if glyph in TALL or glyph in BENCHED)
        words = sum(len(line) for line in lines)
        print(f"    {name}: {words} words; " + "  ".join(f"{glyph} {glyphs[glyph] / words:.3f}" for glyph in TALL + BENCHED))


if __name__ == "__main__":
    main()
