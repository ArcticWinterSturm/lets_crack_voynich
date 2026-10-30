"""
Do the first letters of lines spell an alphabet or a numbering? (RemoteFox, 2 Oct 2026)

Paragraph text only; a paragraph starts at the <%> mark of the transliteration. For every line the first
glyph of its first word.
1. The columns themselves for a few pages (one string per paragraph), to look at.
2. Which glyph stands first on which line of the paragraph (1st, 2nd, 3rd, 4th, 5th and later).
3. Numbering check A: a numbering or an alphabet does not repeat a mark inside one list. Share of adjacent
   lines with the same first glyph, and mean number of different first glyphs in a paragraph of 6 or more
   lines, against the same lines shuffled across the whole text (lines 2+ only, the first line is special).
4. Numbering check B: does the column have an order? Held-out bits the first glyph of the previous line adds
   to the first glyph of this line (lines 2+), against the lines shuffled inside the paragraph.
5. The same glyphs inside the line (words 2+), to see which glyphs are line-initial things.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_initials.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from collections import Counter
from q_marker import PAGE_HEADER
from ending_channel import gain

SHOW = ("f3r", "f10r", "f39r", "f44v", "f75r", "f78r", "f103r", "f108r", "f111r", "f114r")
SHUFFLES = 200


def main() -> None:
    rng = random.Random(61)
    paragraphs = read()
    print("  1. first glyphs of lines, top to bottom; one group per paragraph")
    for page in SHOW:
        print(f"     {page:<7}" + "   ".join(" ".join(g for g, _ in p) for name, _, p in paragraphs if name == page))

    print("\n  2. share of lines starting with the glyph, by line of the paragraph")
    slots = ("1st", "2nd", "3rd", "4th", "5th+", "last", "inside the line")
    counts = {s: Counter() for s in slots}
    for _, _, p in paragraphs:
        for i, (g, rest) in enumerate(p):
            counts[slots[min(i, 4)]][g] += 1
            if i == len(p) - 1 and i > 0:
                counts["last"][g] += 1
            counts["inside the line"].update(rest)
    glyphs = [g for g, _ in sum(counts.values(), Counter()).most_common(16)]
    print(f"     {'':<17}" + "".join(f"{g:>6}" for g in glyphs))
    for s in slots:
        total = sum(counts[s].values())
        print(f"     {s:<17}" + "".join(f"{counts[s][g] / total:>6.0%}" for g in glyphs) + f"   ({total})")

    for language in ("A", "B"):
        columns = [[g for g, _ in p[1:]] for _, lang, p in paragraphs if lang == language and len(p) >= 3]
        pool = [g for c in columns for g in c]
        observed = measures(columns)
        nulls = []
        for _ in range(SHUFFLES):
            rng.shuffle(pool)
            it = iter(pool)
            nulls.append(measures([[next(it) for _ in c] for c in columns]))
        print(f"\n  3. language {language}, lines 2+ of {len(columns)} paragraphs ({len(pool)} lines)")
        for k, label in enumerate(("adjacent lines with the same first glyph", "different first glyphs in a paragraph of 6+ lines")):
            column = sorted(n[k] for n in nulls)
            print(f"     {label:<52} {observed[k]:.3f}; shuffled across the text: {statistics.fmean(column):.3f} (95 % of shuffles {column[5]:.3f}–{column[-6]:.3f})")
        inside = [gain([rng.sample(c, len(c)) for c in columns], 1) for _ in range(20)]
        print(f"  4. bits the previous line's first glyph adds: {gain(columns, 1):.3f}; shuffled inside the paragraph: {statistics.fmean(inside):.3f} (range {min(inside):.3f} to {max(inside):.3f})")


def measures(columns: list[list[str]]) -> tuple[float, float]:
    pairs = [(a, b) for c in columns for a, b in zip(c, c[1:])]
    long = [len(set(c[:8])) for c in columns if len(c) >= 6]
    return sum(a == b for a, b in pairs) / len(pairs), statistics.fmean(long)


def read() -> list[tuple[str, str, list[tuple[str, list[str]]]]]:
    paragraphs = []
    language = page = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page, language = header.group(1), dict(PAGE_VAR.findall(header.group(2))).get("L")
            paragraphs.append((page, language, []))
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue
        words = [GLYPHS.findall(w) for w in tokenize(locus.group(6)) if "?" not in w]
        words = [w for w in words if w]
        if not words:
            continue
        if "<%>" in locus.group(6) and paragraphs[-1][2]:
            paragraphs.append((page, language, []))
        paragraphs[-1][2].append((words[0][0], [w[0] for w in words[1:]]))
    return [p for p in paragraphs if p[2]]


if __name__ == "__main__":
    main()
