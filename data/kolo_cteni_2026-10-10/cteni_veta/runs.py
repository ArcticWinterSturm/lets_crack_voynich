"""
Where does the book write neighbouring words that follow each other on ring 3 or ring 1?

A run: words of one line that stand side by side (no word of the line skipped), each holding a word of the
ring, the ring words in ring order (the ring a circle; at most one ring word skipped between two matches).
A ring word is held by a book word with the likeness of the run 'zdroj' (form L1: t as k, f as p, sh as ch,
cth as ckh, cfh as cph, runs of i and of e as one, final edy as ey; at most length // 4 changes; ring words
of three signs or more). Printed: every run of four words or more, clockwise and anticlockwise (control),
the count of runs by length, and the runs of three by page for the pages that have most.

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

RING3 = "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal daiin aiin otal daro".split()
RING1 = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin".split()
SKIPS = 1


def main() -> None:
    lines, opens = read()
    for name, ring in (("ring 3", RING3), ("ring 1", RING1)):
        for label, order in (("clockwise", ring), ("anticlockwise (control)", ring[::-1])):
            found = []
            for key, words in lines.items():
                found += [(length, key, start, path) for length, start, path in runs(order, words)]
            sizes = Counter(length for length, *_ in found)
            print(f"== {name} {label}: runs by length {dict(sorted(sizes.items()))}")
            for length, key, start, path in sorted(found, key=lambda item: (-item[0], item[1])):
                if length >= 4:
                    words = lines[key]
                    shown = ", ".join(f"{order[a]}>{words[b]}" for a, b in path)
                    print(f"   {length} {key:10s}{' ¶' if opens[key] else '  '} words {start + 1} to {start + length} of {len(words)}: {shown}")
            pages = Counter(key.split(".")[0] for length, key, *_ in found if length >= 3)
            print("   pages with most runs of three or more: " + ", ".join(f"{p} {n}" for p, n in pages.most_common(8)))
        print()


def read() -> tuple[dict[str, list[str]], dict[str, bool]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    opens = {}
    for row in rows:
        if row["page"] != "f57v" and "?" not in row["written"]:
            key = f"{row['page']}.{row['locus']}"
            lines[key].append(row["written"])
            opens[key] = row["opens"] == "1"
    return dict(lines), opens


def runs(ring: list[str], words: list[str]) -> list[tuple[int, int, list[tuple[int, int]]]]:
    """
    Maximal runs of neighbouring words of the line along the ring: (length, first word, pairs).
    """
    size = len(ring)
    held = [[text_likeness(cell, word, "L1", "strict") > 0 for word in words] for cell in ring]
    best: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for at in range(len(words) - 1, -1, -1):
        for place in range(size):
            if not held[place][at]:
                continue
            tail: list[tuple[int, int]] = []
            if at + 1 < len(words):
                for step in range(1, SKIPS + 2):
                    nxt = (place + step) % size
                    candidate = best.get((nxt, at + 1), [])
                    if len(candidate) > len(tail):
                        tail = candidate
            best[(place, at)] = [(place, at)] + tail
    out = []
    covered: set[int] = set()
    for (place, at), path in sorted(best.items(), key=lambda item: -len(item[1])):
        if len(path) < 3 or any(b in covered for _, b in path):
            continue
        covered.update(b for _, b in path)
        out.append((len(path), at, path))
    return out


if __name__ == "__main__":
    sys.exit(main())
