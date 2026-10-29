"""
Step 3 of the check: the same kind of statement, with the same freedom, on texts that cannot carry it.

The statement under test: the 17 runs of three of the wheel that the reading was not built on have their places
gathered on f66r, f86v5 and f86v6 (3 of their 8 places, three different runs), the pages that hold the opening
and the page beside one of them.

C0  The three found rows with their words in another order (same classes, so the same pull of the vocabulary):
    where do those rows stand, and what share of each row's places does the vocabulary of the pages put on the
    named pages.
C1  The wheel dealt anew: its words dealt among its word places (marks stay, the three words of the opening
    stay), DEALS_WHEEL deals, across the rings and inside each ring. The dealt runs are no runs of the wheel.
    Counted for the 17 other runs: places in the book, places on the named pages, different runs there; and with
    the opening counted, the reader's questions without naming a page.
C2  The book dealt anew with the opening left where it stands (the reader's nulls dealt it away, so 'two
    different runs on f66r' asked for two chance places where the real page needs one): P words free inside the
    page; M inside the page among places with the same first glyph; S same first and last glyph (the seam
    kept); H free inside the hand. DEALS_BOOK deals each.
C3  Other texts of the book as the source (paragraphs of hand 1, of hands 2 and 3, circle texts; at least WORDS
    words; the first RUNS different runs of three), as the reader took them: his table again, and beside it the
    wheel WITHOUT the opening it was built on.
C4  The same statement on those sources: every run of a source whose row stands on exactly two other pages is an
    'opening' of it (as the wheel's stands on f66r and f86v5). Do the other runs of the source gather on those
    two pages and the pages beside them? Counted: places of the other runs there (T) against all their places
    elsewhere (n), different runs there (D). The wheel: T 3, D 3, n 8.

Text      form clean, level loose, f57v left out of the book. Pages follow each other as in the transcription.
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > ov_controls_run.txt
"""

from __future__ import annotations

import random
import itertools
from collections import Counter
from collections import defaultdict

import corpus
import ov_base as base
from lines import GLYPHS

LEVEL = "loose"
SEED = 20261011
DEALS_WHEEL = 5000
DEALS_BOOK = 400
WORDS = 30
RUNS = 18
OPENING = ("daiin", "otey", "ofchey")
OPENING_LOCI = (("f66r", "50"), ("f86v5", "7"))


def main() -> None:
    rng = random.Random(SEED)
    lines = [line for line in base.book("clean") if next(word for word in line if word is not None).page != "f57v"]
    order = base.page_order(lines)
    beside = {page: {order[at - 1] if at else page, order[at + 1] if at + 1 < len(order) else page} for at, page in enumerate(order)}
    index = defaultdict(list)
    for line in lines:
        for at in range(len(line) - 2):
            three = line[at : at + 3]
            if all(word is not None for word in three):
                index[tuple(base.key(word.text, LEVEL) for word in three)].append(three[0].page)
    opening = tuple(base.key(word, LEVEL) for word in OPENING)
    anchor_pages = set(base.NAMED[:2]) | set().union(*(beside[page] for page in base.NAMED[:2]))
    print(f"book: {len(lines)} loci, {len(order)} pages; the opening row {' '.join(opening)}; pages of the opening and beside them: {sorted(anchor_pages, key=order.index)}")

    rings = base.wheel()
    real_rows = [tuple(base.key(word.text, LEVEL) for word in run) for items in rings.values() for run in base.runs(items)]
    real = judged(real_rows, opening, index, order, anchor_pages)
    print("\nreal wheel: " + shown(real))

    control_orders(real_rows, opening, index, lines)
    control_wheel(rings, opening, index, order, anchor_pages, real, rng)
    control_book(lines, real_rows, opening, order, anchor_pages, rng)
    sources = sources_of()
    control_sources(sources, index, order, real_rows, opening)
    control_anchors(sources, index, order, beside, real, real_rows, opening)


