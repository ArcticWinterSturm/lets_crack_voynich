"""
x against the other signs of the book: does x stand in words as an ordinary sign does, and as which one?

Asked after the look x_in_the_book.py, which read "the word without x is a word of the book" as a property
of x. Six tables; all but the third give every sign of SIGNS, so that x is read beside ordinary signs:

1. Taken out: where in its word the sign stands (first, inside, last, alone); in how many of its standings
   the word with that one sign taken out is a word of the book (at all, and COMMON times or more), all
   standings and standings at the start of a word apart; how often o or a stands right after it when anything
   does; the share of its standings that hand 1 wrote.
2. Together: pairs of standings of the sign on one line and on one page, counted, and expected when the same
   number of standings is dealt over all places of signs in the book (pairs of standings times the sum of
   squared shares of the lines, or of the pages); "times" says how much more the sign keeps together.
3. x by hand: the pages and signs of the hand, its standings of x and the pages they stand on; pairs on one
   page, counted and expected when the standings of the hand are dealt over the pages of that hand; pairs on
   one line, counted and expected when the standings of each page are dealt over that page, which takes off
   what the choice of pages explains. And the hand of the page of the wheel.
4. Like which sign: the surroundings of x (the sign before it or the start of the word, the sign after it or
   the end) against the surroundings of every other sign, as the total variation distance of the two
   distributions, for the sign before, for the sign after and for both. Control with a known answer: DRAWS
   times, as many standings as x has are drawn from the standings of the sign itself and measured the same
   way; "as far" is the share of draws at least as far from the sign as x is. A share near zero says x does
   not stand as that sign does. The row "nothing" is the places between two signs of a word, before its first
   sign and after its last: where a sign put into finished words regardless of them would stand.
5. Like which pair of signs (RemoteFox: the rules are pairs, never one sign): the same against every pair of
   neighbouring signs that stands MIN_STANDINGS times or more; the PAIRS_SHOWN nearest by both sides are
   printed, and the number of pairs x cannot be told from (as far in NOT_TOLD of the draws or more).
6. What follows the sign when the space of the transliteration is counted through: the sign after it in its
   word, or, when it ends its word, the first sign of the next word of the line; the share of o and a.

In tables 4 to 6 standings alone (the whole word is the sign, or the pair) are left out, for x and for the
others: three of the four of x are signs of the column on f66r, which is a list of signs. The draws are taken
from the same standings the distribution is counted from, so for a sign with few standings (g, f) they come
out a little nearer than a second book would give.

The text is the raw transliteration (label_pages.read(), every kind of locus, nothing merged), f57v left out.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python kolo_jako_navod_2026-10-10/hlavni/x_against_other_signs.py > kolo_jako_navod_2026-10-10/hlavni/x_against_other_signs_run.txt
"""

from __future__ import annotations

import random
import label_pages
from math import comb
from operator import itemgetter
from collections import Counter
from dataclasses import dataclass

WHEEL_PAGE = "f57v"
ASKED = "x"
SIGNS = ("x", "s", "d", "y", "q", "o", "l", "r", "k", "t", "p", "f", "m", "g", "ch", "sh", "a", "e", "n")
COMMON = 5
TAILS = ("o", "a")
START = "start"
END = "end"
LINE_END = "end of the line"
NOTHING = "nothing"
VIEWS = (itemgetter(0), itemgetter(1), itemgetter(0, 1))
DRAWS = 2000
SEED = 20261012
MIN_STANDINGS = 100
PAIRS_SHOWN = 15
NOT_TOLD = 0.05


def main() -> None:
    book = label_pages.read()
    pages = [page for page in book.values() if page.name != WHEEL_PAGE]
    standings = standings_of(pages)

    print_taken_out(pages, standings)
    print_together(pages, standings)
    print_hands_of_the_asked(book, pages, standings[ASKED])

    rng = random.Random(SEED)
    asked = surroundings(standings[ASKED])
    print_like_which_sign(asked, standings, surroundings_of_nothing(pages), rng)
    print_like_which_pair(asked, surroundings_of_pairs(pages), rng)
    print_after_through_the_space(standings)


