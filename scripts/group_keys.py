"""
Are there keys or turned rotors behind the groups of the text? (RemoteFox, 3 Oct 2026)

The text is taken three ways: whole (one hand), in groups of lines by the first glyph of the line, and by page
and by sheet. Two questions, each with a null and a planted control.

sharper   Does the text get sharper inside the groups? The index of coincidence (the chance that two symbols
          drawn from a text are the same; unbiased estimate) of the beginnings, cores, endings and whole words
          inside the groups against the whole hand. Text written with several alphabets is flat as a whole and
          sharp inside each alphabet. Null: the same lines dealt to groups of the same sizes (first glyphs
          dealt among the lines of a page; pages among the lines of a sheet; sheets among the lines of a hand).
renamed   Is the difference between two groups a renaming, or only a liking? A key or a turned rotor changes
          what a shape stands for: ending X of one group then keeps the company (takes the cores) that ending
          Y keeps in the other. A liking changes only how often X is written. For two sets of lines every
          ending gets its profile over the cores, and the endings of one set are matched with the endings of
          the other so that the profiles agree best (Hungarian matching on the cosine). Measured: how many
          endings are matched with another ending than themselves and how much the matching gains over
          "every ending is itself". The same for cores by their profile over endings. Null: the lines of both
          sets dealt anew into two sets of the same sizes. Planted: in one set every ending is replaced by
          the next of the TURNED commonest endings (a rotor turned by one step), then the same measure.
          Pairs of sets: hand 1 against hands 2 and 3; inside a hand the pages on the two sides of the main
          axis of the fashion of endings; lines beginning with one glyph against the other lines; one sheet
          against the other sheets.

Text: paragraph lines of hands 1, 2 and 3, free variants merged (t>k, f>p, sh>ch, cth>ckh, cfh>cph). In the
groups by the first glyph of the line the first word is left out. With an argument like ST only the pages of
those sections are read (S recipes and T text only are the pages without drawings, where no line is broken by
a picture); a hand with fewer than LEAST_HAND words is left out.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/group_keys.py [sections] > group_keys_run.txt
"""

from __future__ import annotations

import sys
import numpy
import random
import statistics
from collections import Counter
from label_pages import read
from word_parts import parts
from dataclasses import dataclass
from collections import defaultdict
from scipy.optimize import linear_sum_assignment

HANDS = ("1", "2", "3")
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
UNITS = ("beginning", "core", "ending", "word")
DEALS = 40
TURNED = 8
PROFILE = 30
LEAST_SYMBOL = 40
LEAST_LINES = 120
LEAST_SHEET = 500
LEAST_PAGE = 80
LEAST_HAND = 1500

Word = tuple[str, str, str]


@dataclass
class TextLine:
    hand: str
    page: str
    sheet: str
    first: str
    words: list[Word]


def main() -> None:
    sections = sys.argv[1] if len(sys.argv) > 1 else ""
    lines = paragraph_lines(sections)
    sizes = Counter()
    for line in lines:
        sizes[line.hand] += len(line.words)
    hands = [hand for hand in HANDS if sizes[hand] >= LEAST_HAND]
    print(f"sections: {sections or 'all'}; words by hand: " + ", ".join(f"{hand} {sizes[hand]}" for hand in HANDS) + f"; hands measured: {' '.join(hands)}\n")
    rng = random.Random(3)
    sharper(lines, hands, rng)
    renamed(lines, hands, rng)


def paragraph_lines(sections: str) -> list[TextLine]:
    out = []
    for page in read().values():
        if page.hand not in HANDS or (sections and page.section not in sections):
            continue

        for line in page.lines:
            words = [tuple(MERGE.get(g, g) for g in w) for w in line.words]
            if line.kind.startswith("P") and len(words) >= 3:
                out.append(TextLine(page.hand, page.name, page.sheet, words[0][0], [parts(w) for w in words]))
    return out


