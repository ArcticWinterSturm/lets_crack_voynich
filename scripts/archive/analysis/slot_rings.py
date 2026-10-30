"""
The word as a row of small rings: how many places it has, which are tied, which keep their setting (RemoteFox, 2 Oct 2026)

A word is cut into ten places (beginning, bench, tall glyph, second bench, count of e, a or o, count of i, d,
closing glyph, y), every place with a rest position "-". Measured on the paragraph text of hands 1, 2, 3:
- the options of every place and their shares, and how much of the word the pattern covers,
- which places are tied inside the word (bits two places share, above the same values shuffled among the words
  of the page),
- which places keep their setting from one word to the next, and which place of a word says most about which
  place of the next word,
- the edges of the line: what the first word of a line and the last word of a line do in every place, against
  the words inside the line,
- whether the counts of e and of i move in steps between neighbouring words,
- on f49v: does the margin glyph name the place of the word that is busy in its line (the share of the words of
  the line that carry that glyph, against the other lines, glyphs permuted among the lines).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/slot_rings.py
"""

from __future__ import annotations

import re
import sys
import math
import random
import statistics
from collections import Counter
from label_pages import read
from column_f49v import read as read_column

PATTERN = re.compile(r"^(qo|o|q|d|y|s)?(ch|sh)?(ckh|cth|cph|cfh|k|t|p|f)?(ch|sh)?(e{1,3})?(o|a)?(i{1,3})?(d)?(n|r|l|m|s)?(y)?$")
PLACES = ("beginning", "bench", "tall", "bench 2", "e", "a/o", "i", "d", "closing", "y")
SHUFFLES = 20
SHARES = (0.005, 0.01, 0.02)
DISC = 17


def main() -> None:
    pages = read()
    if "pieces" in sys.argv[1:]:
        return parts(pages)
    for hand in "123":
        text = [[[cut(w) for w in line.words] for line in page.lines if line.kind.startswith("P") and line.words] for page in pages.values() if page.hand == hand]
        words = [w for page in text for line in page for w in line]
        fit = [w for w in words if w]
        print(f"\n  hand {hand}: {len(words)} words, {len(fit) / len(words):.1%} fit the pattern, {len(set(fit))} different settings")
        sizes = []
        for k, name in enumerate(PLACES):
            seen = Counter(w[k] for w in fit)
            sizes.append(sum(n / len(fit) >= 0.02 for n in seen.values()))
            print(f"     {name:<10} options above 2 %: {sizes[-1]}   bits {entropy(seen):.2f}   " + " ".join(f"{v} {n / len(fit):.0%}" for v, n in seen.most_common(6)))
        joint = entropy(Counter(fit))
        apart = sum(entropy(Counter(w[k] for w in fit)) for k in range(len(PLACES)))
        print(f"     bits of a word: {joint:.2f}; if the places were free of each other: {apart:.2f}; settings possible: {math.prod(sizes)}")
        rng = random.Random(1)
        inside = table(text, rng, lambda page: [(w, w) for line in page for w in line if w])
        print("     places tied inside the word (bits, the strongest):  " + "  ".join(f"{PLACES[a]}~{PLACES[b]} {v:.3f}" for v, a, b in sorted(((inside[a][b], a, b) for a in range(10) for b in range(a + 1, 10)), reverse=True)[:8]))
        across = table(text, rng, lambda page: [(a, b) for line in page for a, b in zip(line, line[1:]) if a and b])
        print("     place of a word -> place of the next word (bits, the strongest):  " + "  ".join(f"{PLACES[a]}->{PLACES[b]} {v:.3f}" for v, a, b in sorted(((across[a][b], a, b) for a in range(10) for b in range(10)), reverse=True)[:8]))
        print("     kept from word to word (same place):  " + "  ".join(f"{PLACES[k]} {across[k][k]:.3f}" for k in range(10)))
        for title, pick in (("first word of a line", lambda line: line[:1]), ("last word of a line", lambda line: line[-1:])):
            edge = [w for page in text for line in page if len(line) > 2 for w in pick(line) if w]
            middle = [w for page in text for line in page if len(line) > 2 for w in line[1:-1] if w]
            moved = []
            for k, name in enumerate(PLACES):
                a, b = Counter(w[k] for w in edge), Counter(w[k] for w in middle)
                top = max(set(a) | set(b), key=lambda v: abs(a[v] / len(edge) - b[v] / len(middle)))
                moved.append((abs(a[top] / len(edge) - b[top] / len(middle)), f"{name} {top}: {a[top] / len(edge):.0%} against {b[top] / len(middle):.0%}"))
            print(f"     {title}, against words inside ({len(edge)} words; {sum(1 for page in text for line in page if len(line) > 2 for w in pick(line) if not w)} do not fit):  " + "  ".join(t for _, t in sorted(moved, reverse=True)[:4]))
        for k, name in ((4, "e"), (6, "i")):
            pairs = [(len(a[k].strip("-")), len(b[k].strip("-"))) for page in text for line in page for a, b in zip(line, line[1:]) if a and b]
            step = sum(abs(a - b) == 1 for a, b in pairs) / len(pairs)
            same = sum(a == b for a, b in pairs) / len(pairs)
            mixed = []
            for _ in range(SHUFFLES):
                values = [b for _, b in pairs]
                rng.shuffle(values)
                mixed.append((sum(abs(a - b) == 1 for (a, _), b in zip(pairs, values)) / len(pairs), sum(a == b for (a, _), b in zip(pairs, values)) / len(pairs)))
            print(f"     count of {name} in neighbouring words: the same {same:.1%} (shuffled {statistics.mean(m[1] for m in mixed):.1%}), one apart {step:.1%} (shuffled {statistics.mean(m[0] for m in mixed):.1%})")
    margin()
    parts(pages)


