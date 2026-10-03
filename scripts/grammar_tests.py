"""
Two tests proposed by the grammar synthesis (docs/gramatika/SYNTEZA.md, 2 Oct 2026).

T2. Hand 1 writes "chol daiin" far more often than "daiin chol". Is that the word chol, the glyph it ends
with, or the place in the line? Only inner positions of a line (neither word first nor last). For daiin and
the other frequent second words: X before it against X after it, for X = chol, for the other words ending in
-ol, for all words by their last glyph. Control: the same counts with the inner words of every line shuffled.

T1. Is the shape of a label only the shape of a word with nothing after it? In the bath section (hand 2):
cores, beginnings and endings of one-word labels, of the last words of lines and of inner words.

T2b. The same pair counts when words are shuffled only among places at the same fifth of the line (keeps the
drift of daiin towards the line end).

T7. Do the words shaped like labels behave as content words? Word types of hands 2 and 3 with 5 to 60
occurrences, by class (core with a gallows; begins with ch or sh and has no gallows; no core; the rest): on
how many pages the type stands against the number expected if its occurrences fell on pages at random
(below 1 = the word keeps to few pages), and the share of types found among labels.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/grammar_tests.py
"""

from __future__ import annotations

import random
from collections import Counter
from label_pages import read
from word_parts import parts

SHUFFLES = 200


def main() -> None:
    pages = read()
    order(pages)
    placed(pages)
    labels(pages)
    spread(pages)


def order(pages: dict) -> None:
    inner = [line.words[1:-1] for page in pages.values() if page.hand == "1" for line in page.lines if line.kind.startswith("P") and len(line.words) > 3]
    words = Counter("".join(w) for line in inner for w in line)
    print(f"  T2, hand 1, inner positions: {sum(words.values())} words in {len(inner)} lines")
    for anchor in ("daiin", "chol", "chor", "dain", "shol"):
        print(f"\n   around {anchor} ({words[anchor]} inner occurrences): X before it / X after it, in brackets the mean of {SHUFFLES} shuffles of the inner words")
        groups = {"chol": lambda w: w == "chol", "chor": lambda w: w == "chor", "other -ol": lambda w: w.endswith("ol") and w != "chol", "other -or": lambda w: w.endswith("or") and w != "chor", "ends -l": lambda w: w.endswith("l"), "ends -r": lambda w: w.endswith("r"), "ends -y": lambda w: w.endswith("y"), "ends -n": lambda w: w.endswith("n"), "starts ch": lambda w: w.startswith("ch"), "starts ch, not chol/chor": lambda w: w.startswith("ch") and w not in ("chol", "chor"), "any": lambda w: True}
        real = count(inner, anchor, groups)
        rng = random.Random(3)
        mixed = Counter()
        for _ in range(SHUFFLES):
            lines = [rng.sample(line, len(line)) for line in inner]
            for key, value in count(lines, anchor, groups).items():
                mixed[key] += value / SHUFFLES
        for name in groups:
            if name == anchor:
                continue
            before, after = real[(name, "before")], real[(name, "after")]
            share = before / (before + after) if before + after else float("nan")
            print(f"     {name:<26}{before:>5} /{after:>4}   share before {share:.2f}   ({mixed[(name, 'before')]:.1f} / {mixed[(name, 'after')]:.1f})")


