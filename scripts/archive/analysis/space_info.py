"""
Does the space carry information? Delete all spaces and try to put them back from the neighbouring glyphs.

For every gap between two glyphs inside a line: is there a space? A predictor sees only the two glyphs to the
left and the two to the right (backing off to one and one for unseen contexts), learns on even blocks of lines
and is tested on odd ones. Reported per text:
- share of gaps that are spaces,
- accuracy of the put-back (and of always guessing the majority),
- share of the space's uncertainty that the neighbouring glyphs remove (1 = the space is pure formatting,
  fully fixed by the glyphs around it; 0 = it is independent of them).

If the space is nearly fully predictable, a "word" is a by-product of the spelling rules. Calibration: every
period text of at least 12k words (letters instead of glyphs, 10 words per line), the content-free generator.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/space_info.py
"""

from __future__ import annotations

import math
import random
import statistics
from pathlib import Path
from gen_a import generate
from pages import voynich_pages
from collections import Counter
from lm_gain import read_text
from collections import defaultdict
from lines import voynich_paragraphs

MINIMUM = 12_000
WORDS = 8_000
GROUPS = (("H", "A", "1"), ("S", "B", "3"), ("B", "B", "2"))


def main() -> None:
    pages = voynich_pages()
    rows = {}
    for group in GROUPS:
        rows[f"Voynich {'/'.join(group)}"] = measure([line for p in pages if (p.section, p.language, p.hand) == group for line in p.lines])
    rows["generator gen_a"] = measure([line for p in generate(voynich_paragraphs("B"), random.Random(101)) for line in p][:900])

    texts = {}
    for path in sorted(Path("period").glob("*.txt")):
        words = read_text(path.stem)
        if len(words) >= MINIMUM:
            words = [tuple(w) for w in words[:WORDS]]
            texts[path.stem] = measure([words[i : i + 10] for i in range(0, len(words), 10)])

    print(f"  {'':<26}{'spaces':>8}{'accuracy':>10}{'majority':>10}{'explained':>11}")
    for name, (rate, accuracy, majority, explained) in rows.items():
        print(f"  {name:<26}{rate:>8.1%}{accuracy:>10.1%}{majority:>10.1%}{explained:>11.1%}")

    Path("space_info.tsv").write_text("text\tspaces\taccuracy\tmajority\texplained\n" + "".join(f"{name}\t" + "\t".join(f"{v:.4f}" for v in values) + "\n" for name, values in {**rows, **texts}.items()))
    explained = sorted((v[3], name) for name, v in texts.items())
    print(f"\n  {len(texts)} single texts: explained 5 % {explained[len(explained) // 20][0]:.1%}, median {statistics.median(e for e, _ in explained):.1%}, 95 % {explained[-len(explained) // 20][0]:.1%}, maximum {explained[-1][0]:.1%}")
    print("  highest: " + ", ".join(f"{name[:34]} {e:.1%}" for e, name in explained[::-1][:8]))
    by_group = defaultdict(list)
    for name, v in texts.items():
        by_group[name.split("_", 1)[0]].append(v[3])
    print("  language groups, median explained: " + ", ".join(f"{g} {statistics.median(v):.0%}" for g, v in sorted(by_group.items(), key=lambda item: -statistics.median(item[1]))))


def measure(lines: list[list[tuple[str, ...]]]) -> tuple[float, float, float, float]:
    blocks = [lines[i : i + 20] for i in range(0, len(lines), 20)]
    train = [gap for i, b in enumerate(blocks) if i % 2 == 0 for line in b for gap in gaps(line)]
    test = [gap for i, b in enumerate(blocks) if i % 2 == 1 for line in b for gap in gaps(line)]
    wide, narrow = defaultdict(Counter), defaultdict(Counter)
    for context, space in train:
        wide[context][space] += 1
        narrow[context[1:3]][space] += 1
    base = sum(space for _, space in train) / len(train)

    correct, cost = 0, 0.0
    for context, space in test:
        counts = wide.get(context) or narrow.get(context[1:3]) or Counter()
        p = (counts[True] + base) / (sum(counts.values()) + 1)
        p = min(max(p, 1e-4), 1 - 1e-4)
        correct += (p > 0.5) == space
        cost -= math.log2(p if space else 1 - p)
    rate = sum(space for _, space in test) / len(test)
    uncertainty = -(rate * math.log2(rate) + (1 - rate) * math.log2(1 - rate))
    return rate, correct / len(test), max(rate, 1 - rate), 1 - cost / len(test) / uncertainty


def gaps(line: list[tuple[str, ...]]) -> list[tuple[tuple[str, str, str, str], bool]]:
    glyphs, starts = [], set()
    for word in line:
        starts.add(len(glyphs))
        glyphs.extend(word)
    padded = ["^"] + glyphs + ["$"]
    return [((padded[i - 1], padded[i], padded[i + 1], padded[i + 2]), i in starts) for i in range(1, len(glyphs))]


if __name__ == "__main__":
    main()