def judged(rows: list[tuple[str, ...]], opening: tuple[str, ...], index: dict, order: list[str], anchor_pages: set[str], places_of=None) -> dict[str, float]:
    """
    What the statement counts, for a set of rows: for the rows other than the opening, and with the opening.
    """
    lookup = places_of or (lambda row: index.get(row, ()))
    on = defaultdict(set)
    others = Counter()
    other_runs_named, other_runs_anchor = set(), set()
    with_places = set()
    for row in dict.fromkeys(rows):
        for page in lookup(row):
            on[page].add(row)
            if row == opening:
                continue

            with_places.add(row)
            others["places"] += 1
            if page in base.NAMED:
                others["named"] += 1
                other_runs_named.add(row)
            if page in anchor_pages:
                others["anchor"] += 1
                other_runs_anchor.add(row)
            others[page] += 1
    different = {page: len(found) for page, found in on.items()}
    different_other = {page: len(found - {opening}) for page, found in on.items()}
    return {
        "other runs with a place": len(with_places),
        "places of the other runs": others["places"],
        "of them on the named pages": others["named"],
        "different other runs on the named pages": len(other_runs_named),
        "places on the opening's pages and beside": others["anchor"],
        "different other runs there": len(other_runs_anchor),
        "other runs on f66r": different_other.get("f66r", 0),
        "other runs on f86v6": different_other.get("f86v6", 0),
        "other runs on f86v5": different_other.get("f86v5", 0),
        "most other runs on one page": max(different_other.values(), default=0),
        "pages with two different runs (opening counted)": sum(value >= 2 for value in different.values()),
        "most on two pages that follow (opening counted)": max((len(on.get(one, set()) | on.get(two, set())) for one, two in zip(order, order[1:])), default=0),
        "most other runs on two pages that follow": max((len((on.get(one, set()) | on.get(two, set())) - {opening}) for one, two in zip(order, order[1:])), default=0),
    }


def shown(found: dict[str, float]) -> str:
    return "; ".join(f"{name} {value}" for name, value in found.items())


def control_orders(real_rows: list, opening: tuple[str, ...], index: dict, lines: list) -> None:
    print("\n########## C0: the found rows with their words in another order")
    words_on, classes_on, windows = Counter(), defaultdict(Counter), Counter()
    for line in lines:
        for at, word in enumerate(line):
            if word is not None:
                words_on[word.page] += 1
                classes_on[word.page][base.key(word.text, LEVEL)] += 1
            if at + 2 < len(line) and all(item is not None for item in line[at : at + 3]):
                windows[line[at].page] += 1

    def by_vocabulary(row: tuple[str, ...]) -> tuple[float, float]:
        everywhere = named = 0.0
        for page, count in windows.items():
            value = float(count)
            for name in row:
                value *= classes_on[page][name] / words_on[page]
            everywhere += value
            named += value if page in base.NAMED else 0.0
        return everywhere, named

    total = named_total = 0
    for row in [row for row in dict.fromkeys(real_rows) if index.get(row)]:
        everywhere, named = by_vocabulary(row)
        places = index[row]
        print(f"   {'BUILT ON' if row == opening else 'found   '} {' '.join(row):14} places {len(places):2}, named {sum(page in base.NAMED for page in places)}; the vocabulary puts {named / everywhere:5.1%} of its places on the named pages ({everywhere:.2f} places, {named:.3f} named)")
        if row == opening:
            continue

        for other in sorted(set(itertools.permutations(row)) - {row}):
            places = index.get(other, [])
            total += len(places)
            named_total += sum(page in base.NAMED for page in places)
            print(f"            other order {' '.join(other):14} places {len(places):2}, named {sum(page in base.NAMED for page in places)}: {dict(Counter(page for page in places if page in base.NAMED))}")
    print(f"   the three found rows in their other orders: places {total}, on the named pages {named_total} = {named_total / total:.1%}; the named pages hold {sum(windows[page] for page in base.NAMED) / sum(windows.values()):.1%} of the windows of three")


