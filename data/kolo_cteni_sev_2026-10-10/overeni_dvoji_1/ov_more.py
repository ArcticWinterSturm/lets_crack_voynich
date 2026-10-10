"""
Step 1 and 3, the rest: single words, the bucket form, the passage as the unit of the null.

(a) The run over the joint of the rings (saiin | daiin otey = N N key): all its places.
(b) Single words: the loose classes of the wheel's words that the book writes at most RARE times. For every
    page: how many of its words carry such a class, against the page's share of the book (Poisson tail). Where
    do f66r, f86v5, f86v6 stand among the pages? If the pages wrote ring text again, its rarer words would
    stand there too, not only rows of the commonest classes.
(c) The 18 runs in the bucket form (the form the seam table was counted on), level loose: places, named.
(d) The book dealt anew with the opening left in place, two more nulls: words free inside a block of BLOCK
    lines of a page (the vocabulary of the passage, not of the page), and inside the page among places with the
    same first glyph and the same place in the line (first, last, inside). DEALS deals.
(e) The three found rows: how many places each has per hand and per quire, and which leaf holds the same run
    twice.

Text      form clean (bucket in c), level loose, f57v left out of the book.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > ov_more_run.txt
"""

from __future__ import annotations

import math
import random
from collections import Counter
from collections import defaultdict

import ov_base as base
import ov_controls as controls
from lines import GLYPHS

LEVEL = "loose"
RARE = (20, 100, 300)
BLOCK = 5
DEALS = 400
SEED = 20261012


