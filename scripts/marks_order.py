"""
Do the extra glyphs in front of lines follow a fixed order under each other? (RemoteFox, 4 Oct 2026)

The old tests of a row of marks (T5, T6) took the first glyph of every line. Only in a quarter of the lines is
that an extra glyph in front of a common word (FAKTA A21); in the rest it is the beginning of the word. Here the
question is asked on the extra glyphs alone, as the normalized corpus (scripts/corpus.py) marks them: for every
paragraph the lines from the second on, each with its glyph or without one.

same      Share of pairs of neighbouring marked lines (the next marked line of the paragraph) with the same glyph.
skew      How one-sided the pairs are: sum of |a over b minus b over a| over the pairs of different glyphs.
cycle     A circular order of the glyphs in which the next marked line takes the next glyph: all orders tried
          on one half of the paragraphs, the best one scored on the other half, both ways.
by line   The same when every line moves the order by one place, marked or not: a pair of marked lines g lines
          apart is right when the second glyph stands g places after the first.
ring      The order of the ring of f57v among the glyphs both have (d p t y; the ring has no s): share of pairs
          going one place on, and its rank among the orders of those glyphs.
bits      What the glyph of a marked line says about the glyph of the next marked line.

Every measure is given with its distance from the same lines shuffled inside the paragraph, in standard
deviations. The same measures are taken on texts made from the manuscript's own marked lines: a planted row
that moves with every marked line, a planted row that moves with every line (both with NOISE of the glyphs
drawn at random), and glyphs drawn at random that only avoid the glyph of the marked line above.

Then the glyph in front of the paragraph against the glyph of the first marked line under it, and what the
extra glyph of a line goes with instead: the first glyph of the word behind it, the hand, the kind of page, the
length of the line (bits against the same glyphs shuffled), with the table of the glyph by the beginning of the word.
And whether the extra glyph is the end of a word that is not there: before the same beginnings, the last glyph
of the word before inside the line; and the other way round (a glyph drawn at random that the first word then
follows as it follows the end of a word): how the word begins after the extra glyph, after a word ending in the
same glyph inside the line, and at the start of a line without an extra glyph.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/marks_order.py > marks_order_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import itertools
import statistics
from lines import GLYPHS
from collections import Counter

HANDS = ("123", "1", "2", "3")
SHUFFLES = 300
NOISE = 0.3
FAR = 4
RING = ("d", "p", "t", "y")
MEASURES = ("same", "skew", "cycle", "by line", "ring", "bits")

Lines = list[str | None]


def main() -> None:
    rng = random.Random(4)
    for hands in HANDS:
        paragraphs, heads = marked_paragraphs(hands)
        glyphs = sorted({g for lines in paragraphs for g in lines if g})
        marked = sum(1 for lines in paragraphs for g in lines if g)
        print(f"\nhands {hands}: {len(paragraphs)} paragraphs, {sum(map(len, paragraphs))} lines after the first, {marked} with an extra glyph ({' '.join(glyphs)})")
        print(f"  {'':<34}" + "".join(f"{name:>16}" for name in MEASURES) + f"{'pairs':>8}")
        order = tuple(rng.sample(glyphs, len(glyphs)))
        texts = {
            "manuscript": paragraphs,
            "planted row, moves with a mark": planted(paragraphs, order, rng, by_line=False),
            "planted row, moves with a line": planted(paragraphs, order, rng, by_line=True),
            "random, avoiding the one above": avoiding(paragraphs, rng),
        }
        for label, text in texts.items():
            print(told(label, text, glyphs, rng))
        ring_place(paragraphs)
        heads_and_lines(paragraphs, heads, rng)
    goes_with(rng)


def marked_paragraphs(hands: str) -> tuple[list[Lines], list[str | None]]:
    """
    For every paragraph the glyph of each line after the first (None when the line has none), and the glyph
    in front of the paragraph.
    """
    paragraphs, heads = [], []
    page, closing = None, False
    for token in corpus.tokens():
        if token.kind != "P" or token.place != 1 or token.hand not in hands:
            continue

        glyph = token.letter[2:] if token.letter != "-" else None
        if token.opens or token.mark in "@*" or token.page != page or closing or not paragraphs:
            paragraphs.append([])
            heads.append(glyph)
        else:
            paragraphs[-1].append(glyph)
        page, closing = token.page, bool(token.closes)
    kept = [k for k, lines in enumerate(paragraphs) if sum(1 for g in lines if g) >= 2]
    return [paragraphs[k] for k in kept], [heads[k] for k in kept]


def told(label: str, text: list[Lines], glyphs: list[str], rng: random.Random) -> str:
    real = measured(text, glyphs)
    mixed = [measured([rng.sample(lines, len(lines)) for lines in text], glyphs) for _ in range(SHUFFLES)]
    cells = []
    for name in MEASURES:
        values = [m[name] for m in mixed]
        spread = statistics.pstdev(values) or 1e-9
        cells.append(f"{real[name]:>8.3f} ({(real[name] - statistics.fmean(values)) / spread:>+5.1f})")
    return f"  {label:<34}" + "".join(cells) + f"{len(pairs_of(text)):>8}"


def measured(text: list[Lines], glyphs: list[str]) -> dict[str, float]:
    pairs = pairs_of(text)
    seen = Counter((a, b) for a, b, _ in pairs)
    different = sum(n for (a, b), n in seen.items() if a != b)
    halves = (pairs[0::2], pairs[1::2])
    return {
        "same": sum(n for (a, b), n in seen.items() if a == b) / len(pairs),
        "skew": sum(abs(seen[a, b] - seen[b, a]) for a, b in itertools.combinations(glyphs, 2)) / max(different, 1),
        "cycle": statistics.fmean(steps(test, best(train, glyphs, False), False) for train, test in (halves, halves[::-1])),
        "by line": statistics.fmean(steps(test, best(train, glyphs, True), True) for train, test in (halves, halves[::-1])),
        "ring": steps([p for p in pairs if p[0] in RING and p[1] in RING], RING, False),
        "bits": information(seen),
    }


def pairs_of(text: list[Lines]) -> list[tuple[str, str, int]]:
    """
    Every marked line with the next marked line of its paragraph and the number of lines between them.
    """
    out = []
    for lines in text:
        marks = [(k, g) for k, g in enumerate(lines) if g]
        out += [(a, b, j - i) for (i, a), (j, b) in zip(marks, marks[1:])]
    return out


def best(pairs: list[tuple[str, str, int]], glyphs: list[str], by_line: bool) -> tuple[str, ...]:
    orders = [(glyphs[0],) + rest for rest in itertools.permutations(glyphs[1:])]
    return max(orders, key=lambda order: steps(pairs, order, by_line))


def steps(pairs: list[tuple[str, str, int]], order: tuple[str, ...], by_line: bool) -> float:
    place = {glyph: k for k, glyph in enumerate(order)}
    used = [(a, b, gap) for a, b, gap in pairs if a in place and b in place and (a != b or by_line) and (not by_line or gap <= FAR)]
    if not used:
        return 0.0
    return sum((place[b] - place[a]) % len(order) == (gap if by_line else 1) % len(order) for a, b, gap in used) / len(used)


def information(seen: Counter) -> float:
    whole = sum(seen.values())
    first, second = Counter(), Counter()
    for (a, b), n in seen.items():
        first[a] += n
        second[b] += n
    return sum(n / whole * math.log2(n * whole / (first[a] * second[b])) for (a, b), n in seen.items())


def planted(text: list[Lines], order: tuple[str, ...], rng: random.Random, by_line: bool) -> list[Lines]:
    out = []
    for lines in text:
        start, moved, made = rng.randrange(len(order)), 0, []
        for k, glyph in enumerate(lines):
            if glyph is None:
                made.append(None)
                continue

            at = start + (k if by_line else moved)
            made.append(rng.choice(order) if rng.random() < NOISE else order[at % len(order)])
            moved += 1
        out.append(made)
    return out


def avoiding(text: list[Lines], rng: random.Random) -> list[Lines]:
    counts = Counter(g for lines in text for g in lines if g)
    out = []
    for lines in text:
        above, made = None, []
        for glyph in lines:
            if glyph is None:
                made.append(None)
                continue

            options = [g for g in counts if g != above]
            above = rng.choices(options, [counts[g] for g in options])[0]
            made.append(above)
        out.append(made)
    return out


def ring_place(paragraphs: list[Lines]) -> None:
    pairs = [p for p in pairs_of(paragraphs) if p[0] in RING and p[1] in RING and p[0] != p[1]]
    scores = sorted(((steps(pairs, (RING[0],) + rest, False), (RING[0],) + rest) for rest in itertools.permutations(RING[1:])), reverse=True)
    place = [order for _, order in scores].index(RING) + 1
    print(f"  ring of f57v ({' '.join(RING)}): {len(pairs)} pairs of different glyphs, place {place} of {len(scores)} orders; " + ", ".join(f"{' '.join(order)} {score:.3f}" for score, order in scores))


def heads_and_lines(paragraphs: list[Lines], heads: list[str | None], rng: random.Random) -> None:
    pairs = [(head, next(g for g in lines if g)) for head, lines in zip(heads, paragraphs) if head]
    real = information(Counter(pairs))
    firsts = [b for _, b in pairs]
    mixed = [information(Counter(zip([a for a, _ in pairs], rng.sample(firsts, len(firsts))))) for _ in range(SHUFFLES)]
    print(f"  glyph of the paragraph against the first marked line under it: {len(pairs)} paragraphs, {real:.3f} bits, shuffled {statistics.fmean(mixed):.3f} ± {statistics.pstdev(mixed):.3f}")


def goes_with(rng: random.Random) -> None:
    rows = [t for t in corpus.tokens() if t.kind == "P" and t.place == 1 and t.letter.startswith("L:") and t.noise == "-"]
    glyphs = [t.letter[2:] for t in rows]
    views = {
        "first glyph of the word behind it": [GLYPHS.match(t.stem).group() for t in rows],
        "hand": [t.hand for t in rows],
        "kind of page": [t.picture for t in rows],
        f"line of more than {FAR + 1} words": [t.length > FAR + 1 for t in rows],
    }
    print(f"\nwhat the extra glyph of a line goes with ({len(rows)} lines)")
    for label, values in views.items():
        mixed = [information(Counter(zip(rng.sample(glyphs, len(glyphs)), values))) for _ in range(SHUFFLES)]
        print(f"  {label:<36} {information(Counter(zip(glyphs, values))):.3f} bits, shuffled {statistics.fmean(mixed):.3f} ± {statistics.pstdev(mixed):.3f}")

    whole = Counter(glyphs)
    own = -sum(n / len(glyphs) * math.log2(n / len(glyphs)) for n in whole.values())
    with_word = information(Counter(zip(glyphs, views["first glyph of the word behind it"])))
    with_both = information(Counter(zip(glyphs, zip(views["first glyph of the word behind it"], views["hand"]))))
    print(f"  the extra glyph carries {own:.2f} bits; the beginning of the word takes {with_word:.2f} of them, the beginning and the hand {with_both:.2f}; left {own - with_both:.2f}")

    seen = Counter(zip(views["first glyph of the word behind it"], glyphs))
    marks = [g for g, _ in Counter(glyphs).most_common()]
    starts = Counter(views["first glyph of the word behind it"])
    print(f"\n  {'the word begins with':<22}" + "".join(f"{g:>7}" for g in marks) + f"{'lines':>8}")
    for start, whole in starts.most_common(6):
        print(f"  {start:<22}" + "".join(f"{seen[start, g] / whole:>7.0%}" for g in marks) + f"{whole:>8}")

    before = Counter()
    lines: dict[tuple[str, str], list] = {}
    for token in corpus.tokens():
        if token.kind == "P" and token.noise == "-":
            lines.setdefault((token.page, token.locus), []).append(token)
    for line in lines.values():
        for a, b in zip(line, line[1:]):
            before[GLYPHS.match(b.written).group(), GLYPHS.findall(a.written)[-1]] += 1
    print("\n  the last glyph of the word before, inside the line, in front of the same beginnings")
    for start, _ in starts.most_common(4):
        ends = Counter({glyph: n for (s, glyph), n in before.items() if s == start})
        whole = sum(ends.values())
        print(f"  {start:<22}" + "  ".join(f"{glyph} {n / whole:.0%}" for glyph, n in ends.most_common(6)) + f"   ({whole} pairs)")

    after: dict[str, Counter] = {}
    marked: dict[str, Counter] = {}
    bare, anywhere = Counter(), Counter()
    for line in lines.values():
        for a, b in zip(line, line[1:]):
            after.setdefault(GLYPHS.findall(a.written)[-1], Counter())[GLYPHS.match(b.written).group()] += 1
            anywhere[GLYPHS.match(b.written).group()] += 1
        first = line[0]
        if first.opens:
            continue

        if first.letter.startswith("L:"):
            marked.setdefault(first.letter[2:], Counter())[GLYPHS.match(first.stem).group()] += 1
        else:
            bare[GLYPHS.match(first.written).group()] += 1
    shown = ("ch", "sh", "o", "q", "d", "a", "y", "s")
    print("\n  how a word begins (" + " ".join(shown) + "); the last number is half the sum of the differences from the row above")
    print(f"  {'any word inside the line':<34}" + shares(anywhere, shown))
    print(f"  {'first word without an extra glyph':<34}" + shares(bare, shown) + f"   {apart(bare, anywhere):.2f}")
    for glyph in "yds":
        print(f"  {'after a word ending in ' + glyph:<34}" + shares(after[glyph], shown))
        print(f"  {'after the extra glyph ' + glyph:<34}" + shares(marked[glyph], shown) + f"   {apart(marked[glyph], after[glyph]):.2f}")


def shares(seen: Counter, keys: tuple[str, ...]) -> str:
    whole = sum(seen.values())
    return " ".join(f"{seen[key] / whole:>4.0%}" for key in keys)


def apart(a: Counter, b: Counter) -> float:
    whole_a, whole_b = sum(a.values()), sum(b.values())
    return sum(abs(a[key] / whole_a - b[key] / whole_b) for key in set(a) | set(b)) / 2


if __name__ == "__main__":
    main()