def parts(pages: dict) -> None:
    for hands in ("1", "2", "3", "123"):
        text = [[three(w) for line in page.lines if line.kind.startswith("P") for w in map(cut, line.words) if w] for page in pages.values() if page.hand in hands]
        words = [w for page in text for w in page]
        print(f"\n  three parts, hand {hands}: {len(words)} words that fit, {len(set(words))} different settings")
        for k, name in ((0, "front piece"), (2, "back piece")):
            seen = Counter(w[k] for w in words)
            above = ", ".join(f"above {share:.1%}: {sum(n / len(words) >= share for n in seen.values())}" for share in SHARES)
            total, needed = 0, 0
            for _, n in seen.most_common():
                if total >= 0.9 * len(words):
                    break
                total, needed = total + n, needed + 1
            print(f"     {name}: {len(seen)} different, bits {entropy(seen):.2f}; {above}; cover 90 %: {needed}; the commonest {DISC} cover {sum(n for _, n in seen.most_common(DISC)) / len(words):.1%}")
            print("        " + "  ".join(f"{v or '-'} {n / len(words):.1%}" for v, n in seen.most_common(20)))
        seen = Counter(w[1] for w in words)
        print(f"     count of e: bits {entropy(seen):.2f}   " + "  ".join(f"{v or '-'} {n / len(words):.1%}" for v, n in seen.most_common()))
        apart = sum(entropy(Counter(w[k] for w in words)) for k in range(3))
        print(f"     bits of a word: {entropy(Counter(words)):.2f}; front + e + back if free of each other: {apart:.2f}")
        rng = random.Random(1)
        for a, b, name in ((0, 2, "front ~ back"), (0, 1, "front ~ e"), (1, 2, "e ~ back")):
            raw = mutual([(w[a], w[b]) for w in words])
            mixed = []
            for _ in range(SHUFFLES):
                dealt = []
                for page in text:
                    seconds = [w[b] for w in page]
                    rng.shuffle(seconds)
                    dealt += [(w[a], s) for w, s in zip(page, seconds)]
                mixed.append(mutual(dealt))
            print(f"     {name}: {raw:.3f} bits, shuffled inside the page {statistics.mean(mixed):.3f}, above it {raw - statistics.mean(mixed):.3f}")
    front, back = settings(pages)
    made = Counter(f + e + b for f in front for e in ("", "e", "ee") for b in back)
    print(f"\n  two discs of {DISC} and a counter of three, from hands 123")
    print("     front disc: " + " ".join(f or "-" for f in front))
    print("     back disc:  " + " ".join(b or "-" for b in back))
    print(f"     {DISC * 3 * DISC} settings write {len(made)} different words; {sum(n for n in made.values() if n > 1)} settings share their word with another setting")