def main() -> None:
    lines = [line for line in base.book("clean") if next(word for word in line if word is not None).page != "f57v"]
    order = base.page_order(lines)
    rings = base.wheel()
    words = [word for line in lines for word in line if word is not None]

    print("(a) the run over the joint, N N key: every place")
    row = tuple(base.key(word, LEVEL) for word in ("saiin", "daiin", "otey"))
    for line in lines:
        for at in range(len(line) - 2):
            three = line[at : at + 3]
            if all(word is not None for word in three) and tuple(base.key(word.text, LEVEL) for word in three) == row:
                print(f"   {three[0].where:10} hand {three[0].hand} place {at + 1:2} of {len(line):2}: {' '.join(word.text for word in three)}{'   <-- named page' if three[0].page in base.NAMED else ''}")

    print("\n(b) single words: rare loose classes of the wheel on the pages")
    counts = Counter(base.key(word.text, LEVEL) for word in words)
    per_page = Counter(word.page for word in words)
    wheel_classes = {base.key(word.text, LEVEL) for items in rings.values() for word in items if not word.mark} | {base.key("dairal", LEVEL)}
    for ceiling in RARE:
        rare = {name for name in wheel_classes if 0 < counts[name] <= ceiling}
        total = sum(counts[name] for name in rare)
        on = Counter(word.page for word in words if base.key(word.text, LEVEL) in rare)
        tails = {page: tail(on[page], total * per_page[page] / len(words)) for page in per_page}
        ranked = sorted(per_page, key=lambda page: tails[page])
        print(f"   classes written at most {ceiling} times: {len(rare)} classes, {total} words in the book ({', '.join(sorted(rare))})")
        print("      lowest chance: " + ", ".join(f"{page} {on[page]} (expected {total * per_page[page] / len(words):.1f}, {tails[page]:.1%})" for page in ranked[:8]))
        for page in base.NAMED:
            held = Counter(base.key(word.text, LEVEL) for word in words if word.page == page and base.key(word.text, LEVEL) in rare)
            print(f"      {page:6} {on[page]:2} words, expected {total * per_page[page] / len(words):4.1f}, chance of as many {tails[page]:6.1%}, rank {ranked.index(page) + 1} of {len(ranked)}: {dict(held)}")

    print("\n(c) the 18 runs in the bucket form, level loose")
    bucket = [line for line in base.book("bucket") if next(word for word in line if word is not None).page != "f57v"]
    index = defaultdict(list)
    for line in bucket:
        for at in range(len(line) - 2):
            three = line[at : at + 3]
            if all(word is not None for word in three):
                index[tuple(base.key(word.text, LEVEL) for word in three)].append(three)
    total = named = 0
    for ring, items in rings.items():
        for run in base.runs(items):
            row = tuple(base.key(word.text, LEVEL) for word in run)
            for three in index.get(row, []):
                total += 1
                named += three[0].page in base.NAMED
                print(f"   {ring} {' '.join(word.text for word in run):22} = {' '.join(row):14} at {three[0].where:10} hand {three[0].hand}: {' '.join(word.text for word in three)}")
    print(f"   places {total}, on the named pages {named}")

    print(f"\n(d) the book dealt anew, the opening left in place, {DEALS} deals: the passage and the place in the line")
    rng = random.Random(SEED)
    opening = tuple(base.key(word, LEVEL) for word in controls.OPENING)
    beside = {page: {order[at - 1] if at else page, order[at + 1] if at + 1 < len(order) else page} for at, page in enumerate(order)}
    anchor_pages = set(base.NAMED[:2]) | set().union(*(beside[page] for page in base.NAMED[:2]))
    rows = {tuple(base.key(word.text, LEVEL) for word in run) for items in rings.values() for run in base.runs(items)}
    heads = {row[0] for row in rows}
    keys, pages, blocks, firsts, edges, fixed, slots = [], [], [], [], [], set(), []
    line_on_page = Counter()
    for line in lines:
        page = next(word for word in line if word is not None).page
        number = line_on_page[page]
        line_on_page[page] += 1
        kept = [at for at, word in enumerate(line) if word is not None]
        row = []
        for at, word in enumerate(line):
            if word is None:
                row.append(-1)
                continue

            if (word.page, word.locus) in controls.OPENING_LOCI and at < 3:
                fixed.add(len(keys))
            row.append(len(keys))
            keys.append(base.key(word.text, LEVEL))
            pages.append(word.page)
            blocks.append((word.page, number // BLOCK))
            firsts.append(GLYPHS.findall(word.text)[0])
            edges.append("first" if at == kept[0] else "last" if at == kept[-1] else "inside")
        slots.append(row)

    def places_in(dealt: list[str]):
        found = defaultdict(list)
        for row in slots:
            for at in range(len(row) - 2):
                one = row[at]
                if one < 0 or dealt[one] not in heads:
                    continue

                two, three = row[at + 1], row[at + 2]
                if two < 0 or three < 0:
                    continue

                triple = (dealt[one], dealt[two], dealt[three])
                if triple in rows:
                    found[triple].append(pages[one])
        return found

    nulls = (
        (f"words free inside a block of {BLOCK} lines of a page", lambda at: blocks[at]),
        ("inside the page, same first glyph and same place in the line (first, last, inside)", lambda at: (pages[at], firsts[at], edges[at])),
    )
    for name, pool_of in nulls:
        pools = defaultdict(list)
        for at in range(len(keys)):
            if at not in fixed:
                pools[pool_of(at)].append(at)
        tally, sums = Counter(), Counter()
        for _ in range(DEALS):
            dealt = list(keys)
            for members in pools.values():
                mixed = [keys[at] for at in members]
                rng.shuffle(mixed)
                for at, value in zip(members, mixed):
                    dealt[at] = value
            found_here = places_in(dealt)
            found = controls.judged(list(rows), opening, {}, order, anchor_pages, lambda row: found_here.get(row, ()))
            for key in found:
                sums[key] += found[key]
            tally["f66r has another run"] += found["other runs on f66r"] >= 1
            tally["f86v6 has two other runs"] += found["other runs on f86v6"] >= 2
            tally["f86v5 and f86v6 together have two other runs"] += found["other runs on f86v6"] + found["other runs on f86v5"] >= 2
            tally["f66r has one and f86v5 with f86v6 two"] += found["other runs on f66r"] >= 1 and found["other runs on f86v6"] + found["other runs on f86v5"] >= 2
            tally["at least 3 places of other runs on the named pages"] += found["of them on the named pages"] >= 3
            tally["at least 3 different other runs on the named pages"] += found["different other runs on the named pages"] >= 3
            tally["at least 3 places on the opening's pages and beside"] += found["places on the opening's pages and beside"] >= 3
            tally["at least 3 different other runs on the opening's pages and beside"] += found["different other runs there"] >= 3
            tally["f66r or f86v5 (the opening's own pages) has another run"] += found["other runs on f66r"] + found["other runs on f86v5"] >= 1
            tally["two pages with two different runs (opening counted)"] += found["pages with two different runs (opening counted)"] >= 2
            tally["three on two pages that follow (opening counted)"] += found["most on two pages that follow (opening counted)"] >= 3
            tally["both of the last two"] += found["pages with two different runs (opening counted)"] >= 2 and found["most on two pages that follow (opening counted)"] >= 3
        print(f"\n   null: {name}")
        print("   means: " + "; ".join(f"{key} {sums[key] / DEALS:.2f}" for key in ("places of the other runs", "of them on the named pages", "places on the opening's pages and beside", "other runs on f66r", "other runs on f86v6", "other runs on f86v5")))
        for key, value in tally.items():
            print(f"   {key}: {value} of {DEALS} = {value / DEALS:.2%}")

    print("\n(e) the found rows: places by hand and quire, and the passage of f86v6 around lines 36 to 42")
    quires = {token_page: quire for token_page, quire in page_quires().items()}
    for run in ("daiin otey ofchey", "daiir otey dshdy", "qokar okal okal", "daiin aiin otal"):
        row = tuple(base.key(word, LEVEL) for word in run.split())
        found = [three for line in lines for three in base.runs(line) if tuple(base.key(word.text, LEVEL) for word in three) == row]
        print(f"   {' '.join(row):14} " + "; ".join(f"{three[0].where} (hand {three[0].hand}, quire {quires.get(three[0].page, '?')}) {' '.join(word.text for word in three)} [strict: {' '.join(base.key(word.text, 'strict') for word in three)}]" for three in found))
        print(f"   {'':14} the wheel at strict: {' '.join(base.key(word, 'strict') for word in run.split())}")
    passage = [line for line in lines if line[0] is not None and line[0].page == "f86v6" and line[0].locus.isdigit() and 34 <= int(line[0].locus) <= 44]
    classes = Counter(base.key(word.text, LEVEL) for line in passage for word in line if word is not None)
    size = sum(classes.values())
    page_classes = Counter(base.key(word.text, LEVEL) for word in words if word.page == "f86v6")
    page_size = sum(page_classes.values())
    book_classes = Counter(base.key(word.text, LEVEL) for word in words)
    print(f"   f86v6 lines 34 to 44: {size} words; " + ", ".join(f"{name} {classes[name] / size:.1%} (page {page_classes[name] / page_size:.1%}, book {book_classes[name] / len(words):.1%})" for name in ("N", "kN", "kal", "key", "chy")))
    for line in passage:
        print(f"      {line[0].where:9} " + " ".join(base.key(word.text, LEVEL) if word is not None else "?" for word in line))


def tail(seen: int, expected: float) -> float:
    """
    Chance of at least 'seen' when 'expected' are expected (Poisson).
    """
    if expected <= 0:
        return 1.0 if seen == 0 else 0.0
    return 1.0 - sum(math.exp(-expected) * expected**k / math.factorial(k) for k in range(seen))


def page_quires() -> dict[str, str]:
    import corpus

    return {token.page: token.quire for token in corpus.tokens()}


if __name__ == "__main__":
    main()
