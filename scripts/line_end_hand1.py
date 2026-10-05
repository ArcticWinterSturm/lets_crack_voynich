"""
Why does the family of words in r, l and m shrink at the end of a line in hand 1? (RemoteFox, 5 Oct 2026)

In FAKTA A30 the family of forms in r, l and m weighs the same at the end of a line as inside for hands 2 and 3
(252 / 249 and 229 / 222 words per 1000) and less for hand 1 (232 / 320). Four parts:

family   The families of A30 (stems whose form in r or l stands inside lines FLOOR times and more; cleaned
         corpus, free variants merged, lines of line_end_shift.text_lines) split by the glyph in front of the
         final one: a, o, other. Words per 1000 at the last place and before it, and the ratio. Then the
         standardization: the words of one hand before the end of the line, with the ratios (last over before)
         of another hand for a, o and other. If hand 1 shrinks only because its family is made of words in ol
         and or, its words with the ratios of hands 2 and 3 must shrink as well.
endings  What stands at the end of a line instead: words per 1000 by the end of the word (ol or or, al or ar,
         am or om, dy, ey, edy, aiin or ain, ...), last / before the last / inside, for hands 1, 2, 3; z
         against the words shuffled inside the line.
splits   Four classes (o and r or l; the same without the words that begin with ch or sh, which are rare at
         the end of a line whatever they end in; a and r, l or m; any r, l or m) at the last place against the
         places before it, for groups of lines: hand with language and kind of page (herbal, pharmacy; hand 3
         writing language A; hand 2 on herbal pages), lines broken by a drawing or not, short and long lines
         (words; glyphs over the median of the page), lines that close a paragraph. Groups of at least LEAST
         lines; z against the words shuffled inside the line.
words    The words hand 1 ends its lines with most, and the words that go missing there most (expected at
         least EXPECTED times at the end from their rate before it).

Endings, splits and words read the text of paragraphs as transcribed (not merged) with the extra glyphs taken
off (line_end_y.read_lines); lines of at least six words, in the first three parts without the lines that open
a paragraph, as in A30. Labels are not in it: they are not text of paragraphs.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_end_hand1.py > line_end_hand1_run.txt
"""

from __future__ import annotations

import re
import random
import statistics
from typing import Callable
from collections import Counter
from line_end_m import distance
from line_end_y import TextLine
from line_end_y import read_lines
from line_end_shift import text_lines

HANDS = ("1", "2", "3")
FLOOR = 5
SHUFFLES = 100
LEAST = 40
LEAST_WORDS = 6
EXPECTED = 4
SHORT = 0.85
SHOWN = 16
PLACES = ("last", "before the last", "inside")
FRONTS = ("a", "o", "other")
ENDINGS = (
    ("ol, or", r"o[lr]$"),
    ("al, ar", r"a[lr]$"),
    ("am, om", r"[ao]m$"),
    ("other l, r, m", r"[lrm]$"),
    ("ly, ry", r"[lr]y$"),
    ("edy", r"edy$"),
    ("dy", r"dy$"),
    ("ey", r"ey$"),
    ("other y", r"y$"),
    ("aiin, ain", r"ai+n$"),
    ("other n", r"n$"),
    ("s", r"s$"),
    ("d", r"d$"),
    ("o", r"o$"),
    ("other", r""),
)
CLASSES = {"o and r or l": r"o[lr]$", "the same, no ch or sh in front": r"^(?![cs]h).*o[lr]$", "a and r, l or m": r"a[lrm]$", "any r, l or m": r"[lrm]$"}


def main() -> None:
    family()
    lines = [line for line in read_lines() if len(line.words) >= LEAST_WORDS]
    inner = [line for line in lines if not line.tokens[0].opens]
    endings(inner)
    splits(inner)
    words(lines)


def family() -> None:
    print("FAMILY: the families of A30 by the glyph in front of the final r, l or m; words per 1000, last word / the words inside (ratio); share of the family inside")
    inside, ratios = {}, {}
    for hand in HANDS:
        lines = text_lines(hand)
        within = Counter(word for line in lines for word in line[:-1])
        stems = {word[:-1] for word, n in within.items() if n >= FLOOR and word[-1] in ("r", "l") and len(word) > 1}
        last, rest = Counter(), Counter()
        for line in lines:
            for k, word in enumerate(line):
                if word[:-1] in stems and word[-1] in ("r", "l", "m") and k != len(line) - 2:
                    (last if k == len(line) - 1 else rest)[word[-2] if word[-2] in FRONTS else "other"] += 1

        ends, places = len(lines), sum(len(line) - 2 for line in lines)
        inside[hand] = {front: 1000 * rest[front] / places for front in FRONTS}
        ratios[hand] = {front: (last[front] / ends) / (rest[front] / places) for front in FRONTS}
        whole = sum(inside[hand].values())
        print(f"  hand {hand}: {len(stems)} families, all {1000 * sum(last.values()) / ends:.0f} / {whole:.0f} ({sum(last.values()) / ends / whole * 1000:.2f})   " + "   ".join(f"{front}: {1000 * last[front] / ends:.0f} / {inside[hand][front]:.0f} ({ratios[hand][front]:.2f}), {inside[hand][front] / whole:.0%}" for front in FRONTS))

    print("  standardized: the family of one hand inside the line with the ratios of another hand; the weight at the end it gives, over the weight inside")
    for hand in HANDS:
        whole = sum(inside[hand].values())
        print(f"    words of hand {hand}: " + ", ".join(f"ratios of hand {other} {sum(inside[hand][front] * ratios[other][front] for front in FRONTS) / whole:.2f}" for other in HANDS))


