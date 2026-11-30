"""
Do the inscriptions of the f57v wheel end the way language A does, not B? A second reading of a reported finding
(no `e` + `dy` and no `ee` + `dy` on the wheel; in A 0.6 % and 1.3 %, in B 40.4 % and 35.2 %; the endings the wheel
has after `ee` cover 44.5 % of B, 69.8 % of A): an independent second reading of the data (30 Nov 2026).

Text      box.sources.pages(): paragraph text (kind P), RemoteFox's reading where he read the page, ZL elsewhere;
          language and hand of a page as the sources give them. The wheel: box.wheel.cut.items of rings 1, 3, 4.
          Everything in the alphabet of the wheel (second_common: `ch`, `sh` signs of the wheel).
Measure   1. The ending after the last run of `e` (second_common.split_at_last_run), by the length of the run:
             the share of `dy` among the endings after a run of one and of two.
             Beside it the reported split on the written word (first run of exactly two / exactly one `e`, the rest
             of the word as the ending) for the comparison of numbers.
          2. Coverage: the share of the endings after `ee` in a text that are an ending the wheel has after `ee`;
             the same with the endings `dy` left out (is the coverage more than the absence of `dy` once again?).
          3. The whole profile of endings (last unit; last two units) of the items of rings 1, 3, 4 against the
             profile of A and of B: Jensen-Shannon divergence, value = JS(wheel, B) - JS(wheel, A), positive =
             nearer A.
Nulls     for 3: as many words as the wheel has items, of the same lengths in units, drawn from the words of A,
          and from the words of B (1 000 draws each), measured by the same code. The wheel is "like A" when its
          value lies inside the draws from A and outside the draws from B.
Hands     the same for the hands: the wheel against hand 1 (the hand the sources give f57v) and hand 5 (f66r).
Control   none registered: a description with a null. The draws from A and from B are each other's control (a
          sample of A must land nearer A, a sample of B nearer B; printed as the share on the right side).
Merged    nothing; items holding a mark of the row (`v`, `x`, the signs of the row without a letter) are left out.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-30_overeni ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-30_overeni/wheel_endings.py
"""

from __future__ import annotations

import re
import sys
import random
from collections import Counter

import second_common as common
from box import sources
from box.sources import wheel as wheel_source

SEED = 1130
DRAWS = 1000
REPORTED_EE = re.compile(r"(?<!e)ee(?!e)([^e].*)$")
REPORTED_E = re.compile(r"(?<!e)e(?!e)([^e].*)$")
DY = ("d", "y")


def main() -> None:
    book = sources.pages()
    print(sources.banner(book, list(wheel_source.rings()[1])))
    pages = list(book)
    texts = {
        "A": [page for page in pages if page.language == "A"],
        "B": [page for page in pages if page.language == "B"],
        "f66r": [page for page in pages if page.name == "f66r"],
        "hand 1": [page for page in pages if page.hand == "1"],
        "hand 2": [page for page in pages if page.hand == "2"],
        "hand 3": [page for page in pages if page.hand == "3"],
        "hand 5": [page for page in pages if page.hand == "5"],
        "hand 5 without f66r": [page for page in pages if page.hand == "5" and page.name != "f66r"],
    }
    words = {name: common.book_words(found) for name, found in texts.items()}
    items = common.wheel_items()

    print_wheel_runs(items)
    print_dy_shares(words, items)
    print_reported_split(texts)
    print_coverage(words, items)
    print_profiles(words, items)


def print_wheel_runs(items: list[tuple[int, common.Units]]) -> None:
    print("\n1. THE WHEEL: every item of rings 1, 3, 4 with a run of `e` (ring, item, length of the last run, ending)")
    for ring, units in items:
        split = common.split_at_last_run(units)
        if "e" not in units:
            continue

        shown = "run at the end, no ending" if split is None else f"run {split[0]}  ending {common.text_of(split[1])}"
        print(f"  ring {ring}  {common.text_of(units):10s} {shown}")

    with_dy = [common.text_of(units) for _, units in items if units[-2:] == DY]
    print(f"  items of rings 1, 3, 4 read: {len(items)}; ending in `dy` at all: {len(with_dy)} ({', '.join(with_dy)})")


def print_dy_shares(words: dict[str, list[common.Units]], items: list[tuple[int, common.Units]]) -> None:
    print("\n2. `dy` AFTER THE LAST RUN OF `e` (alphabet of the wheel; run of one | run of two | run of three and more)")
    rows = {"wheel 1, 3, 4": [units for _, units in items], **words}
    for name, found in rows.items():
        counted = common.endings_by_run(found)
        cells = []
        for run in (1, 2, 3):
            total = sum(counted[run].values())
            cells.append(f"{counted[run][DY]:5d} of {total:5d} ({percent(counted[run][DY], total)})")
        print(f"  {name:20s} " + " | ".join(cells))