def three(word: tuple[str, ...]) -> tuple[str, str, str]:
    return "".join(word[:4]).replace("-", ""), word[4].strip("-"), "".join(word[5:]).replace("-", "")


def settings(pages: dict | None = None) -> tuple[list[str], list[str]]:
    """
    The commonest front pieces and back pieces of the paragraph words of hands 1, 2 and 3, DISC of each.
    """
    words = [three(w) for page in (pages or read()).values() if page.hand in "123" for line in page.lines if line.kind.startswith("P") for w in map(cut, line.words) if w]
    return tuple([v for v, _ in Counter(w[k] for w in words).most_common(DISC)] for k in (0, 2))


def cut(word: tuple[str, ...]) -> tuple[str, ...] | None:
    found = PATTERN.match("".join(word))
    return tuple(g or "-" for g in found.groups()) if found else None


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(n / total * math.log2(n / total) for n in seen.values())


def mutual(pairs: list) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    total = len(pairs)
    return sum(n / total * math.log2(n * total / (left[a] * right[b])) for (a, b), n in joint.items())


def table(text: list, rng: random.Random, pairs_of) -> list[list[float]]:
    real = [[0.0] * 10 for _ in range(10)]
    pages = [pairs_of(page) for page in text]
    for a in range(10):
        for b in range(10):
            if a == b and all(x is y for page in pages[:1] for x, y in page[:5]):
                continue
            value = mutual([(x[a], y[b]) for page in pages for x, y in page])
            mixed = []
            for _ in range(3):
                dealt = []
                for page in pages:
                    seconds = [y[b] for _, y in page]
                    rng.shuffle(seconds)
                    dealt += [(x[a], s) for (x, _), s in zip(page, seconds)]
                mixed.append(mutual(dealt))
            real[a][b] = value - statistics.mean(mixed)
    return real


def margin() -> None:
    column, lines = read_column()
    place = {"p": "tall glyph", "o": "beginning", "r": "closing glyph", "y": "last place", "e": "count of e", "k": "tall glyph", "d": "d", "s": "closing glyph"}
    print(f"\n  f49v: does the line under a margin glyph carry that glyph in more of its words? ({len(lines)} lines)")
    rng = random.Random(1)

    def score(order: list[str]) -> float:
        values = []
        for glyph, line in zip(order, lines):
            if glyph not in place:
                continue
            marks = ("p", "f") if glyph == "p" else (glyph,)
            mine = sum(any(m in w for m in marks) for w in line) / len(line)
            rest = [sum(any(m in w for m in marks) for w in other) / len(other) for g, other in zip(order, lines) if g != glyph]
            values.append(mine - statistics.mean(rest))
        return statistics.mean(values)

    real = score(column)
    mixed = []
    for _ in range(5000):
        order = column[:]
        rng.shuffle(order)
        mixed.append(score(order))
    print(f"     share of the words of the line with the glyph, own line minus other lines: {real:+.3f}; glyphs permuted: {statistics.mean(mixed):+.3f}, as high in {sum(m >= real for m in mixed)} of 5000")
    for glyph in ("p", "o", "r", "y", "e"):
        marks = ("p", "f") if glyph == "p" else (glyph,)
        mine = [sum(any(m in w for m in marks) for w in line) / len(line) for g, line in zip(column, lines) if g == glyph]
        rest = [sum(any(m in w for m in marks) for w in line) / len(line) for g, line in zip(column, lines) if g != glyph]
        print(f"     {glyph} ({place[glyph]}): lines under it {statistics.mean(mine):.0%} of words with the glyph, other lines {statistics.mean(rest):.0%}")


if __name__ == "__main__":
    main()