def endings(lines: list[TextLine]) -> None:
    print("\n\nENDINGS: words per 1000 by the end of the word, last / before the last / inside (z of the last place against the words shuffled inside the line)")
    rng = random.Random("endings")
    for hand in HANDS:
        group = [line.words for line in lines if line.hand == hand]
        real = ending_rates(group)
        nulls = [ending_rates([rng.sample(line, len(line)) for line in group]) for _ in range(SHUFFLES)]
        print(f"\n  hand {hand}: {len(group)} lines")
        for name, _ in ENDINGS:
            print(f"    {name:<14}" + " / ".join(f"{real[name, place]:>6.1f}" for place in PLACES) + f"   ({distance(real[name, 'last'], [null[name, 'last'] for null in nulls]):>+6.1f})")


def ending_of(word: str) -> str:
    return next(name for name, pattern in ENDINGS if re.search(pattern, word))


def ending_rates(lines: list[list[str]]) -> dict[tuple[str, str], float]:
    seen, places = Counter(), Counter()
    for line in lines:
        for k, word in enumerate(line):
            place = "last" if k == len(line) - 1 else "before the last" if k == len(line) - 2 else "inside"
            places[place] += 1
            seen[ending_of(word), place] += 1
    return {(name, place): 1000 * seen[name, place] / places[place] for name, _ in ENDINGS for place in PLACES}


def splits(lines: list[TextLine]) -> None:
    by_page: dict[str, list[int]] = {}
    for line in lines:
        if not line.closing and not line.broken:
            by_page.setdefault(line.page, []).append(line.glyphs)

    median = {page: statistics.median(sizes) for page, sizes in by_page.items()}
    relative = lambda line: line.glyphs / median[line.page] if line.page in median else 1.0
    groups: dict[str, Callable[[TextLine], bool]] = {
        "hand 1": lambda line: line.hand == "1",
        "hand 1, herbal": lambda line: line.hand == "1" and line.picture == "H",
        "hand 1, pharmacy": lambda line: line.hand == "1" and line.picture == "P",
        "hand 1, broken by a drawing": lambda line: line.hand == "1" and line.broken,
        "hand 1, not broken": lambda line: line.hand == "1" and not line.broken,
        "hand 1, 6 or 7 words": lambda line: line.hand == "1" and len(line.words) <= 7,
        "hand 1, 8 or 9 words": lambda line: line.hand == "1" and 8 <= len(line.words) <= 9,
        "hand 1, 10 words and more": lambda line: line.hand == "1" and len(line.words) >= 10,
        f"hand 1, under {SHORT} of the page": lambda line: line.hand == "1" and not line.broken and relative(line) < SHORT,
        "hand 1, a full line": lambda line: line.hand == "1" and not line.broken and relative(line) >= 1,
        "hand 1, closes a paragraph": lambda line: line.hand == "1" and line.closing,
        "hand 1, does not close": lambda line: line.hand == "1" and not line.closing,
        "hand 3, language A": lambda line: line.hand == "3" and line.language == "A",
        "hand 3, language B": lambda line: line.hand == "3" and line.language == "B",
        "hand 2, herbal": lambda line: line.hand == "2" and line.picture == "H",
        "hand 2, baths": lambda line: line.hand == "2" and line.picture == "B",
        "hand 2, broken by a drawing": lambda line: line.hand == "2" and line.broken,
        "hand 2, closes a paragraph": lambda line: line.hand == "2" and line.closing,
        "hand 3, closes a paragraph": lambda line: line.hand == "3" and line.closing,
    }
    print(f"\n\nSPLITS: words per 1000, last word / the words before it, ratio (z of the last word against the words shuffled inside the line); groups of at least {LEAST} lines")
    print(f"  {'':<30}{'lines':>6}   " + "".join(f"{name:^36}" for name in CLASSES))
    rng = random.Random("splits")
    for name, test in groups.items():
        group = [line.words for line in lines if test(line)]
        if len(group) < LEAST:
            print(f"  {name:<30}{len(group):>6}   too few lines")
            continue

        real = class_rates(group)
        nulls = [class_rates([rng.sample(line, len(line)) for line in group]) for _ in range(SHUFFLES)]
        cells = [f"{real[kind][0]:>6.0f} / {real[kind][1]:>4.0f}  {real[kind][0] / max(real[kind][1], 1e-9):>4.2f} ({distance(real[kind][0], [null[kind][0] for null in nulls]):>+5.1f})   " for kind in CLASSES]
        print(f"  {name:<30}{len(group):>6}   " + "".join(f"{cell:^36}" for cell in cells))


def class_rates(lines: list[list[str]]) -> dict[str, tuple[float, float]]:
    rest = sum(len(line) - 1 for line in lines)
    return {kind: (1000 * sum(bool(re.search(pattern, line[-1])) for line in lines) / len(lines), 1000 * sum(bool(re.search(pattern, word)) for line in lines for word in line[:-1]) / rest) for kind, pattern in CLASSES.items()}


def words(lines: list[TextLine]) -> None:
    print("\n\nWORDS: count at the end of a line and the count expected there from the rate before the end; all lines of at least six words")
    for hands in ("1", "23"):
        group = [line.words for line in lines if line.hand in hands]
        last = Counter(line[-1] for line in group)
        rest = Counter(word for line in group for word in line[:-1])
        scale = len(group) / sum(rest.values())
        print(f"  hands {hands}: {len(group)} lines")
        print("    ends lines most: " + ", ".join(f"{word} {n} ({rest[word] * scale:.0f})" for word, n in last.most_common(SHOWN)))
        missing = sorted((word for word, n in rest.items() if n * scale >= EXPECTED), key=lambda word: last[word] / (rest[word] * scale))
        print("    missing most:    " + ", ".join(f"{word} {last[word]} ({rest[word] * scale:.0f})" for word in missing[:SHOWN]))


if __name__ == "__main__":
    main()