def standings_of(pages: list[label_pages.Page]) -> dict[str, list[Standing]]:
    found: dict[str, list[Standing]] = {sign: [] for sign in SIGNS}
    for page in pages:
        for line in page.lines:
            for which, word in enumerate(line.words):
                next_first = line.words[which + 1][0] if which + 1 < len(line.words) else LINE_END
                for place, glyph in enumerate(word):
                    if glyph in found:
                        found[glyph].append(Standing(page.name, page.hand, line.locus, tuple(word), place, next_first))

    return found


def print_taken_out(pages: list[label_pages.Page], standings: dict[str, list[Standing]]) -> None:
    written = Counter("".join(word) for page in pages for line in page.lines for word in line.words)
    all_signs = sum(len(word) for page in pages for line in page.lines for word in line.words)
    by_hand_one = sum(len(word) for page in pages if page.hand == "1" for line in page.lines for word in line.words)
    print(f"signs outside {WHEEL_PAGE}: {all_signs}; hand 1 wrote {by_hand_one / all_signs:.1%} of them")
    print()
    print("1. the sign taken out of its word")
    print("sign      n   first inside  last alone | out: a word  common | at the start: a word  common | o or a after | hand 1")
    for sign in SIGNS:
        found: Counter[str] = Counter()
        for standing in standings[sign]:
            found["n"] += 1
            found["hand 1"] += standing.hand == "1"
            found[standing.where] += 1
            if standing.where == "alone":
                continue

            times = written[standing.without]
            found["out"] += times > 0
            found["out common"] += times >= COMMON
            found["first out"] += standing.where == "first" and times > 0
            found["first out common"] += standing.where == "first" and times >= COMMON
            if standing.where != "last":
                found["followed"] += 1
                found["tail"] += standing.after in TAILS

        in_words = found["n"] - found["alone"]
        print(
            f"{sign:4} {found['n']:6}   {share(found['first'], found['n'])} {share(found['inside'], found['n'])}"
            f" {share(found['last'], found['n'])} {share(found['alone'], found['n'])} |"
            f"      {share(found['out'], in_words)}   {share(found['out common'], in_words)} |"
            f"               {share(found['first out'], found['first'])}   {share(found['first out common'], found['first'])} |"
            f"        {share(found['tail'], found['followed'])} |  {share(found['hand 1'], found['n'])}"
        )


def print_together(pages: list[label_pages.Page], standings: dict[str, list[Standing]]) -> None:
    signs_of_lines: Counter[str] = Counter()
    signs_of_pages: Counter[str] = Counter()
    for page in pages:
        for line in page.lines:
            size = sum(len(word) for word in line.words)
            signs_of_lines[line.locus] += size
            signs_of_pages[page.name] += size

    whole = sum(signs_of_pages.values())
    on_one_line = sum((size / whole) ** 2 for size in signs_of_lines.values())
    on_one_page = sum((size / whole) ** 2 for size in signs_of_pages.values())
    print()
    print("2. standings of one sign together: pairs on one line and on one page, counted and expected by a deal over the book")
    print("sign      n | pairs on a line   expected  times | pairs on a page    expected  times")
    for sign in SIGNS:
        all_pairs = comb(len(standings[sign]), 2)
        line_pairs = pairs_within(Counter(standing.locus for standing in standings[sign]))
        page_pairs = pairs_within(Counter(standing.page for standing in standings[sign]))
        print(
            f"{sign:4} {len(standings[sign]):6} | {line_pairs:15} {all_pairs * on_one_line:10.1f} {line_pairs / (all_pairs * on_one_line):6.1f} |"
            f" {page_pairs:15} {all_pairs * on_one_page:11.1f} {page_pairs / (all_pairs * on_one_page):6.1f}"
        )


