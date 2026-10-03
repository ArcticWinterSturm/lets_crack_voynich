"""
Is the column of glyphs in the margin of f49v the line-opening letter written apart? (T5 of mechanismus.md, 2 Oct 2026)

On f49v one glyph stands before every line. Elsewhere the first word of a line often carries a letter more
(y, d, s, o before a common word; FAKTA E13, E14). If the column were that letter moved into the margin, the
lines of f49v would open without it. Counted for every herbal page of hand 1 with ten lines or more: the share
of lines whose first word, with its first glyph taken off, is a word of the same hand found inside lines; and
the share of lines opening with y, d or s. f49v is placed among the pages. The same for f76r and f66r, which
have a column too, among the pages of their hands.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/margin_key.py
"""

from __future__ import annotations

from collections import Counter
from label_pages import read

MARKS = ("y", "d", "s")
COLUMNS = ("f49v", "f76r", "f66r")


def main() -> None:
    pages = read()
    for name in COLUMNS:
        page = pages[name]
        column = [w for line in page.lines if line.kind.startswith("L") for w in line.words]
        print(f"\n  {name}, hand {page.hand}, section {page.section}: column of {len(column)} glyphs: {' '.join(''.join(w) for w in column)}")
        print(f"     glyphs of the column: {dict(Counter(''.join(w) for w in column).most_common())}")
        mates = [p for p in pages.values() if p.hand == page.hand and len(text_lines(p)) >= 10]
        inside = Counter(w for p in mates for line in text_lines(p) for w in line[1:])
        rows = {p.name: measure(p, inside) for p in mates}
        for k, title in enumerate(("first word = letter + a known word", "line opens with y, d or s", "line opens with a glyph of the column of f49v (f o r y e k s p d)")):
            values = sorted(r[k] for r in rows.values())
            mine = rows[name][k]
            print(f"     {title}: {mine:.0%}; pages of the hand: lowest {values[0]:.0%}, median {values[len(values) // 2]:.0%}, highest {values[-1]:.0%}; pages at or under {name}: {sum(v <= mine for v in values)} of {len(values)}")
        firsts = Counter(line[0][0] for line in text_lines(page))
        print(f"     first glyphs of its lines: {dict(firsts.most_common())}")
        if name == "f49v":
            keyed = [(''.join(c), line) for c, line in zip(column, text_lines(page))]
            same = sum(c == line[0][0] for c, line in keyed)
            print(f"     margin glyph = first glyph of its line: {same} of {len(keyed)}")
            for glyph in ("y", "e", "o", "p"):
                print(f"     lines under {glyph}: " + " | ".join(" ".join("".join(w) for w in line[:3]) for c, line in keyed if c == glyph))


def text_lines(page) -> list[list[tuple[str, ...]]]:
    return [line.words for line in page.lines if line.kind.startswith("P") and line.words]


def measure(page, inside: Counter) -> tuple[float, float, float]:
    lines = text_lines(page)
    extra = sum(len(line[0]) > 2 and inside[line[0][1:]] >= 3 and inside[line[0]] < inside[line[0][1:]] for line in lines)
    marks = sum(line[0][0] in MARKS for line in lines)
    column = sum(line[0][0] in "forykespd" for line in lines)
    return extra / len(lines), marks / len(lines), column / len(lines)


if __name__ == "__main__":
    main()
