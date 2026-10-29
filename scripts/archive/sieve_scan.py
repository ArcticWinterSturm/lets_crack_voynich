"""
Does any real text behave like Voynich? The whole fact sieve (facts.py) on every period text of at least 12k words.

Every text is laid out like the Italian reference of facts.py: first WORDS words, 10 words per line, 8 lines
per paragraph, a word is the tuple of its letters. Three facts speak about Voynich glyphs (qok after -y, ok
after -n, ch-stems with a prefix) and cannot hold for a text in another script, so the score is reported out of
the remaining GENERAL facts.

Output: data/sieve_scan.tsv (one row per text, one column per fact), a summary per language group, the best
texts, and for every fact the number of texts inside the Voynich range.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/sieve_scan.py
"""

from __future__ import annotations

import statistics
from pathlib import Path
from facts import FACTS
from facts import score
from lm_gain import read_text
from collections import defaultdict
from multiprocessing import Pool

MINIMUM = 12_000
WORDS = 23_000
GLYPH_FACTS = ("k-stems: qok after -y", "k-stems: ok after -n", "ch-stems with a prefix")
GENERAL = [f.name for f in FACTS if f.name not in GLYPH_FACTS]


def main() -> None:
    paths = sorted(Path("period").glob("*.txt"))
    with Pool(4) as pool:
        results = dict(r for r in pool.imap_unordered(scan, paths) if r)

    lines = ["text\tpassed\t" + "\t".join(GENERAL)]
    for name in sorted(results, key=lambda n: -passed(results[n])):
        lines.append(f"{name}\t{passed(results[name])}\t" + "\t".join(f"{results[name][f][0]:.4f}" for f in GENERAL))
    Path("sieve_scan.tsv").write_text("\n".join(lines) + "\n")

    counts = [passed(r) for r in results.values()]
    print(f"  {len(results)} texts; facts passed out of {len(GENERAL)} general ones: minimum {min(counts)}, median {statistics.median(counts)}, maximum {max(counts)}")
    print("  histogram: " + "  ".join(f"{k}: {counts.count(k)}" for k in range(min(counts), max(counts) + 1)))
    print("\n  best texts:")
    for name in sorted(results, key=lambda n: -passed(results[n]))[:15]:
        failed = [f for f in GENERAL if not results[name][f][1]]
        print(f"    {passed(results[name]):>2}  {name[:50]:<52} fails: {', '.join(failed)[:150]}")

    print("\n  per fact: texts inside the Voynich range")
    for fact in FACTS:
        if fact.name in GENERAL:
            values = sorted(r[fact.name][0] for r in results.values())
            inside = sum(r[fact.name][1] for r in results.values())
            print(f"    {fact.name:<34}{f'{fact.low:g}–{fact.high:g}':>14}{inside:>5} of {len(values)}   texts 5 % {values[len(values) // 20]:.3f}, median {statistics.median(values):.3f}, 95 % {values[-len(values) // 20]:.3f}")

    by_group = defaultdict(list)
    for name, r in results.items():
        by_group[name.split("_", 1)[0]].append(passed(r))
    print("\n  language groups (texts, best, median):")
    for group, values in sorted(by_group.items(), key=lambda item: -max(item[1])):
        print(f"    {group:<16}{len(values):>4}{max(values):>5}{statistics.median(values):>7.1f}")


def passed(result: dict) -> int:
    return sum(result[f][1] for f in GENERAL)


def scan(path: Path) -> tuple[str, dict] | None:
    words = read_text(path.stem)
    if len(words) < MINIMUM:
        return None
    words = [tuple(w) for w in words[:WORDS]]
    lines = [words[i : i + 10] for i in range(0, len(words), 10)]
    paragraphs = [lines[i : i + 8] for i in range(0, len(lines), 8)]
    return path.stem, score(paragraphs)


if __name__ == "__main__":
    main()