def pairs_within(times_by_unit: Counter[str]) -> int:
    return sum(comb(times, 2) for times in times_by_unit.values())


def print_hands_of_the_asked(book: dict[str, label_pages.Page], pages: list[label_pages.Page], asked: list[Standing]) -> None:
    lines_of_pages = {page.name: [sum(len(word) for word in line.words) for line in page.lines] for page in pages}
    print()
    print(f"3. {ASKED} by hand; the page of the wheel {WHEEL_PAGE} is hand {book[WHEEL_PAGE].hand}")
    print("hand pages  signs   x  pages with x | pairs on a page  dealt in the hand | pairs on a line  dealt in its pages | pages")
    for hand in sorted({page.hand for page in pages}):
        own = [page.name for page in pages if page.hand == hand]
        whole = sum(sum(lines_of_pages[name]) for name in own)
        on_pages = Counter(standing.page for standing in asked if standing.hand == hand)
        on_lines = Counter(standing.locus for standing in asked if standing.hand == hand)
        dealt_on_pages = comb(sum(on_pages.values()), 2) * sum((sum(lines_of_pages[name]) / whole) ** 2 for name in own)
        dealt_on_lines = sum(
            comb(times, 2) * sum((size / sum(lines_of_pages[name])) ** 2 for size in lines_of_pages[name])
            for name, times in on_pages.items()
        )
        print(
            f"{hand:4} {len(own):5} {whole:6} {sum(on_pages.values()):3} {len(on_pages):13} | {pairs_within(on_pages):15} {dealt_on_pages:18.2f} |"
            f" {pairs_within(on_lines):15} {dealt_on_lines:19.2f} | " + ", ".join(f"{name} {times}" for name, times in on_pages.items())
        )


def surroundings(standings: list[Standing]) -> list[tuple[str, str]]:
    return [(standing.before, standing.after) for standing in standings if standing.where != "alone"]


def surroundings_of_nothing(pages: list[label_pages.Page]) -> list[tuple[str, str]]:
    found = []
    for page in pages:
        for line in page.lines:
            for word in line.words:
                edged = (START, *word, END)
                found.extend(zip(edged, edged[1:]))

    return found


def surroundings_of_pairs(pages: list[label_pages.Page]) -> dict[tuple[str, str], list[tuple[str, str]]]:
    found: dict[tuple[str, str], list[tuple[str, str]]] = {}
    for page in pages:
        for line in page.lines:
            for word in line.words:
                if len(word) < 3:
                    continue

                edged = (START, *word, END)
                for place in range(1, len(word)):
                    found.setdefault((edged[place], edged[place + 1]), []).append((edged[place - 1], edged[place + 2]))

    return found


def print_like_which_sign(
    asked: list[tuple[str, str]], standings: dict[str, list[Standing]], nothing: list[tuple[str, str]], rng: random.Random
) -> None:
    rows = [(sign, *measured(asked, surroundings(standings[sign]), rng)) for sign in SIGNS if sign != ASKED]
    rows.append((NOTHING, *measured(asked, nothing, rng)))
    print()
    print(f"4. the surroundings of {ASKED} in words ({len(asked)} standings) against the surroundings of every other sign, the nearest by both sides first")
    print_measured(rows)


def print_like_which_pair(asked: list[tuple[str, str]], pairs: dict[tuple[str, str], list[tuple[str, str]]], rng: random.Random) -> None:
    rows = [("+".join(pair), *measured(asked, own, rng)) for pair, own in pairs.items() if len(own) >= MIN_STANDINGS and ASKED not in pair]
    not_told = [sum(as_far[which] >= NOT_TOLD for _, _, as_far in rows) for which in range(len(VIEWS))]
    print()
    print(f"5. the same against the {len(rows)} pairs of neighbouring signs that stand {MIN_STANDINGS} times or more; the {PAIRS_SHOWN} nearest by both sides")
    print_measured(sorted(rows, key=lambda row: row[1][2])[:PAIRS_SHOWN])
    print(f"pairs {ASKED} cannot be told from (as far in {NOT_TOLD:.0%} of the draws or more): by the sign before {not_told[0]}, by the sign after {not_told[1]}, by both {not_told[2]}")