def placed(pages: dict) -> None:
    lines = [line.words[1:-1] for page in pages.values() if page.hand == "1" for line in page.lines if line.kind.startswith("P") and len(line.words) > 3]
    slots = [(n, i, min(4, 5 * i // len(line))) for n, line in enumerate(lines) for i in range(len(line))]
    rng = random.Random(5)
    print(f"\n  T2b, hand 1, inner positions, pairs kept in their fifth of the line: real / mean of {SHUFFLES} shuffles")
    pairs = (("chol", "daiin"), ("daiin", "chol"), ("-l", "daiin"), ("daiin", "-l"), ("chol", "-n"), ("-n", "chol"))
    real = adjacent([["".join(w) for w in line] for line in lines], pairs)
    mixed = Counter()
    for _ in range(SHUFFLES):
        copy = [["".join(w) for w in line] for line in lines]
        for fifth in range(5):
            cells = [(n, i) for n, i, f in slots if f == fifth]
            words = [copy[n][i] for n, i in cells]
            rng.shuffle(words)
            for (n, i), word in zip(cells, words):
                copy[n][i] = word
        for key, value in adjacent(copy, pairs).items():
            mixed[key] += value / SHUFFLES
    for pair in pairs:
        print(f"     {pair[0]:>6} {pair[1]:<7}{real[pair]:>5}   {mixed[pair]:.1f}")


def adjacent(lines: list, pairs: tuple) -> Counter:
    out = Counter()
    for line in lines:
        for a, b in zip(line, line[1:]):
            for x, y in pairs:
                if (a == x or (x[0] == "-" and a.endswith(x[1:]))) and (b == y or (y[0] == "-" and b.endswith(y[1:]))):
                    out[(x, y)] += 1
    return out


def spread(pages: dict) -> None:
    gallows = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
    text = {name: [w for line in page.lines if line.kind.startswith("P") for w in line.words] for name, page in pages.items() if page.hand in ("2", "3")}
    text = {name: words for name, words in text.items() if len(words) > 50}
    label_types = {line.words[0] for page in pages.values() for line in page.lines if line.kind.startswith("L") and len(line.words) == 1}
    total = sum(len(words) for words in text.values())
    counts = Counter(w for words in text.values() for w in words)
    where = {}
    for name, words in text.items():
        for w in set(words):
            where.setdefault(w, set()).add(name)
    rows = {}
    for word, n in counts.items():
        if not 5 <= n <= 60:
            continue
        expected = sum(1 - (1 - len(words) / total) ** n for words in text.values())
        core = parts(word)[1]
        if any(g in word for g in gallows):
            kind = "core with a gallows"
        elif word[0] in ("ch", "sh"):
            kind = "begins ch or sh, no gallows"
        elif not core:
            kind = "no core"
        else:
            kind = "the rest"
        rows.setdefault(kind, []).append((len(where[word]) / expected, word in label_types, n))
    print(f"\n  T7, hands 2 and 3, {len(text)} pages: word types with 5-60 occurrences; pages found / pages expected at random (median, 25 %, 75 %), share of types that also stand as a label, median count")
    for kind, values in sorted(rows.items(), key=lambda item: -len(item[1])):
        ratios = sorted(v[0] for v in values)
        counts_sorted = sorted(v[2] for v in values)
        print(f"     {kind:<30}{len(values):>5} types   {ratios[len(ratios) // 2]:.2f} ({ratios[len(ratios) // 4]:.2f}, {ratios[3 * len(ratios) // 4]:.2f})   labels {sum(v[1] for v in values) / len(values):.0%}   count {counts_sorted[len(counts_sorted) // 2]}")


def count(lines: list, anchor: str, groups: dict) -> Counter:
    out = Counter()
    for line in lines:
        text = ["".join(w) for w in line]
        for i, word in enumerate(text):
            if word != anchor:
                continue
            for name, test in groups.items():
                if i > 0 and test(text[i - 1]):
                    out[(name, "before")] += 1
                if i + 1 < len(text) and test(text[i + 1]):
                    out[(name, "after")] += 1
    return out


def labels(pages: dict) -> None:
    kinds = {"one-word labels": [], "last word of a line": [], "inner word": []}
    for page in pages.values():
        if page.section != "B":
            continue
        for line in page.lines:
            if line.kind.startswith("L") and len(line.words) == 1 and len(line.words[0]) > 1:
                kinds["one-word labels"].append(line.words[0])
            elif line.kind.startswith("P") and len(line.words) > 3:
                kinds["last word of a line"].append(line.words[-1])
                kinds["inner word"] += line.words[1:-1]
    print("\n  T1, bath section: shares in % (one-word labels / last word of a line / inner word); counts " + " / ".join(str(len(v)) for v in kinds.values()))
    split = {name: [parts(w) for w in words] for name, words in kinds.items()}
    for title, index in (("beginning", 0), ("core", 1), ("ending", 2)):
        counts = {name: Counter("".join(p[index]) or "-" for p in rows) for name, rows in split.items()}
        top = [value for value, _ in sum(counts.values(), Counter()).most_common(12)]
        for value in sorted(top, key=lambda v: -counts["one-word labels"][v]):
            print(f"     {title:<10}{value:<8}" + "".join(f"{100 * counts[name][value] / len(split[name]):>7.1f}" for name in kinds))
    for name, test in (("has a gallows (k t p f)", lambda w: any(g in ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh") for g in w)), ("starts ch or sh", lambda w: w[0] in ("ch", "sh")), ("starts d", lambda w: w[0] == "d")):
        print(f"     {name:<28}" + "".join(f"{100 * sum(test(w) for w in words) / len(words):>7.1f}" for words in kinds.values()))


if __name__ == "__main__":
    main()
