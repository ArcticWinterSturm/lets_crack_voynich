"""
What exactly changes from sheet to sheet? Simple features of the word, each tested on its own.

For every feature: how much a page tells about its value (millibits above the same values shuffled over the
pages of the group) and which share of the feature's own uncertainty that is. Features defined only on some
words (the number of e before a final y) are measured on those words.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/climate_features.py
"""

from __future__ import annotations

import math
import random
import statistics
from pages import voynich_pages
from burst import reshuffle
from collections import Counter
from word_parts import split
from burst import page_information

GROUPS = (("H", "A", "1"), ("S", "B", "3"), ("B", "B", "2"))
SHUFFLES = 30
GALLOWS = ("k", "p", "ckh", "cph")

Word = tuple[str, ...]


def e_before_y(word: Word) -> str | None:
    if word[-1] != "y":
        return None
    body = word[:-1]
    if body and body[-1] == "d":
        body = body[:-1]
    count = 0
    while body and body[-1] == "e":
        body, count = body[:-1], count + 1
    return str(min(count, 2))


FEATURES = {
    "last glyph": lambda w: w[-1] if w[-1] in "ynlrmosd" else "*",
    "e before final (d)y": e_before_y,
    "d before final y": lambda w: (str(len(w) > 1 and w[-2] == "d")) if w[-1] == "y" else None,
    "a or o before final l/r": lambda w: w[-2] if len(w) > 1 and w[-1] in "lr" and w[-2] in "ao" else None,
    "l or r after a/o": lambda w: w[-1] if len(w) > 1 and w[-1] in "lr" and w[-2] in "ao" else None,
    "prefix": lambda w: "".join(split(w)[0]) or "-",
    "q before o": lambda w: str(w[0] == "q") if w[0] in "qo" and len(w) > 1 and (w[0] == "o" or w[1] == "o") else None,
    "first glyph of core": lambda w: (split(w)[1] or ("-",))[0],
    "has gallows": lambda w: str(any(g in GALLOWS for g in w)),
    "has bench ch": lambda w: str("ch" in w),
    "gallows inside bench": lambda w: str(any(g in ("ckh", "cph") for g in w)) if any(g in GALLOWS for g in w) else None,
    "e after bench": lambda w: str(w[w.index("ch") + 1 : w.index("ch") + 2] == ("e",)) if "ch" in w else None,
    "word length": lambda w: str(min(len(w), 8)),
}


def main() -> None:
    rng = random.Random(31)
    pages = voynich_pages()
    for group in GROUPS:
        members = [p for p in pages if (p.section, p.language, p.hand) == group and len(p.words) >= 40]
        print(f"\n=== section {group[0]}, language {group[1]}, hand {group[2]}: {len(members)} pages")
        print(f"  {'feature':<26}{'words':>7}{'mbit':>7}{' ±':>5}{'share of own uncertainty':>27}   most common values")
        rows = []
        for name, feature in FEATURES.items():
            values = [[v for v in map(feature, p.words) if v is not None] for p in members]
            values = [page for page in values if page]
            nulls = [page_information(reshuffle(values, rng)) for _ in range(SHUFFLES)]
            excess = page_information(values) - statistics.fmean(nulls)
            flat = Counter(v for page in values for v in page)
            total = sum(flat.values())
            uncertainty = -sum(c / total * math.log2(c / total) for c in flat.values())
            common = " ".join(f"{v} {c / total:.0%}" for v, c in flat.most_common(4))
            rows.append((excess / uncertainty, name, total, excess, statistics.stdev(nulls), common))
        for share, name, total, excess, sd, common in sorted(rows, reverse=True):
            print(f"  {name:<26}{total:>7}{1000 * excess:>7.0f}{1000 * sd:>5.0f}{share:>26.1%}    {common}")


if __name__ == "__main__":
    main()