def measured(asked: list[tuple[str, str]], own: list[tuple[str, str]], rng: random.Random) -> tuple[list[float], list[float]]:
    shares = [shares_of(Counter(view(cell) for cell in own)) for view in VIEWS]
    distances = [distance_between(Counter(view(cell) for cell in asked), shares[which]) for which, view in enumerate(VIEWS)]
    as_far = [0] * len(VIEWS)
    for _ in range(DRAWS):
        drawn = rng.sample(own, len(asked))
        for which, view in enumerate(VIEWS):
            as_far[which] += distance_between(Counter(view(cell) for cell in drawn), shares[which]) >= distances[which]

    return distances, [times / DRAWS for times in as_far]


def shares_of(times_by_cell: Counter) -> dict:
    whole = sum(times_by_cell.values())
    return {cell: times / whole for cell, times in times_by_cell.items()}


def distance_between(sample: Counter, shares: dict) -> float:
    size = sum(sample.values())
    seen = sum(abs(times / size - shares.get(cell, 0.0)) - shares.get(cell, 0.0) for cell, times in sample.items())
    return (seen + 1) / 2


def print_measured(rows: list[tuple[str, list[float], list[float]]]) -> None:
    print("sign     | before: distance  as far | after: distance  as far | both: distance  as far")
    for name, distances, as_far in sorted(rows, key=lambda row: row[1][2]):
        print(
            f"{name:8} |            {distances[0]:.2f}  {as_far[0]:6.1%} |           {distances[1]:.2f}  {as_far[1]:6.1%} |"
            f"          {distances[2]:.2f}  {as_far[2]:6.1%}"
        )


def print_after_through_the_space(standings: dict[str, list[Standing]]) -> None:
    print()
    print("6. what follows the sign, the space counted through (in the word, or the first sign of the next word of the line)")
    print("sign  followed  o or a  share | after the last sign of a word: followed  o or a  share")
    for sign in SIGNS:
        followed = [standing.through_the_space for standing in standings[sign] if standing.where != "alone"]
        followed = [glyph for glyph in followed if glyph != LINE_END]
        over = [standing.next_first for standing in standings[sign] if standing.where == "last" and standing.next_first != LINE_END]
        tails = sum(glyph in TAILS for glyph in followed)
        tails_over = sum(glyph in TAILS for glyph in over)
        print(f"{sign:4} {len(followed):9} {tails:7}  {share(tails, len(followed))} | {len(over):38} {tails_over:7}  {share(tails_over, len(over))}")

    print(f"{ASKED} at the end of its word, and the first sign of the next word: " + ", ".join(
        f"{''.join(standing.word)} {standing.next_first}" for standing in standings[ASKED] if standing.where == "last"
    ))


def share(part: int, whole: int) -> str:
    return f"{part / whole:5.0%}" if whole else "    ."


@dataclass(frozen=True, slots=True)
class Standing:
    page: str
    hand: str
    locus: str
    word: tuple[str, ...]
    place: int
    next_first: str

    @property
    def where(self) -> str:
        if len(self.word) == 1:
            return "alone"
        if self.place == 0:
            return "first"
        if self.place == len(self.word) - 1:
            return "last"
        return "inside"

    @property
    def before(self) -> str:
        return self.word[self.place - 1] if self.place else START

    @property
    def after(self) -> str:
        return self.word[self.place + 1] if self.place < len(self.word) - 1 else END

    @property
    def through_the_space(self) -> str:
        return self.word[self.place + 1] if self.place < len(self.word) - 1 else self.next_first

    @property
    def without(self) -> str:
        return "".join(self.word[: self.place] + self.word[self.place + 1 :])


if __name__ == "__main__":
    main()