def print_reported_split(texts: dict[str, list]) -> None:
    print("\n   the reported split on the written word (first run of exactly one | exactly two `e`, the rest of the word as the ending)")
    for name in ("A", "B", "f66r"):
        one: Counter[str] = Counter()
        two: Counter[str] = Counter()
        for page in texts[name]:
            for word in page.words():
                if not word.written.isalpha():
                    continue

                found = REPORTED_E.search(word.written)
                if found is not None:
                    one[found.group(1)] += 1

                found = REPORTED_EE.search(word.written)
                if found is not None:
                    two[found.group(1)] += 1

        print(f"  {name:20s} {one['dy']:5d} of {sum(one.values()):5d} ({percent(one['dy'], sum(one.values()))}) | {two['dy']:5d} of {sum(two.values()):5d} ({percent(two['dy'], sum(two.values()))})")


def print_coverage(words: dict[str, list[common.Units]], items: list[tuple[int, common.Units]]) -> None:
    on_wheel = common.endings_by_run([units for _, units in items])
    after_two = set(on_wheel[2])
    after_any = set(on_wheel[1]) | set(on_wheel[2]) | set(on_wheel[3])
    print("\n3. COVERAGE of the endings after `ee` in a text by the endings the wheel has after `ee`")
    print(f"  the wheel's endings after a run of two: {sorted(common.text_of(e) for e in after_two)}")
    print(f"  the wheel's endings after any run:      {sorted(common.text_of(e) for e in after_any)}")
    print("  text                 covered by the wheel's `ee` endings | the same without `dy` | covered by the endings after any run, without `dy`")
    for name in ("A", "B", "f66r", "hand 1", "hand 5"):
        after = common.endings_by_run(words[name])[2]
        total = sum(after.values())
        covered = sum(count for ending, count in after.items() if ending in after_two)
        rest = total - after[DY]
        covered_any = sum(count for ending, count in after.items() if ending in after_any and ending != DY)
        top = ", ".join(f"{common.text_of(ending)} {count}" for ending, count in after.most_common(6))
        print(
            f"  {name:20s} {covered:5d} of {total:5d} ({percent(covered, total)}) | {covered:5d} of {rest:5d} ({percent(covered, rest)}) | {covered_any:5d} of {rest:5d} ({percent(covered_any, rest)})   most frequent: {top}"
        )


def print_profiles(words: dict[str, list[common.Units]], items: list[tuple[int, common.Units]]) -> None:
    print(f"\n4. THE WHOLE PROFILE OF ENDINGS: value = JS(x, second) - JS(x, first) in bits, positive = nearer the first; {DRAWS} draws")
    print(
        "  items            profile     pair              wheel    JS(w,1st) JS(w,2nd) | sample of 1st: mean  sd   [2.5 % .. 97.5 %]  nearer 1st | sample of 2nd: mean  sd  [2.5 % .. 97.5 %]  nearer 2nd | wheel within 1st / 2nd"
    )
    kinds = {
        "all items": [units for _, units in items],
        "items of 2+ signs": [units for _, units in items if len(units) >= common.MIN_WORD_UNITS],
        "ring 1, 2+ signs": [units for ring, units in items if ring == 1 and len(units) >= common.MIN_WORD_UNITS],
    }
    pairs = (("A", "B"), ("hand 1", "hand 5"), ("hand 1", "hand 2"), ("hand 1", "hand 3"), ("hand 5 without f66r", "f66r"))
    for kind, chosen in kinds.items():
        for label, feature in (("last unit", common.last_units(1)), ("last two", common.last_units(2))):
            for first, second in pairs:
                print(profile_row(kind, label, feature, chosen, first, second, words))


def profile_row(kind: str, label: str, feature, chosen: list[common.Units], first: str, second: str, words: dict[str, list[common.Units]]) -> str:
    rng = random.Random(SEED)
    lengths = [len(units) for units in chosen]
    profiles = {name: common.profile(words[name], feature) for name in (first, second)}

    def value(sample: list[common.Units]) -> float:
        own = common.profile(sample, feature)
        return common.jensen_shannon(own, profiles[second]) - common.jensen_shannon(own, profiles[first])

    own = common.profile(chosen, feature)
    wheel = value(chosen)
    cells = []
    inside = []
    for name, sign in ((first, 1), (second, -1)):
        pools = common.by_length(words[name])
        draws = sorted(value(common.sample_of_lengths(pools, lengths, rng)) for _ in range(DRAWS))
        low = draws[int(0.025 * DRAWS)]
        high = draws[int(0.975 * DRAWS) - 1]
        right_side = sum(sign * x > 0 for x in draws) / DRAWS
        cells.append(f"{common.mean(draws):+.3f} {common.spread(draws):.3f} [{low:+.3f} .. {high:+.3f}]  {right_side:.3f}")
        inside.append("yes" if low <= wheel <= high else "no")

    return (
        f"  {kind:16s} {label:10s}  {first + ' / ' + second:28s} {wheel:+.3f}   {common.jensen_shannon(own, profiles[first]):.3f}     {common.jensen_shannon(own, profiles[second]):.3f}"
        f" | {cells[0]} | {cells[1]} | {inside[0]} / {inside[1]}   (n = {len(chosen)})"
    )


def percent(part: int, whole: int) -> str:
    return f"{100 * part / whole:4.1f} %" if whole else "  -   "


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
