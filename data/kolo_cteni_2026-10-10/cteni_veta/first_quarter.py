"""
How many lines of the book hold the words of the first quarter of ring 3 in order, as f66r.50 does?

Cells: daiin otey ofchey shes okeeod (the five ring words f66r.50 renders), and the last stretch daiin aiin
otal daro + daiin (what f66r.63 is said to render). A cell is found in a word of a line with the likeness of
the run 'zdroj' (form L1, strict). For every line: the longest chain of cells found in order in different
words of the line (cells may be skipped, words may be skipped), and whether the chain starts on the first
word of the line. The same for the cells in reverse order (control: the book has no reason to like it).
Also printed in full: the lines named by the whole-book scan.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path
from collections import Counter
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent.parent / "zdroj"))

from zdroj_common import text_likeness  # noqa: E402

START = "daiin otey ofchey shes okeeod".split()
END = "daiin aiin otal daro daiin".split()
SHOW = "f95v1.8 f111r.8 f105v.5 f107v.16 f66r.50 f86v3.27 f105r.4 f114r.39 f114r.36 f114r.20 f73r.33 f86v6.25 f107r.21 f41v.3 f66r.63 f37v.19".split()


def main() -> None:
    lines, kinds, opens = read()
    for name, cells in (("start of ring 3", START), ("end of ring 3 and the first word after the bar", END)):
        print(f"== {name}: {' '.join(cells)}")
        for label, order in (("in order", cells), ("reversed (control)", cells[::-1])):
            found = {key: chain(order, words) for key, words in lines.items()}
            sizes = Counter(len(pairs) for pairs in found.values())
            text = Counter(len(pairs) for key, pairs in found.items() if kinds[key] == "P")
            print(f"-- {label}: lines by the length of the chain, all loci {dict(sorted(sizes.items()))}; paragraph lines {dict(sorted(text.items()))}")
            best = max(sizes)
            for size in range(best, max(best - 2, 2), -1):
                keys = [key for key, pairs in found.items() if len(pairs) == size]
                print(f"   chain of {size}: {len(keys)} lines" + ("" if len(keys) > 40 else ": " + " ".join(keys)))
            anchored = [key for key, pairs in found.items() if len(pairs) >= 4 and pairs[0] == (0, 0)]
            print(f"   chain of 4 or more that starts with the first cell on the first word of the line: {len(anchored)}: {' '.join(anchored[:40])}")
            leaf = {key: len(pairs) for key, pairs in found.items() if key.startswith("f66r.")}
            print(f"   lines of f66r: {dict(sorted(Counter(leaf.values()).items()))}; longest: {' '.join(f'{k}={v}' for k, v in leaf.items() if v >= 4)}")
        print()
    print("== lines in full")
    for key in SHOW:
        words = lines[key]
        marks = []
        for cells in (START, END):
            pairs = chain(cells, words)
            marks.append(", ".join(f"{cells[a]}>{words[b]}" for a, b in pairs))
        print(f"{key} ({kinds[key]}{', opens a paragraph' if opens[key] else ''}): {' '.join(words)}")
        print(f"      start cells: {marks[0]}")
        print(f"      end cells:   {marks[1]}")


def read() -> tuple[dict[str, list[str]], dict[str, str], dict[str, bool]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    kinds = {}
    opens = {}
    for row in rows:
        if row["page"] == "f57v" or "?" in row["written"]:
            continue
        key = f"{row['page']}.{row['locus']}"
        lines[key].append(row["written"])
        kinds[key] = row["kind"]
        opens[key] = row["opens"] == "1"
    return dict(lines), kinds, opens


def chain(cells: list[str], words: list[str]) -> list[tuple[int, int]]:
    """
    The longest chain of cells found in order in different words of the line, earliest words first.
    """
    best: list[list[tuple[int, int]]] = [[] for _ in range(len(words) + 1)]
    for a, cell in enumerate(cells):
        row = [[] for _ in range(len(words) + 1)]
        for b, word in enumerate(words, 1):
            options = [best[b], row[b - 1]]
            if text_likeness(cell, word, "L1", "strict") > 0:
                options.append(best[b - 1] + [(a, b - 1)])
            row[b] = max(options, key=len)
        best = row
    return best[len(words)]


if __name__ == "__main__":
    sys.exit(main())
