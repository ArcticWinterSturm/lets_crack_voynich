"""
The extra letter in front of the first word of a line, taken apart from the word under it. (RemoteFox, 2 Oct 2026)

A word is read as "letter + base" when the word without its first glyph is more frequent inside lines
(positions 2+) than the whole word is, and occurs there at least MIN_BASE times. The same criterion applied
to words inside lines says how often such a reading arises by chance.

1. Share of words read as letter + base: first word of the 1st / 2nd / later lines of a paragraph, last
   word, words inside the line; by language.
2. Which letters, on which line of the paragraph, and in front of which base beginnings.
3. Vertical rule taken apart (lines 2+ of a paragraph): adjacent lines with the same extra letter (both
   have one), the same first glyph of the base, the same first glyph of the whole word; each against the
   lines shuffled across the text.
4. What the extra letter follows: bits added by (a) the first glyph of the line above, (b) the last glyph
   of the line above, (c) the first glyph of its own base; held out, against the same shuffled.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/extra_letter.py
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
from part_attention import gain

MIN_BASE = 3
SHUFFLES = 300
NONE = "-"

Word = tuple[str, ...]


def main() -> None:
    rng = random.Random(67)
    paragraphs = read()
    inside = Counter(w for _, p in paragraphs for line in p for w in line[1:])

    def extra(word: Word, own: int = 0) -> str:
        base = word[1:]
        return word[0] if len(word) > 2 and inside[base] >= MIN_BASE and inside[base] > inside[word] - own else NONE

    print("  1. share of words read as letter + base")
    for language in ("A", "B"):
        groups = {"1st line, first word": [], "2nd line, first word": [], "later lines, first word": [], "last word of a line": [], "inside the line": []}
        for lang, p in paragraphs:
            if lang != language:
                continue
            for i, line in enumerate(p):
                groups[("1st line, first word", "2nd line, first word", "later lines, first word")[min(i, 2)]].append(extra(line[0]))
                if len(line) > 2:
                    groups["last word of a line"].append(extra(line[-1], 1))
                    groups["inside the line"] += [extra(w, 1) for w in line[1:-1]]
        print(f"     language {language}: " + "; ".join(f"{name} {sum(e != NONE for e in values) / len(values):.0%} ({len(values)})" for name, values in groups.items()))

    print("\n  2. which letter (share among words read as letter + base)")
    slots = {"1st line": Counter(), "2nd line": Counter(), "later lines": Counter(), "inside the line": Counter()}
    before = {}
    for _, p in paragraphs:
        for i, line in enumerate(p):
            e = extra(line[0])
            if e != NONE:
                slots[("1st line", "2nd line", "later lines")[min(i, 2)]][e] += 1
                if i > 0:
                    before.setdefault(line[0][1], Counter())[e] += 1
            for w in line[1:]:
                if extra(w, 1) != NONE:
                    slots["inside the line"][w[0]] += 1
    letters = [g for g, _ in sum(slots.values(), Counter()).most_common(12)]
    print(f"     {'':<18}" + "".join(f"{g:>6}" for g in letters))
    for name, counts in slots.items():
        print(f"     {name:<18}" + "".join(f"{counts[g] / sum(counts.values()):>6.0%}" for g in letters) + f"   ({sum(counts.values())})")
    print("     by the first glyph of the base (lines 2+):")
    for start, counts in sorted(before.items(), key=lambda kv: -sum(kv[1].values()))[:8]:
        print(f"     {'before ' + start:<18}" + "".join(f"{counts[g] / sum(counts.values()):>6.0%}" for g in letters) + f"   ({sum(counts.values())})")

    for language in ("A", "B"):
        rows = []
        for lang, p in paragraphs:
            if lang != language or len(p) < 3:
                continue
            column = []
            for i in range(1, len(p)):
                word = p[i][0]
                e = extra(word)
                base = word[1:] if e != NONE else word
                column.append((e, base[0], word[0], p[i - 1][0][0], p[i - 1][-1][-1]))
            rows.append(column)
        print(f"\n  3. language {language}: adjacent lines (lines 2+ of {len(rows)} paragraphs), share with the same …")
        tests = (
            ("extra letter (both lines have one)", lambda a, b: None if NONE in (a[0], b[0]) else a[0] == b[0]),
            ("having or not having an extra letter", lambda a, b: (a[0] == NONE) == (b[0] == NONE)),
            ("first glyph of the base", lambda a, b: a[1] == b[1]),
            ("first glyph of the base, neither line has a letter", lambda a, b: None if (a[0], b[0]) != (NONE, NONE) else a[1] == b[1]),
            ("first glyph of the whole word", lambda a, b: a[2] == b[2]),
        )
        flat = [r for column in rows for r in column]
        for label, test in tests:
            observed = rate(rows, test)
            nulls = []
            for _ in range(SHUFFLES):
                rng.shuffle(flat)
                it = iter(flat)
                nulls.append(rate([[next(it) for _ in column] for column in rows], test))
            nulls.sort()
            print(f"     {label:<52} {observed[0]:.3f} ({observed[1]} pairs); shuffled {statistics.fmean(n[0] for n in nulls):.3f} (95 % {nulls[7][0]:.3f}–{nulls[-8][0]:.3f})")

        print(f"  4. language {language}: held-out bits added to the extra letter (or its absence) by …")
        for label, index in (("first glyph of the line above", 3), ("last glyph of the line above", 4), ("first glyph of its own base", 1)):
            pairs = [[(r[index], r[0]) for r in column] for column in rows]
            train = [x for column in pairs[::2] for x in column]
            test = [x for column in pairs[1::2] for x in column]
            null = []
            for _ in range(20):
                targets = [t for _, t in train + test]
                rng.shuffle(targets)
                mixed = [(c, t) for (c, _), t in zip(train + test, targets)]
                null.append(gain(mixed[: len(train)], mixed[len(train) :]))
            print(f"     {label:<34} {gain(train, test):.3f}; shuffled {statistics.fmean(null):.3f} (max {max(null):.3f})")


def rate(rows: list[list[tuple]], test) -> tuple[float, int]:
    results = [r for column in rows for a, b in zip(column, column[1:]) if (r := test(a, b)) is not None]
    return sum(results) / max(len(results), 1), len(results)


def read() -> list[tuple[str, list[list[Word]]]]:
    paragraphs = []
    language = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            language = dict(PAGE_VAR.findall(header.group(2))).get("L")
            paragraphs.append((language, []))
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue
        words = [tuple(GLYPHS.findall(w)) for w in tokenize(locus.group(6)) if "?" not in w]
        words = [w for w in words if w]
        if not words:
            continue
        if "<%>" in locus.group(6) and paragraphs[-1][1]:
            paragraphs.append((language, []))
        paragraphs[-1][1].append(words)
    return [p for p in paragraphs if p[1]]


if __name__ == "__main__":
    main()
