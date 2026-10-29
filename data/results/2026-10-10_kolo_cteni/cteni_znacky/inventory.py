"""
Which letters are the single signs of the wheel and of the leaf: how many different, which repeat, which stand
together, which stand only here, and where the same signs stand in the book.

Counts only; nothing is tested here. The book is read raw (label_pages.read), nothing merged.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import signs
import label_pages
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

RARE = re.compile(r"@(\d+);")


def main() -> None:
    rows_of_signs()
    who_stands_with_whom()
    row_places_used()
    in_the_book()


def rows_of_signs() -> None:
    print("== the five rows of single signs ==")
    everything: Counter[str] = Counter()
    for name, row in signs.ROWS.items():
        counts = Counter(row)
        everything.update(counts)
        print(f"{name}: {len(row)} signs, {len(counts)} different")
        print("   " + " ".join(row))
        print("   counts: " + ", ".join(f"{sign} {count}" for sign, count in counts.most_common()))

    print(f"all five together: {sum(everything.values())} signs, {len(everything)} different")
    print("   " + ", ".join(f"{sign} {count}" for sign, count in everything.most_common()))
    where = defaultdict(list)
    for name, row in signs.ROWS.items():
        for sign in set(row):
            where[sign].append(name)

    print("in how many of the five rows a sign stands:")
    for sign, names in sorted(where.items(), key=lambda pair: (-len(pair[1]), pair[0])):
        print(f"   {sign:5s} {len(names)}  {', '.join(names)}")


def who_stands_with_whom() -> None:
    print()
    print("== marks that share a group (rings 1 and 3) ==")
    pairs: Counter[tuple[str, str]] = Counter()
    for name, groups in (("ring 3", signs.RING3_GROUPS), ("ring 1", signs.RING1_GROUPS)):
        for group in groups:
            for first, second in zip(group, group[1:]):
                pairs[(first, second)] += 1

        print(f"{name}: " + " | ".join(" ".join(group) for group in groups))

    print("neighbours inside a group, in the order written: " + ", ".join(f"{a}-{b} {n}" for (a, b), n in pairs.most_common()))
    partners = defaultdict(set)
    for first, second in pairs:
        partners[first].add(second)
        partners[second].add(first)

    for sign, others in sorted(partners.items(), key=lambda pair: -len(pair[1])):
        print(f"   {sign:4s} stands next to: {' '.join(sorted(others))}")

    print("groups of the leaf column: " + " | ".join(f"{word}: {' '.join(group)}" for word, group in signs.COLUMN_GROUPS))


def row_places_used() -> None:
    print()
    print("== which places of the row the other rows use ==")
    for name in ("ring 3 marks", "ring 1 marks", "ring 4 singles", "leaf column"):
        row = signs.ROWS[name]
        places = [signs.PLACE.get(sign) for sign in row]
        on_row = [place for place in places if place]
        low = sum(place <= 9 for place in on_row)
        print(f"{name}: {' '.join(str(place) if place else '-' for place in places)}")
        print(f"   on the row {len(on_row)} of {len(row)}; places 1-9: {low}, places 10-17: {len(on_row) - low}; places never used: {sorted(set(range(1, 18)) - set(on_row))}")


def in_the_book() -> None:
    print()
    print("== the same signs in the book (raw EVA, all loci; f57v and f66r column left out) ==")
    glyph_count: Counter[str] = Counter()
    alone: Counter[str] = Counter()
    alone_where = defaultdict(Counter)
    first_in_line: Counter[str] = Counter()
    last_in_word: Counter[str] = Counter()
    first_in_word: Counter[str] = Counter()
    lines_seen = 0
    for name, page in label_pages.read().items():
        for line in page.lines:
            if name == "f57v" or (name == "f66r" and not line.kind.startswith("P")):
                continue

            for at, word in enumerate(line.words):
                glyphs = list(word) if isinstance(word, tuple) else GLYPHS.findall(word)
                glyph_count.update(glyphs)
                if not glyphs:
                    continue

                first_in_word[glyphs[0]] += 1
                last_in_word[glyphs[-1]] += 1
                if len(glyphs) == 1:
                    alone[glyphs[0]] += 1
                    alone_where[glyphs[0]][name] += 1

                if at == 0 and line.kind.startswith("P"):
                    first_in_line[glyphs[0]] += 1
                    lines_seen += 1

    total = sum(glyph_count.values())
    print(f"glyphs in all {total}, paragraph lines {lines_seen}")
    print(f"{'sign':5s} {'glyphs':>7s} {'share':>7s} {'alone':>6s} {'first in word':>14s} {'last in word':>13s} {'first in line':>14s}")
    for sign in ["o", "l", "d", "r", "v", "x", "k", "m", "f", "p", "t", "y", "c", "s", "sh", "a", "e", "ch", "q", "n", "i", "ii", "iii"]:
        print(f"{sign:5s} {glyph_count[sign]:7d} {100 * glyph_count[sign] / total:6.2f}% {alone[sign]:6d} {first_in_word[sign]:14d} {last_in_word[sign]:13d} {first_in_line[sign]:14d}")

    for sign in ("v", "x", "c"):
        print(f"{sign} alone stands on: " + ", ".join(f"{page} {count}" for page, count in alone_where[sign].most_common(12)))


if __name__ == "__main__":
    main()
