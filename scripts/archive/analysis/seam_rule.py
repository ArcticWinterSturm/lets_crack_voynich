"""
How strict is the rule on the seam between words? (RemoteFox: "is it always, is it significant, how often?")

1. For every final glyph of the previous word: how often it occurs and what the next word starts with
   (share and lift over the overall share), inside lines only.
2. How well the start of a word can be guessed: its first glyph, and for stems beginning with a gallows the
   prefix form (bare / o- / qo-). Predictors are added one by one; a lookup table is learned on even pages
   and tested on odd pages (with back-off to the shorter context). A strict rule would approach 100 %.
3. The same first-glyph guess from the last letter in every period text (lines of 10 words) for scale.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_rule.py
"""

from __future__ import annotations

import statistics
from pathlib import Path
from collections import Counter
from pages import voynich_pages
from word_parts import split
from lm_gain import read_text
from collections import defaultdict
from order_null import split as split_gallows

Word = tuple[str, ...]


def main() -> None:
    pages = voynich_pages()
    for language in ("B", "A"):
        group = [p for p in pages if p.language == language]
        print(f"\n=== Voynich {language}")
        pairs = [(a, b) for p in group for line in p.lines for a, b in zip(line, line[1:])]
        report_table(pairs)
        report_guess(group)
    accuracy = []
    for path in sorted(Path("period").glob("*.txt")):
        words = read_text(path.stem)
        if len(words) >= 12_000:
            words = words[:20_000]
            lines = [words[i : i + 10] for i in range(0, len(words), 10)]
            train = [((a[-1],), b[0]) for i, line in enumerate(lines) if i % 2 == 0 for a, b in zip(line, line[1:])]
            test = [((a[-1],), b[0]) for i, line in enumerate(lines) if i % 2 == 1 for a, b in zip(line, line[1:])]
            accuracy.append((guess(train, test) - guess([((), b) for _, b in train], [((), b) for _, b in test]), path.stem))
    accuracy.sort(reverse=True)
    print(f"\n  {len(accuracy)} texts: points of accuracy the last letter adds to guessing the next first letter: median {statistics.median(a for a, _ in accuracy):.1%}, 95 % {accuracy[len(accuracy) // 20][0]:.1%}, maximum {accuracy[0][0]:.1%} ({accuracy[0][1][:34]})")
    print("  top: " + ", ".join(f"{n[:28]} {a:.1%}" for a, n in accuracy[:6]))


def report_table(pairs: list[tuple[Word, Word]]) -> None:
    starts = Counter(start(b) for _, b in pairs)
    total = len(pairs)
    by_final = defaultdict(Counter)
    for a, b in pairs:
        by_final[a[-1]][start(b)] += 1
    print(f"  {total} word pairs inside lines; after a word ending in ... the next word starts with ... (share, x times the overall share)")
    for final, counts in sorted(by_final.items(), key=lambda item: -sum(item[1].values()))[:8]:
        size = sum(counts.values())
        cells = []
        for s, c in counts.most_common(3):
            cells.append(f"{s} {c / size:.0%} ({c / size / (starts[s] / total):.1f}x)")
        least = min((c / size / (starts[s] / total), s) for s, c in counts.items() if starts[s] / total > 0.04)
        print(f"    -{final:<4}{size / total:>6.1%} of pairs:  " + "  ".join(cells) + f"   avoided: {least[1]} {least[0]:.1f}x")


def start(word: Word) -> str:
    if word[:2] == ("q", "o"):
        return "qo"
    return word[0]


def report_guess(group: list) -> None:
    def rows(pages: list) -> list[dict]:
        out = []
        for p in pages:
            for line in p.lines:
                for i in range(1, len(line)):
                    a, b = line[i - 1], line[i]
                    prefix, stem = split_gallows(b)
                    out.append({
                        "first": start(b),
                        "form": "".join(prefix) or "bare",
                        "gallows": stem[0] in ("k", "p"),
                        "last": a[-1:],
                        "last2": a[-2:],
                        "ending": split(a)[2] or a[-1:],
                        "stem": stem,
                        "previous form": "".join(split_gallows(a)[0]) or "bare",
                        "position": min(i, 3),
                    })
        return out

    train = rows([p for i, p in enumerate(group) if i % 2 == 0])
    test = rows([p for i, p in enumerate(group) if i % 2 == 1])
    print(f"  guessing the first glyph of a word ({len(test)} test words):")
    for name, keys in (("nothing (always the commonest)", ()), ("last glyph of previous word", ("last",)), ("last two glyphs", ("last2",)), ("its whole ending", ("ending",)), ("ending + position in line", ("ending", "position"))):
        print(f"    {name:<44}{guess([(tuple(r[k] for k in keys), r['first']) for r in train], [(tuple(r[k] for k in keys), r['first']) for r in test]):>7.1%}")
    train_g = [r for r in train if r["gallows"]]
    test_g = [r for r in test if r["gallows"]]
    share = Counter(r["form"] for r in test_g)
    print(f"  guessing the prefix form of gallows stems ({len(test_g)} test words; bare {share['bare'] / len(test_g):.0%}, o- {share['o'] / len(test_g):.0%}, qo- {share['qo'] / len(test_g):.0%}):")
    for name, keys in (
        ("nothing (always the commonest)", ()),
        ("last glyph of previous word", ("last",)),
        ("last two glyphs", ("last2",)),
        ("its whole ending", ("ending",)),
        ("ending + the stem itself", ("ending", "stem")),
        ("the stem itself, no neighbour", ("stem",)),
        ("ending + stem + position in line", ("ending", "stem", "position")),
        ("ending + stem + previous word's form", ("ending", "stem", "previous form")),
    ):
        print(f"    {name:<44}{guess([(tuple(r[k] for k in keys), r['form']) for r in train_g], [(tuple(r[k] for k in keys), r['form']) for r in test_g]):>7.1%}")


def guess(train: list[tuple], test: list[tuple]) -> float:
    """
    Accuracy of a lookup table context -> commonest outcome, backing off by dropping the last key.
    """
    tables = defaultdict(Counter)
    for context, outcome in train:
        for cut in range(len(context) + 1) if isinstance(context, tuple) else (0,):
            tables[context[: len(context) - cut] if isinstance(context, tuple) else context][outcome] += 1
    correct = 0
    for context, outcome in test:
        key = context
        while key not in tables and isinstance(key, tuple) and key:
            key = key[:-1]
        counts = tables.get(key) or tables[()]
        correct += counts.most_common(1)[0][0] == outcome
    return correct / len(test)


if __name__ == "__main__":
    main()