def sharper(lines: list[TextLine], hands: list[str], rng: random.Random) -> None:
    print("SHARPER: index of coincidence inside the groups; in brackets the same lines dealt to groups of the same sizes (mean ± sd), z")
    groupings = (
        ("first glyph of the line", lambda l: l.first, lambda l: l.page, 1),
        ("page", lambda l: l.page, lambda l: l.sheet, 0),
        ("sheet", lambda l: l.sheet, lambda l: l.hand, 0),
    )
    for hand in hands:
        mine = [l for l in lines if l.hand == hand]
        print(f"\n  hand {hand}: {len(mine)} lines, {len({l.page for l in mine})} pages, {len({l.sheet for l in mine})} sheets")
        for unit in UNITS:
            whole = coincidence([Counter(symbol(w, unit) for l in mine for w in l.words)])
            print(f"    {unit:<10} whole hand {whole:.4f}")
            for name, group_of, dealt_inside, skip in groupings:
                labels = [group_of(l) for l in mine]
                real = coincidence(counts_by(mine, labels, unit, skip))
                null = []
                for _ in range(DEALS):
                    null.append(coincidence(counts_by(mine, dealt(mine, labels, dealt_inside, rng), unit, skip)))
                spread = max(statistics.stdev(null), 1e-9)
                print(f"      by {name:<24} {real:.4f}   ({statistics.fmean(null):.4f} ± {spread:.4f})   z {(real - statistics.fmean(null)) / spread:+.1f}   {real / statistics.fmean(null) - 1:+.1%}")


def symbol(word: Word, unit: str) -> str:
    return "".join(word) if unit == "word" else word[UNITS.index(unit)]


def counts_by(lines: list[TextLine], labels: list[str], unit: str, skip: int) -> list[Counter]:
    groups = defaultdict(Counter)
    for line, label in zip(lines, labels):
        groups[label].update(symbol(w, unit) for w in line.words[skip:])
    return list(groups.values())


def coincidence(groups: list[Counter]) -> float:
    """
    The unbiased index of coincidence of every group, averaged with the size of the group as weight.
    """
    hits, total = 0.0, 0
    for seen in groups:
        n = sum(seen.values())
        if n < 2:
            continue

        hits += n * sum(c * (c - 1) for c in seen.values()) / (n * (n - 1))
        total += n
    return hits / total


def dealt(lines: list[TextLine], labels: list[str], inside, rng: random.Random) -> list[str]:
    pools = defaultdict(list)
    for line, label in zip(lines, labels):
        pools[inside(line)].append(label)
    for pool in pools.values():
        rng.shuffle(pool)
    return [pools[inside(line)].pop() for line in lines]


def renamed(lines: list[TextLine], hands: list[str], rng: random.Random) -> None:
    print("\n\nRENAMED: endings matched between two sets by their profile over cores (and cores by their profile over endings)")
    print("  moved = symbols matched with another symbol than themselves; gain = what the matching adds to the sum of cosines over 'every symbol is itself'")
    print(f"  null = both sets dealt anew ({DEALS} times); planted = the {TURNED} commonest endings of the second set turned by one step\n")
    if len(hands) > 1:
        compare(f"hand {hands[0]} against hands {' and '.join(hands[1:])}", [l.words for l in lines if l.hand == hands[0]], [l.words for l in lines if l.hand in hands[1:]], rng)

    for hand in hands:
        mine = [l for l in lines if l.hand == hand]
        side = fashion_side(mine)
        compare(f"hand {hand}, pages on the two sides of the fashion", [l.words for l in mine if side.get(l.page) == 0], [l.words for l in mine if side.get(l.page) == 1], rng)

        for glyph, count in Counter(l.first for l in mine).most_common():
            if count >= LEAST_LINES:
                compare(f"hand {hand}, lines beginning with {glyph} against the others", [l.words[1:] for l in mine if l.first == glyph], [l.words[1:] for l in mine if l.first != glyph], rng)

        sizes = Counter()
        for l in mine:
            sizes[l.sheet] += len(l.words)
        for sheet in sorted(s for s, n in sizes.items() if n >= LEAST_SHEET):
            compare(f"hand {hand}, sheet {sheet} against the others", [l.words for l in mine if l.sheet == sheet], [l.words for l in mine if l.sheet != sheet], rng, brief=True)


