"""
Which pages of the book write three neighbouring words of ring 3 or ring 1 as three neighbouring words?

Ring trigrams: three words that follow each other on a ring with no mark between them (4 on ring 3, 11 on
ring 1); the same for pairs (bigrams). A ring word is found in a word of the book after both are brought to
one form: t as k, f as p, sh as ch, cth as ckh, cfh as cph, a run of e as one e, final edy as ey, and
(RemoteFox: one sign) aiin, ain, air, aiir, ar all as one sign N. Found means: for ring words of four signs
or more, the ring word lies in the book word as a run with at most one sign changed; for three signs, it
lies in it unchanged; for two signs or one, the book word is the ring word, a tall sign before it allowed.
A hit is three (two) neighbouring words of one line that hold the three (two) ring words in order.
Printed: every trigram hit of the book, hits by page against the number of places a page has, and how the
leaf f66r stands among the pages. Not blind: the classes were set after f66r.50 and f66r.58 had been seen.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import csv
import sys
import math
from collections import Counter
from collections import defaultdict

GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
MERGED = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
RUNS3 = ["daiin otey ofchey shes", "lkeeol dkedar", "kedar dal", "daiin aiin otal daro"]
RUNS1 = ["saly soeos", "sos okey defo", "ofol sar ddal yty", "daiir otey dshdy dkals oty pchchy", "opaiin dal karody", "okeey daram qokar okal okal", "shkeal dydas", "sher saiin"]


def main() -> None:
    lines = read()
    cache: dict[tuple[str, str], bool] = {}
    for size in (3, 2):
        grams = [tuple(words[at:at + size]) for run in RUNS3 + RUNS1 for words in [run.split()] for at in range(len(words) - size + 1)]
        print(f"== {len(grams)} ring {'trigrams' if size == 3 else 'pairs'}")
        hits = defaultdict(list)
        places = Counter()
        for key, words in lines.items():
            page = key.split(".")[0]
            places[page] += max(0, len(words) - size + 1)
            for at in range(len(words) - size + 1):
                for gram in grams:
                    if all(found(cell, words[at + k], cache) for k, cell in enumerate(gram)):
                        hits[gram].append((key, " ".join(words[at:at + size])))
        total = sum(len(v) for v in hits.values())
        by_page = Counter(key.split(".")[0] for found_at in hits.values() for key, _ in found_at)
        print(f"hits in the book: {total} in {sum(places.values())} places; pages with a hit: {len(by_page)} of {len(places)}")
        for gram in grams:
            shown = hits[gram]
            listing = "; ".join(f"{key} {text}" for key, text in shown[:14]) + (" …" if len(shown) > 14 else "")
            print(f"   {' '.join(gram):28s} {len(shown):4d}  {listing}")
        rate = total / sum(places.values())
        print("pages by hits (hits, places, expected, chance of that many or more at the book's rate):")
        ranked = sorted(by_page.items(), key=lambda item: poisson_tail(item[1], rate * places[item[0]]))
        for page, count in ranked[:12]:
            expected = rate * places[page]
            print(f"   {page:8s} {count:3d} {places[page]:5d} {expected:6.2f} {poisson_tail(count, expected):.5f}")
        leaf = by_page.get("f66r", 0)
        print(f"f66r: {leaf} hits in {places['f66r']} places, expected {rate * places['f66r']:.2f}, chance {poisson_tail(leaf, rate * places['f66r']):.5f}; place among pages: {[p for p, _ in ranked].index('f66r') + 1 if 'f66r' in by_page else '-'}")
        print()


def read() -> dict[str, list[str]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    for row in rows:
        if row["page"] != "f57v" and "?" not in row["written"]:
            lines[f"{row['page']}.{row['locus']}"].append(row["written"])
    return dict(lines)


def norm(word: str) -> tuple[str, ...]:
    word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    out: list[str] = []
    for sign in GLYPH.findall(word):
        sign = MERGED.get(sign, sign)
        if sign[0] == "i":
            sign = "i"
        if sign == "e" and out and out[-1] == "e":
            continue
        out.append(sign)
    if out[-3:] == ["e", "d", "y"]:
        out[-3:] = ["e", "y"]
    return tuple(out)


def found(cell: str, word: str, cache: dict) -> bool:
    key = (cell, word)
    if key not in cache:
        a, b = norm(cell), norm(word)
        if len(a) >= 4:
            cache[key] = lying_in(a, b) <= 1
        elif len(a) == 3:
            cache[key] = lying_in(a, b) == 0
        else:
            cache[key] = b == a or (len(b) == len(a) + 1 and b[0] in "kp" and b[1:] == a)
    return cache[key]


def lying_in(cell: tuple[str, ...], word: tuple[str, ...]) -> int:
    row = [0] * (len(word) + 1)
    for place, glyph in enumerate(cell, 1):
        above = row
        row = [place] + [0] * len(word)
        for at, other in enumerate(word, 1):
            row[at] = min(above[at] + 1, row[at - 1] + 1, above[at - 1] + (glyph != other))
    return min(row)


def poisson_tail(count: int, mean: float) -> float:
    if count == 0:
        return 1.0
    below = sum(math.exp(-mean) * mean ** k / math.factorial(k) for k in range(count))
    return max(0.0, 1.0 - below)


if __name__ == "__main__":
    sys.exit(main())