def control_wheel(rings: dict, opening: tuple[str, ...], index: dict, order: list[str], anchor_pages: set[str], real: dict, rng: random.Random) -> None:
    print(f"\n########## C1: the wheel dealt anew, {DEALS_WHEEL} deals (marks stay, the opening stays)")
    for name, pools in (("across the rings", lambda ring: "all"), ("inside each ring", lambda ring: ring)):
        counts = Counter()
        sums = Counter()
        shares = []
        for _ in range(DEALS_WHEEL):
            dealt = dealt_wheel(rings, pools, rng)
            rows = [tuple(base.key(word.text, LEVEL) for word in run) for items in dealt.values() for run in base.runs(items)]
            found = judged(rows, opening, index, order, anchor_pages)
            for key in found:
                sums[key] += found[key]
            counts["other runs with a place at least 3"] += found["other runs with a place"] >= 3
            counts["at least 3 places of other runs on the named pages"] += found["of them on the named pages"] >= 3
            counts["at least 3 different other runs on the named pages"] += found["different other runs on the named pages"] >= 3
            counts["at least 2 different other runs on the named pages"] += found["different other runs on the named pages"] >= 2
            counts["at least 3 places on the opening's pages and beside"] += found["places on the opening's pages and beside"] >= 3
            counts["at least 3 different other runs on the opening's pages and beside"] += found["different other runs there"] >= 3
            counts["a page with two other runs"] += found["most other runs on one page"] >= 2
            counts["two pages with two different runs (opening counted)"] += found["pages with two different runs (opening counted)"] >= 2
            counts["three on two pages that follow (opening counted)"] += found["most on two pages that follow (opening counted)"] >= 3
            counts["both of the last two"] += found["pages with two different runs (opening counted)"] >= 2 and found["most on two pages that follow (opening counted)"] >= 3
            if found["places of the other runs"]:
                shares.append((found["of them on the named pages"], found["places of the other runs"]))
            few = 4 <= found["places of the other runs"] <= 16
            counts["deals with 4 to 16 places of other runs"] += few
            counts["of them with at least 3 on the named pages"] += few and found["of them on the named pages"] >= 3
            counts["of them with at least 3 different runs on the named pages"] += few and found["different other runs on the named pages"] >= 3
        print(f"\n   dealt {name}")
        print("   means: " + "; ".join(f"{key} {sums[key] / DEALS_WHEEL:.2f} (real {real[key]})" for key in ("other runs with a place", "places of the other runs", "of them on the named pages", "different other runs on the named pages", "places on the opening's pages and beside")))
        pooled_named, pooled_all = sum(one for one, _ in shares), sum(two for _, two in shares)
        print(f"   of all places of dealt runs, on the named pages: {pooled_named} of {pooled_all} = {pooled_named / pooled_all:.1%} (real {real['of them on the named pages']} of {real['places of the other runs']})")
        for key, value in counts.items():
            print(f"   {key}: {value} of {DEALS_WHEEL} = {value / DEALS_WHEEL:.2%}")


def dealt_wheel(rings: dict, pool_of, rng: random.Random) -> dict:
    pools = defaultdict(list)
    for ring, items in rings.items():
        for at, word in enumerate(items):
            if not word.mark and not (ring == "R3" and at < 3):
                pools[pool_of(ring)].append(word.text)
    for pool in pools.values():
        rng.shuffle(pool)
    out = {}
    for ring, items in rings.items():
        out[ring] = [word if word.mark or (ring == "R3" and at < 3) else base.Word(pools[pool_of(ring)].pop(), word.page, word.locus, word.kind, word.hand) for at, word in enumerate(items)]
    return out


