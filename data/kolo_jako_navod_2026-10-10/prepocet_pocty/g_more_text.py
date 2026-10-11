"""
Second count, the ledgers extended on the text: more places where the hypotheses of the report 'pocty' fit
and do not fit.

  exact row     six neighbouring words with the counts 3 3 2 2 1 0 in the lines and circles of the book,
                against the words of every line in a new order
  circles       circular texts with a whole descent
  centre        the counts of the inscriptions of the centre and of the column of words of f66r
  series order  the second series of ring 3 in every order against the first: shared glyphs in a row
  f49v          the first word of the line after the single sign of the column
  single sign   in the book: the word after a single sign standing alone, with ee or eee
  joined        on f66r and by sheet: two curves after k and t, loose and joined; do sheets with more ee
                after the tall sign have fewer benches after it
  aiir          lines with aiir one after another elsewhere in the book; aiir before ar inside a line;
                the forms of hand 5 page by page
  leaf k and t  f66r paragraph by paragraph: words with k and words with t

Text: raw transcription (label_pages.read). Curves: e one, a bench two, a bench with a tall sign inside two.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import math
import random
import itertools
import label_pages
import wheel_common as common
from collections import Counter
from collections import defaultdict

ROW = [3, 3, 2, 2, 1, 0]
DEALS = 200
FIRST = ("ofchey", "shes", "okeeod", "lkeeol", "dkedar", "aros")
SECOND = ("chedaiin", "eeety", "deeodal", "tchor", "tedar", "dal")
CENTRE = ("otodaram", "oparairdly", "olkeedal", "otardaly", "arkaldy", "aralarar", "okeely", "ocfhor", "okear")
COLUMN = ("rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral")
PARAGRAPHS = {"1": range(50, 57), "2": range(57, 63), "3": range(63, 67), "4": range(67, 70), "5": range(70, 82)}

Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    rng = random.Random(49)
    lines = [(page, line) for page in pages.values() for line in page.lines if line.words]

    print("## exact row 3 3 2 2 1 0 in six neighbouring words")
    for label, chosen in (("paragraph lines", [list(line.words) for page, line in lines if line.kind.startswith("P")]), ("circles (kind C) without f57v", [list(line.words) for page, line in lines if line.kind[0] == "C" and page.name != "f57v"])):
        found = [(place, text) for text in chosen for place in exact(text)]
        dealt = [sum(len(exact(rng.sample(text, len(text)))) for text in chosen) for _ in range(DEALS)]
        print(f"  {label}: {len(found)} places in {len(chosen)} texts; words of every text in a new order: mean {sum(dealt) / DEALS:.2f}, as many or more in {sum(d >= len(found) for d in dealt)} of {DEALS}")
    for page, line in lines:
        for place in exact(list(line.words)):
            print(f"    {line.locus} ({line.kind}, hand {page.hand}): {' '.join(''.join(word) for word in line.words[place : place + 6])}")
    print()

    print("## circles with a whole descent (starts with exactly three; with three or more), kind C without f57v, eight words and more")
    circles = [list(line.words) for page, line in lines if line.kind[0] == "C" and page.name != "f57v" and len(line.words) >= 8]
    for label, strict in (("exactly three", True), ("three or more", False)):
        found = sum(descends(text, strict) for text in circles)
        dealt = [sum(descends(rng.sample(text, len(text)), strict) for text in circles) for _ in range(DEALS)]
        print(f"  {label}: {found} of {len(circles)} texts; words in a new order: mean {sum(dealt) / DEALS:.1f}, as many or more in {sum(d >= found for d in dealt)} of {DEALS}")
    print()

    print("## the centre and the column of words")
    print("  centre: " + ", ".join(f"{text} {common.curves(common.glyphs(text), 2, 2)}" for text in CENTRE))
    print("  column of f66r: " + ", ".join(f"{text} {common.curves(common.glyphs(text), 2, 2)}" for text in COLUMN))
    print()

    print("## the second series in every order against the first: glyphs shared in a row, station by station")
    drawn = shared_total(SECOND)
    orders = list(itertools.permutations(SECOND))
    as_much = sum(shared_total(order) >= drawn for order in orders)
    print(f"  as drawn: {[shared(a, b) for a, b in zip(FIRST, SECOND)]} = {drawn}; of the {len(orders)} orders {as_much} share as much")
    kept = [order for order in orders if [common.curves(common.glyphs(text)) for text in order] == ROW]
    print(f"  orders that keep the counts 3 3 2 2 1 0: {len(kept)}; of them as much shared as drawn: {sum(shared_total(order) >= drawn for order in kept)}: " + "; ".join(f"{' '.join(order)} = {shared_total(order)}" for order in kept))
    print()

    print("## f49v: the first word of the line after the sign of the column")
    signs = [line for line in pages["f49v"].lines]
    long_first = total = long_rest = rest = 0
    listed = []
    for before, line in zip(signs, signs[1:]):
        if not line.kind.startswith("P") or not before.kind.startswith("L") or not line.words:
            continue

        total += 1
        long_first += common.run_of_e(line.words[0]) >= 2
        long_rest += sum(common.run_of_e(word) >= 2 for word in line.words[1:])
        rest += len(line.words) - 1
        listed.append(f"{''.join(before.words[0]) if before.words else '?'}:{''.join(line.words[0])}({common.curves(line.words[0], 2, 2)})")
    print(f"  lines after a sign {total}; first word with ee or eee {long_first}; other words {long_rest} of {rest}")
    print("  " + " ".join(listed))
    print()

    print("## in the book: the word after a single sign standing alone (paragraph lines), with ee or eee")
    for hand in ("1", "2", "3", "4", "5"):
        after, other = Counter(), Counter()
        for page, line in lines:
            if page.hand != hand or not line.kind.startswith("P"):
                continue

            for place, word in enumerate(line.words):
                if len(word) == 1 or place == 0:
                    continue

                (after if len(line.words[place - 1]) == 1 else other)[common.run_of_e(word) >= 2] += 1
        print(f"  hand {hand}: after a single sign {after[True]} of {sum(after.values())} ({share(after[True], sum(after.values()))}); after a word {other[True]} of {sum(other.values())} ({share(other[True], sum(other.values()))})")
    print()

    print("## two curves after k and t on f66r, and by sheet")
    leaf = [line for line in pages["f66r"].lines if line.kind.startswith("P")]
    counts = tally_two(["".join(word) for line in leaf for word in line.words])
    print(f"  f66r: after t joined {counts['t', 'bench']} loose {counts['t', 'ee']} ({share(counts['t', 'bench'], counts['t', 'bench'] + counts['t', 'ee'])}); after k joined {counts['k', 'bench']} loose {counts['k', 'ee']} ({share(counts['k', 'bench'], counts['k', 'bench'] + counts['k', 'ee'])})")
    for hand_set in ("2", "3", "1"):
        by_sheet = defaultdict(list)
        for page, line in lines:
            if page.hand in hand_set and line.kind.startswith("P"):
                by_sheet[page.sheet] += ["".join(word) for word in line.words]
        xs, ys, zs = [], [], []
        for sheet, words in by_sheet.items():
            found = tally_two(words)
            tall = sum(len(re.findall(r"(?<!c)[kt]", word)) for word in words)
            if tall < 100:
                continue

            xs.append((found["k", "ee"] + found["t", "ee"]) / tall)
            ys.append((found["k", "bench"] + found["t", "bench"]) / tall)
            zs.append((found["k", "bench"] + found["t", "bench"]) / max(found["k", "bench"] + found["t", "bench"] + found["k", "ee"] + found["t", "ee"], 1))
        print(f"  hand {hand_set}: sheets with 100 and more k, t: {len(xs)}; share of k, t followed by ee against share followed by a bench: r {pearson(xs, ys):+.2f}; ee per tall sign {min(xs):.2f} to {max(xs):.2f}, bench per tall sign {min(ys):.2f} to {max(ys):.2f}, joined of the two {min(zs):.0%} to {max(zs):.0%}")
    print()

    print("## aiir: lines with aiir one after another (paragraph lines of one page)")
    stretches = []
    for page in pages.values():
        flags = [(line.locus, has_form(line.words, "aiir"), has_form(line.words, "ar")) for line in page.lines if line.kind.startswith("P") and line.words]
        run = []
        for locus, aiir, _ in flags + [("", False, False)]:
            if aiir:
                run.append(locus)
                continue

            if len(run) >= 3:
                stretches.append((page.name, page.hand, run))
            run = []
    print(f"  stretches of three and more lines with aiir in each: {len(stretches)}: " + "; ".join(f"{name} (hand {hand}) {run[0]} to {run[-1]} ({len(run)} lines)" for name, hand, run in stretches))
    total_lines = sum(1 for page, line in lines if line.kind.startswith("P"))
    with_aiir = sum(1 for page, line in lines if line.kind.startswith("P") and has_form(line.words, "aiir"))
    print(f"  paragraph lines {total_lines}, with aiir {with_aiir}")
    dealt_runs = []
    by_page = defaultdict(list)
    for page, line in lines:
        if line.kind.startswith("P"):
            by_page[page.name].append(has_form(line.words, "aiir"))
    for _ in range(DEALS):
        found = 0
        for flags in by_page.values():
            mixed = rng.sample(flags, len(flags))
            found += longest(mixed) >= 5
        dealt_runs.append(found)
    print(f"  pages with five and more such lines in a row: {sum(longest(flags) >= 5 for flags in by_page.values())}; lines of every page in a new order: mean {sum(dealt_runs) / DEALS:.2f}, one or more in {sum(d >= 1 for d in dealt_runs)} of {DEALS}")
    order = Counter()
    for page, line in lines:
        if not line.kind.startswith("P"):
            continue

        first_aiir = first_place(line.words, "aiir")
        first_ar = first_place(line.words, "ar")
        if first_aiir is not None and first_ar is not None:
            order["aiir first" if first_aiir < first_ar else "ar first"] += 1
    print(f"  lines of the book with both aiir and ar: {dict(order)}")
    for line in leaf:
        number = int(line.locus.split(".")[1])
        if 57 <= number <= 62:
            print(f"    {line.locus}: " + " ".join(f"{place + 1}:{''.join(word)}" for place, word in enumerate(line.words) if family(word)))
    print("  hand 5 page by page (ain / aiin / ar / air / aiir):")
    for page in pages.values():
        if page.hand != "5":
            continue

        found = Counter(form for line in page.lines if line.kind.startswith("P") for word in line.words for form in family(word))
        print(f"    {page.name}: {found['ain']} / {found['aiin']} / {found['ar']} / {found['air']} / {found['aiir']}")
    print()

    print("## f66r paragraph by paragraph: words whose first tall sign is k and t (p, f apart)")
    for name, numbers in PARAGRAPHS.items():
        found = Counter()
        opening = None
        for line in leaf:
            number = int(line.locus.split(".")[1])
            if number not in numbers:
                continue

            if number == numbers.start:
                opening = "".join(line.words[0])
            for word in line.words:
                found[common.tall_of(word) or "-"] += 1
        print(f"  paragraph {name} (opens with {opening}): k {found['k']}, t {found['t']}, p {found['p']}, f {found['f']}; t of k and t {share(found['t'], found['k'] + found['t'])}")


def exact(text: list[Word]) -> list[int]:
    counts = [common.curves(word, 2, 2) for word in text]
    return [place for place in range(len(counts) - 5) if counts[place : place + 6] == ROW]


def descends(text: list[Word], strict: bool) -> bool:
    raw = [common.curves(word, 2, 2) for word in text]
    for start, value in enumerate(raw):
        if value != 3 and (strict or value < 3):
            continue

        seen = {3}
        for place in range(start + 1, min(start + 6, len(raw))):
            if raw[place] > raw[place - 1]:
                break

            seen.add(min(raw[place], 3))
            if seen == {0, 1, 2, 3}:
                return True
    return False


def shared(one: str, other: str) -> int:
    """
    The longest row of glyphs the two words have in common.
    """
    a, b = common.glyphs(one), common.glyphs(other)
    best = 0
    for i in range(len(a)):
        for j in range(len(b)):
            length = 0
            while i + length < len(a) and j + length < len(b) and a[i + length] == b[j + length]:
                length += 1
            best = max(best, length)
    return best


def shared_total(order: tuple[str, ...]) -> int:
    return sum(shared(a, b) for a, b in zip(FIRST, order))


def tally_two(words: list[str]) -> Counter:
    counts = Counter()
    for word in words:
        for tall in "kt":
            counts[tall, "ee"] += len(re.findall(tall + r"ee(?!e)", word))
            counts[tall, "bench"] += len(re.findall(tall + r"(?:ch|sh)", word))
    return counts


def family(word: Word) -> list[str]:
    out = []
    for place, glyph in enumerate(word):
        if glyph != "a":
            continue

        following = word[place + 1 : place + 3]
        if following and following[0] in ("n", "r", "l", "m"):
            out.append("a" + following[0])
        elif len(following) == 2 and set(following[0]) == {"i"} and following[1] in ("n", "r", "l", "m"):
            out.append("a" + following[0] + following[1])
    return out


def has_form(words: list[Word], form: str) -> bool:
    return any(form in family(word) for word in words)


def first_place(words: list[Word], form: str) -> int | None:
    return next((place for place, word in enumerate(words) if form in family(word)), None)


def longest(flags: list[bool]) -> int:
    best = now = 0
    for flag in flags:
        now = now + 1 if flag else 0
        best = max(best, now)
    return best


def share(part: int, whole: int) -> str:
    return f"{part / whole:.1%}" if whole else "-"


def pearson(xs: list[float], ys: list[float]) -> float:
    if len(xs) < 3:
        return float("nan")

    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else float("nan")


if __name__ == "__main__":
    main()