def fashion_side(lines: list[TextLine]) -> dict[str, int]:
    """
    Pages of a hand cut in two at the median of the first main axis of their shares of endings.
    """
    pages = defaultdict(Counter)
    for line in lines:
        pages[line.page].update(w[2] for w in line.words)
    names = [p for p, seen in pages.items() if sum(seen.values()) >= LEAST_PAGE]
    endings = [e for e, _ in Counter(e for p in names for e in pages[p].elements()).most_common(16)]
    shares = numpy.array([[pages[p][e] / sum(pages[p].values()) for e in endings] for p in names])
    centred = shares - shares.mean(axis=0)
    axis = numpy.linalg.svd(centred, full_matrices=False)[2][0]
    place = centred @ axis
    return {p: int(x > numpy.median(place)) for p, x in zip(names, place)}


def compare(title: str, first: list[list[Word]], second: list[list[Word]], rng: random.Random, brief: bool = False) -> None:
    turned = turn(second)
    both = first + second
    null = []
    for _ in range(DEALS):
        rng.shuffle(both)
        null.append((matching(both[: len(first)], both[len(first) :], 2), matching(both[: len(first)], both[len(first) :], 1)))

    cells = []
    for name, slot, k in (("endings", 2, 0), ("cores", 1, 1)):
        gain, moved, shown = matching(first, second, slot)
        gains = [n[k][0] for n in null]
        spread = max(statistics.stdev(gains), 0.002)
        planted_gain, planted_moved, _ = matching(first, turned, slot)
        cells.append(f"{name}: moved {len(moved)}, gain {gain:.3f} (null {statistics.fmean(gains):.3f} ± {spread:.3f}, z {(gain - statistics.fmean(gains)) / spread:+.1f}; null moved {statistics.fmean(len(n[k][1]) for n in null):.1f}); planted moved {len(planted_moved)}, gain {planted_gain:.3f} (z {(planted_gain - statistics.fmean(gains)) / spread:+.1f})")
        if not brief and moved:
            cells.append("    moved: " + "; ".join(shown))
    words = sum(map(len, first)), sum(map(len, second))
    print(f"  {title} ({words[0]} and {words[1]} words)")
    for cell in cells:
        print(f"    {cell}")


def turn(lines: list[list[Word]]) -> list[list[Word]]:
    wheel = [e for e, _ in Counter(w[2] for line in lines for w in line).most_common(TURNED)]
    step = {e: wheel[(i + 1) % len(wheel)] for i, e in enumerate(wheel)}
    return [[(w[0], w[1], step.get(w[2], w[2])) for w in line] for line in lines]


def matching(first: list[list[Word]], second: list[list[Word]], slot: int) -> tuple[float, list[str], list[str]]:
    """
    Symbols of the slot (1 core, 2 ending) matched between the two sets by their profile over the other slot.
    """
    other = 3 - slot
    seen = [Counter((w[slot], w[other]) for line in lines for w in line) for lines in (first, second)]
    totals = [Counter() for _ in seen]
    for total, pairs in zip(totals, seen):
        for (s, _), n in pairs.items():
            total[s] += n
    symbols = sorted(s for s in totals[0] if totals[0][s] >= LEAST_SYMBOL and totals[1][s] >= LEAST_SYMBOL)
    if len(symbols) < 2:
        return 0.0, [], []

    company = [c for c, _ in Counter(c for pairs in seen for (_, c), n in pairs.items() for _ in range(n)).most_common(PROFILE)]
    profiles = []
    for pairs in seen:
        table = numpy.array([[pairs[s, c] for c in company] for s in symbols], dtype=float)
        profiles.append(table / numpy.maximum(numpy.linalg.norm(table, axis=1, keepdims=True), 1e-9))
    cosine = profiles[0] @ profiles[1].T
    rows, columns = linear_sum_assignment(-cosine)
    gain = float(cosine[rows, columns].sum() - numpy.trace(cosine))
    moved = [symbols[r] for r, c in zip(rows, columns) if r != c]
    shown = [f"{symbols[r]} -> {symbols[c]} ({cosine[r, c]:.2f}; itself {cosine[r, r]:.2f})" for r, c in zip(rows, columns) if r != c]
    return gain, moved, shown


if __name__ == "__main__":
    main()