def control_book(lines: list, real_rows: list, opening: tuple[str, ...], order: list[str], anchor_pages: set[str], rng: random.Random) -> None:
    print(f"\n########## C2: the book dealt anew, the opening left in place, {DEALS_BOOK} deals each")
    keys, pages, hands, firsts, lasts, fixed = [], [], [], [], [], set()
    slots = []
    for line in lines:
        row = []
        for at, word in enumerate(line):
            if word is None:
                row.append(-1)
                continue

            signs = GLYPHS.findall(word.text)
            if (word.page, word.locus) in OPENING_LOCI and at < 3:
                fixed.add(len(keys))
            row.append(len(keys))
            keys.append(base.key(word.text, LEVEL))
            pages.append(word.page)
            hands.append(word.hand)
            firsts.append(signs[0])
            lasts.append(signs[-1])
        slots.append(row)
    rows = set(real_rows)
    heads = {row[0] for row in rows}
    print(f"   {len(keys)} words, {len(fixed)} of them left in place")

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

    real_found = places_in(keys)
    real = judged(list(rows), opening, {}, order, anchor_pages, lambda row: real_found.get(row, ()))
    print("   real: " + shown(real))
    nulls = (
        ("P, words free inside the page", lambda at: pages[at]),
        ("M, inside the page, same first glyph", lambda at: (pages[at], firsts[at])),
        ("S, inside the page, same first and last glyph (the seam kept)", lambda at: (pages[at], firsts[at], lasts[at])),
        ("H, words free inside the hand", lambda at: hands[at]),
    )
    for name, pool_of in nulls:
        pools = defaultdict(list)
        for at in range(len(keys)):
            if at not in fixed:
                pools[pool_of(at)].append(at)
        counts, sums = Counter(), Counter()
        for _ in range(DEALS_BOOK):
            dealt = list(keys)
            for members in pools.values():
                mixed = [keys[at] for at in members]
                rng.shuffle(mixed)
                for at, value in zip(members, mixed):
                    dealt[at] = value
            found_here = places_in(dealt)
            found = judged(list(rows), opening, {}, order, anchor_pages, lambda row: found_here.get(row, ()))
            for key in found:
                sums[key] += found[key]
            counts["f66r has another run"] += found["other runs on f66r"] >= 1
            counts["f86v6 has two other runs"] += found["other runs on f86v6"] >= 2
            counts["f86v5 and f86v6 together have two other runs"] += found["other runs on f86v6"] + found["other runs on f86v5"] >= 2
            counts["f66r has one and f86v5 with f86v6 two"] += found["other runs on f66r"] >= 1 and found["other runs on f86v6"] + found["other runs on f86v5"] >= 2
            counts["at least 3 places of other runs on the named pages"] += found["of them on the named pages"] >= 3
            counts["at least 3 different other runs on the named pages"] += found["different other runs on the named pages"] >= 3
            counts["at least 2 places of other runs on the named pages"] += found["of them on the named pages"] >= 2
            counts["at least 3 places on the opening's pages and beside"] += found["places on the opening's pages and beside"] >= 3
            counts["at least 3 different other runs on the opening's pages and beside"] += found["different other runs there"] >= 3
            counts["f66r or f86v5 (the opening's own pages) has another run"] += found["other runs on f66r"] + found["other runs on f86v5"] >= 1
            counts["some page has two other runs"] += found["most other runs on one page"] >= 2
            counts["two pages with two different runs (opening counted)"] += found["pages with two different runs (opening counted)"] >= 2
            counts["three on two pages that follow (opening counted)"] += found["most on two pages that follow (opening counted)"] >= 3
            counts["both of the last two"] += found["pages with two different runs (opening counted)"] >= 2 and found["most on two pages that follow (opening counted)"] >= 3
        print(f"\n   null {name}")
        print("   means: " + "; ".join(f"{key} {sums[key] / DEALS_BOOK:.2f} (real {real[key]})" for key in ("places of the other runs", "of them on the named pages", "places on the opening's pages and beside", "other runs on f66r", "other runs on f86v6", "other runs on f86v5")))
        for key, value in counts.items():
            print(f"   {key}: {value} of {DEALS_BOOK} = {value / DEALS_BOOK:.2%}")


