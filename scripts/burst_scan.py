"""
The new measures of 1 Oct 2026 for every single period text of at least 12k words, against Voynich.

Per text (first WORDS words; the ending is the last two letters or glyphs, the start the first one):
- bursts: counts of the 20 most frequent words in neighbouring blocks of 200 words against a coin toss (1),
- ending climate, start climate: millibits a block of 100 words tells about the ending (15 most common
  endings + other) and the start (6 most common + other), above the same words shuffled,
- endings for 90 %: how many different endings cover 90 % of the words,
- endings per stem: how many different last letters a stem seen 5+ times takes.
The same definitions are applied to the three large Voynich groups.

Output: data/burst_scan.tsv, a summary per language group and the texts that reach Voynich on each measure.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/burst_scan.py
"""

from __future__ import annotations

import random
import statistics
from pathlib import Path
from burst import adjacent
from pages import voynich_pages
from collections import Counter
from lm_gain import read_text
from collections import defaultdict
from multiprocessing import Pool
from burst import block_information
from ending_typology import features

MINIMUM = 12_000
WORDS = 8_000
GROUPS = (("H", "A", "1"), ("S", "B", "3"), ("B", "B", "2"))
MEASURES = ("bursts", "ending climate", "start climate", "endings for 90 %", "endings per stem")


def main() -> None:
    pages = voynich_pages()
    voynich = {}
    for group in GROUPS:
        words = [w for p in pages if (p.section, p.language, p.hand) == group for w in p.words][:WORDS]
        voynich[f"Voynich {'/'.join(group)}"] = measure(words)

    paths = sorted(Path("period").glob("*.txt"))
    with Pool(4) as pool:
        results = [r for r in pool.imap(scan, paths, chunksize=4) if r]
    rows = dict(results)
    lines = ["text\t" + "\t".join(MEASURES)]
    for name, values in {**voynich, **rows}.items():
        lines.append(name + "\t" + "\t".join(f"{v:.3f}" for v in values))
    Path("burst_scan.tsv").write_text("\n".join(lines) + "\n")

    print(f"  {len(rows)} texts of at least {MINIMUM} words, first {WORDS} words each\n")
    print(f"  {'':<22}{'texts':>6}" + "".join(f"{m:>26}" for m in MEASURES))
    for name, values in voynich.items():
        print(f"  {name:<22}{'':>6}" + "".join(f"{v:>26.2f}" for v in values))
    by_group = defaultdict(list)
    for name, values in rows.items():
        by_group[name.split("_", 1)[0]].append(values)
    print("  language groups: median (minimum–maximum)")
    for group, items in sorted(by_group.items(), key=lambda item: -statistics.median(v[1] for v in item[1])):
        cells = ""
        for k in range(len(MEASURES)):
            column = [v[k] for v in items]
            cells += f"{f'{statistics.median(column):.2f} ({min(column):.2f}–{max(column):.2f})':>26}"
        print(f"  {group:<22}{len(items):>6}{cells}")

    print()
    weakest = [min(v[k] for v in voynich.values()) for k in range(len(MEASURES))]
    for k in (0, 1, 2, 4):
        reach = sorted(((v[k], name) for name, v in rows.items() if v[k] >= weakest[k]), reverse=True)
        print(f"  {MEASURES[k]}: {len(reach)} of {len(rows)} texts reach the lowest Voynich group ({weakest[k]:.2f}); top: " + ", ".join(f"{name[:38]} {value:.2f}" for value, name in reach[:6]))
    few = sorted((v[3], name) for name, v in rows.items())[:6]
    print(f"  {MEASURES[3]}: highest Voynich group {max(v[3] for v in voynich.values()):.0f}; lowest texts: " + ", ".join(f"{name[:38]} {value:.0f}" for value, name in few))
    both = [name for name, v in rows.items() if v[1] >= weakest[1] and v[2] >= weakest[2]]
    print(f"  ending climate and start climate both at Voynich level: {len(both)} texts: " + ", ".join(both[:12]))
    for k in range(len(MEASURES)):
        column = sorted(v[k] for v in rows.values())
        print(f"  {MEASURES[k]}: all texts 5 % {column[len(column) // 20]:.2f}, median {statistics.median(column):.2f}, 95 % {column[-len(column) // 20]:.2f}, maximum {column[-1]:.2f}")


def scan(path: Path) -> tuple[str, list[float]] | None:
    words = read_text(path.stem)
    if len(words) < MINIMUM:
        return None
    return path.stem, measure(words[:WORDS])


def measure(words: list) -> list[float]:
    rng = random.Random(1)
    words = [tuple(w) for w in words if w]
    typology = features(words)
    return [
        adjacent(words, 200, 0, 20),
        1000 * block_information(coarse([w[-2:] for w in words], 15), 100, rng),
        1000 * block_information(coarse([w[0] for w in words], 6), 100, rng),
        typology[0],
        typology[3],
    ]


def coarse(values: list, keep: int) -> list:
    top = {v for v, _ in Counter(values).most_common(keep)}
    return [v if v in top else "*" for v in values]


if __name__ == "__main__":
    main()
