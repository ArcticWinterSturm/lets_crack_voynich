"""
Side check to the opening: do runs of three neighbouring words of rings 3 and 1 stand in the book more often
than its vocabulary gives, and do they gather on f86v5 and f86v6 (where the twin of the opening, a line that
starts with dairal and two more runs were seen)?

Measure: places where three neighbouring words of a line have the forms (reader's W1 to W5, form() of
apply_tables.py) of three neighbouring words of ring 3 or ring 1, marks stepped over; counted for the book
without f57v and without f66r (the leaf that is known to copy ring 3), and for each page.
Null: the words of every page dealt anew inside the page, first lines of paragraphs apart from other lines
(the reader's null of formula3.py), 1000 deals; this keeps the vocabulary of the page and of first lines.
Counted: deals with as many places as the book; the same for the opening run alone; for f86v5 and f86v6
together; and the largest number of places on one page. Because the two pages were picked after looking, the
same is counted without picking: the largest number of places on one sheet (label_pages: quire and bifolio)
and on two pages that follow each other in the book, wherever they are. Everything is counted twice: with
every run, and without the runs that hold one form twice, since the text repeats a word right after itself
more often than a deal inside the page does.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import csv
import sys
import random
import functools
import label_pages
from collections import Counter
from collections import defaultdict

RING3 = "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal daiin aiin otal daro".split()
RING1 = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin".split()
DEALS = 1000
PAIR = ("f86v5", "f86v6")


def main() -> None:
    lines, meta = read()
    every = {}
    for name, ring in (("ring 3", RING3), ("ring 1", RING1)):
        for at in range(len(ring) - 2):
            every.setdefault(tuple(form(w) for w in ring[at:at + 3]), f"{name}: {' '.join(ring[at:at + 3])}")
    print("######## every run of three neighbouring ring words")
    count(lines, meta, every)
    print()
    print("######## without the runs that hold the same form twice (qokar okal okal): the text repeats words more than a deal does")
    count(lines, meta, {run: name for run, name in every.items() if len(set(run)) == 3})


def count(lines: dict[str, list[str]], meta: dict[str, dict], runs: dict[tuple, str]) -> None:
    opening = tuple(form(w) for w in RING3[:3])
    book = {locus: [form(w) for w in words] for locus, words in lines.items() if not locus.startswith(("f57v.", "f66r."))}
    real = places(book, runs)
    print(f"runs of three neighbouring ring words: {len(runs)} different")
    print(f"places in the book (without f57v and f66r): {len(real)}")
    for locus, at, run in real:
        print(f"   {locus} word {at + 1}: {' '.join(lines[locus][at:at + 3])}   = {runs[run]}{'   (opens a paragraph)' if meta[locus]['opens'] and at == 0 else ''}")
    by_page = Counter(locus.split(".")[0] for locus, _, _ in real)
    print(f"by page: {dict(by_page)}")
    sheet = {name: page.sheet for name, page in label_pages.read().items()}
    order = list(dict.fromkeys(locus.split(".")[0] for locus in book))
    real_sheets = Counter(sheet[locus.split(".")[0]] for locus, _, _ in real)
    real_sheet = max(real_sheets.values())
    real_pair = max(by_page[a] + by_page[b] for a, b in zip(order, order[1:]))
    print(f"by sheet: {dict(real_sheets)}; pages of the sheet with most: {[name for name in order if sheet[name] == real_sheets.most_common(1)[0][0]]}")
    pools = defaultdict(list)
    for locus, shapes in book.items():
        pools[locus.split(".")[0], meta[locus]["opens"]].append(locus)
    rng = random.Random(21)
    total = Counter()
    open_hits = 0
    pair_hits = Counter()
    most = Counter()
    most_sheet = Counter()
    most_pair = Counter()
    for _ in range(DEALS):
        dealt = {}
        for loci in pools.values():
            pool = [shape for locus in loci for shape in book[locus]]
            rng.shuffle(pool)
            used = 0
            for locus in loci:
                dealt[locus] = pool[used:used + len(book[locus])]
                used += len(book[locus])
        got = places(dealt, runs)
        total[len(got)] += 1
        open_hits += any(run == opening for _, _, run in got)
        pages = Counter(locus.split(".")[0] for locus, _, _ in got)
        pair_hits[sum(pages[p] for p in PAIR)] += 1
        most[max(pages.values()) if pages else 0] += 1
        sheets = Counter(sheet[locus.split(".")[0]] for locus, _, _ in got)
        most_sheet[max(sheets.values()) if sheets else 0] += 1
        most_pair[max(pages[a] + pages[b] for a, b in zip(order, order[1:]))] += 1
    mean = sum(n * c for n, c in total.items()) / DEALS
    print(f"words dealt anew inside every page, first lines of paragraphs apart, {DEALS} deals:")
    print(f"   places: mean {mean:.2f}; deals with {len(real)} or more: {100 * sum(c for n, c in total.items() if n >= len(real)) / DEALS:.1f} %; distribution {dict(sorted(total.items()))}")
    print(f"   the opening run (dN okey opchey) somewhere outside f66r: {100 * open_hits / DEALS:.1f} % of deals; the book has it at {[locus for locus, _, run in real if run == opening]}")
    on_pair = sum(by_page[p] for p in PAIR)
    print(f"   places on f86v5 and f86v6 together: book {on_pair}; deals with as many: {100 * sum(c for n, c in pair_hits.items() if n >= on_pair) / DEALS:.1f} %")
    top = max(by_page.values()) if by_page else 0
    print(f"   most places on one page: book {top}; deals with a page of as many: {100 * sum(c for n, c in most.items() if n >= top) / DEALS:.1f} %")
    print(f"   without picking, most places on one sheet: book {real_sheet}; deals with a sheet of as many: {100 * sum(c for n, c in most_sheet.items() if n >= real_sheet) / DEALS:.1f} %")
    print(f"   without picking, most places on two pages that follow each other: book {real_pair}; deals with as many: {100 * sum(c for n, c in most_pair.items() if n >= real_pair) / DEALS:.1f} %")
    size = {page: sum(len(book[l]) for l in book if l.split('.')[0] == page) for page in PAIR}
    print(f"   words on the two pages: {size}; of {sum(len(v) for v in book.values())}")


def places(book: dict[str, list[str]], runs: dict[tuple, str]) -> list[tuple[str, int, tuple]]:
    found = []
    for locus, shapes in book.items():
        for at in range(len(shapes) - 2):
            run = (shapes[at], shapes[at + 1], shapes[at + 2])
            if run in runs:
                found.append((locus, at, run))
    return found


def read() -> tuple[dict[str, list[str]], dict[str, dict]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = defaultdict(list)
    meta = {}
    for row in rows:
        locus = f"{row['page']}.{row['locus']}"
        lines[locus].append(row["written"])
        meta[locus] = {"kind": row["kind"], "opens": row["opens"] == "1" and row["kind"] == "P"}
    return dict(lines), meta


@functools.cache
def form(word: str) -> str:
    word = re.sub(r"^[ptkf](?=d)", "", word)
    word = re.sub(r"^qo", "o", word)
    word = re.sub(r"aiiin|aiin|aiir|ain|air|ar", "N", word)
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"edy$", "ey", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph")
    return word.replace("t", "k").replace("f", "p")


if __name__ == "__main__":
    sys.exit(main())