def sources_of() -> dict[tuple[str, tuple], list[list[base.Word | None]]]:
    """
    The texts of the book taken as sources: paragraphs of hand 1, of hands 2 and 3, and circle texts, each as its
    lines (None where a word was dropped as noise).
    """
    sources = defaultdict(list)
    here, paragraph, closing = None, 0, False
    current: dict[tuple[str, str], list] = {}
    names: dict[tuple[str, str], tuple[str, tuple]] = {}
    for token in corpus.tokens():
        if token.page == "f57v":
            continue

        locus = (token.page, token.locus)
        if locus != here:
            starts_new = here is None or token.page != here[0] or closing or token.opens or token.mark in "@*" or token.kind != "P"
            paragraph += bool(starts_new)
            here, closing = locus, bool(token.closes)
            current[locus] = []
            if token.kind == "C":
                names[locus] = ("circle texts", (token.page, token.locus))
            elif token.kind == "P" and token.hand == "1":
                names[locus] = ("paragraphs of hand 1", (token.page, paragraph))
            elif token.kind == "P" and token.hand in "23":
                names[locus] = ("paragraphs of hands 2 and 3", (token.page, paragraph))
        current[locus].append(None if token.noise != "-" else base.Word(token.stem, token.page, token.locus, token.kind, token.hand))
    for locus, line in current.items():
        if locus in names and any(word is not None for word in line):
            sources[names[locus]].append(line)
    return sources


def rows_of(text: list[list[base.Word | None]]) -> list[tuple[str, ...]]:
    rows = []
    for line in text:
        for run in base.runs(line):
            row = tuple(base.key(word.text, LEVEL) for word in run)
            if row not in rows:
                rows.append(row)
    return rows


def control_sources(sources: dict, index: dict, order: list[str], real_rows: list, opening: tuple[str, ...]) -> None:
    print(f"\n########## C3: other texts of the book as the source, the first {RUNS} runs each")
    table = defaultdict(list)
    for (kind, name), text in sources.items():
        rows = rows_of(text)
        if sum(1 for line in text for word in line if word is not None) < WORDS or len(rows) < RUNS:
            continue

        table[kind].append((name, measured(rows[:RUNS], name[0], index, order)))
    wheel_all = measured(list(dict.fromkeys(real_rows)), "f57v", index, order)
    wheel_other = measured([row for row in dict.fromkeys(real_rows) if row != opening], "f57v", index, order)
    print("   the wheel, all 18 runs:           " + shown(wheel_all))
    print("   the wheel without the opening:    " + shown(wheel_other))
    every = [found for rows in table.values() for _, found in rows]
    for kind, rows in list(table.items()) + [("all sources", [(None, found) for found in every])]:
        found = [item for _, item in rows]
        print(f"\n   {kind}: {len(found)} sources")
        for key in ("runs with a place elsewhere", "most different runs on one page", "most on two pages that follow", "pages with two different runs", "different runs on the named pages", "places on the named pages"):
            counts = Counter(item[key] for item in found)
            print(f"      {key:36} " + ", ".join(f"{value}: {times}" for value, times in sorted(counts.items())))
        for low, high in ((6, 14), (8, 12), (10, 20), (4, 16)):
            few = [item for item in found if low <= item["pages times runs"] <= high]
            print(f"      runs standing on {low} to {high} pages in all: {len(few)} sources; two pages with two runs {sum(item['pages with two different runs'] >= 2 for item in few)}; three on two pages that follow {sum(item['most on two pages that follow'] >= 3 for item in few)}; both {sum(item['pages with two different runs'] >= 2 and item['most on two pages that follow'] >= 3 for item in few)}; a page with two runs {sum(item['most different runs on one page'] >= 2 for item in few)}; two on two pages that follow {sum(item['most on two pages that follow'] >= 2 for item in few)}; with two different runs on the named pages {sum(item['different runs on the named pages'] >= 2 for item in few)}; with three {sum(item['different runs on the named pages'] >= 3 for item in few)}")


def measured(rows: list[tuple[str, ...]], own_page: str, index: dict, order: list[str]) -> dict[str, int]:
    on = defaultdict(set)
    places_named = 0
    for row in rows:
        for page in index.get(row, ()):
            if page != own_page:
                on[page].add(row)
                places_named += page in base.NAMED
    return {
        "runs with a place elsewhere": len({row for found in on.values() for row in found}),
        "most different runs on one page": max((len(found) for found in on.values()), default=0),
        "most on two pages that follow": max((len(on.get(one, set()) | on.get(two, set())) for one, two in zip(order, order[1:])), default=0),
        "pages with two different runs": sum(len(found) >= 2 for found in on.values()),
        "pages times runs": sum(len(found) for found in on.values()),
        "different runs on the named pages": len(set().union(*(on.get(page, set()) for page in base.NAMED))),
        "places on the named pages": places_named,
    }


def control_anchors(sources: dict, index: dict, order: list[str], beside: dict, real: dict, real_rows: list, opening: tuple[str, ...]) -> None:
    print("\n########## C4: the same statement on other sources: a run standing on exactly two other pages is the 'opening'")
    print(f"   the wheel: T {real['places on the opening\'s pages and beside']}, D {real['different other runs there']}, n {real['places of the other runs']}")
    tally = defaultdict(Counter)
    examples = []
    for (kind, name), text in sources.items():
        rows = rows_of(text)
        if sum(1 for line in text for word in line if word is not None) < WORDS or len(rows) < RUNS:
            continue

        rows = rows[:RUNS]
        elsewhere = {row: [page for page in index.get(row, ()) if page != name[0]] for row in rows}
        for anchor in rows:
            pages = set(elsewhere[anchor])
            if len(pages) != 2:
                continue

            near = set(pages) | set().union(*(beside[page] for page in pages)) - {name[0]}
            there = [(row, page) for row in rows if row != anchor for page in elsewhere[row] if page in near]
            total = sum(len(elsewhere[row]) for row in rows if row != anchor)
            different = len({row for row, _ in there})
            for group in (kind, "all sources"):
                cell = tally[group]
                cell["openings"] += 1
                cell["T"] += len(there)
                cell["n"] += total
                cell["T at least 3"] += len(there) >= 3
                cell["D at least 3"] += different >= 3
                cell["D at least 2"] += different >= 2
                few = 4 <= total <= 16
                cell["openings with n 4 to 16"] += few
                cell["of them T at least 3"] += few and len(there) >= 3
                cell["of them D at least 3"] += few and different >= 3
                cell["of them D at least 2"] += few and different >= 2
                cell["T in those"] += len(there) if few else 0
                cell["n in those"] += total if few else 0
            if 4 <= total <= 16 and different >= 3 and len(examples) < 12:
                examples.append(f"{kind} {name}: opening {' '.join(anchor)} on {sorted(pages, key=order.index)}; other runs there: " + "; ".join(f"{' '.join(row)} @ {page}" for row, page in there) + f" (T {len(there)}, D {different}, n {total})")
    for group, cell in tally.items():
        print(f"\n   {group}: {cell['openings']} openings")
        print(f"      places of the other runs on the opening's pages and beside: {cell['T']} of {cell['n']} = {cell['T'] / cell['n']:.1%}")
        print(f"      T at least 3: {cell['T at least 3']}; D at least 3: {cell['D at least 3']}; D at least 2: {cell['D at least 2']}")
        if cell["openings with n 4 to 16"]:
            print(f"      openings whose other runs have 4 to 16 places (the wheel: 8): {cell['openings with n 4 to 16']}; T at least 3: {cell['of them T at least 3']}; D at least 3: {cell['of them D at least 3']}; D at least 2: {cell['of them D at least 2']}; share of their places there {cell['T in those']} of {cell['n in those']} = {cell['T in those'] / cell['n in those']:.1%}")
    print("\n   examples (other runs with 4 to 16 places, at least three different runs on the opening's pages and beside):")
    for example in examples:
        print("      " + example)


if __name__ == "__main__":
    main()
