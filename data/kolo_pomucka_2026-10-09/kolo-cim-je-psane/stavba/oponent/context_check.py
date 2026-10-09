"""
Is the wheel of f57v, by its share of words that stand nowhere else, like the labels and unlike the circles of
other pages? (Opponent's check of the finder's claim 3; RemoteFox, 9 Oct 2026: is the cipher aid enciphered
the way the labels are.)

Question  The finder: 24 of the 60 different words of the wheel stand nowhere else (40.0 %), stretches of
          labels have a median of 40.0 %, circles of other pages 23.5 %, none of 38 as high. Three doubts:
          (1) her stretch of the book looks for its words in the whole book outside the stretch, the rest of
          its own page included, while the whole page of the wheel is left out of the book; words keep to
          their page, so the null does not hold the page; (2) the wheel is two kinds of text, rings (loci of
          kind C) and inscriptions of the centre (L and R), compared as one; (3) the words of the centre are
          long, and a long word stands nowhere else almost anywhere.
Measure   own share: of the different units of a sample, the share the book (f57v left out) does not have
          outside the sample. Two ways of "outside":
          stretch   outside the stretch itself (the finder's; reproduced here to see that both readers agree);
          page      outside the whole page the window lies on, as the wheel is treated.
          A window is as many units of one kind of text, one after another on one page, as the set of the
          wheel has; windows do not overlap; a page with fewer units gives none.
Sets      the whole wheel; rings 1, 3 and 4 (55 words); rings 1 and 3 (48 words); centre and the word outside
          (10 words).
Kinds     P text of paragraphs, P1 paragraphs of hand 1, L labels, K circles and rays (C and R).
Null      The windows of the book of each kind. Printed: median, range, and the share of the windows as high
          as the wheel or higher (with the count, the windows are few).
Controls  shuffled  The units of a kind dealt anew among the places of that kind (pages keep their sizes):
                    no word keeps to its page any more, so the page way and the stretch way must give the
                    same median. If they do not, the page way is an artefact.
          known     What the size of the wheel can tell apart: how often a window of labels lies in the top
                    twentieth of the windows of circles, and a window of circles in that of the labels.
Length    For the centre: SIZE draws of as many units of a kind with the lengths in glyphs of the words of
          the centre (nearest length the kind has), own share counted outside the page of each drawn unit.
Reading   The rings once more as the transliteration reads them (the rows of the corpus table for loci 2 and
          4 of f57v, split at uncertain spaces as the book is), units of two glyphs and more on both sides.
Forms     All six forms of the corpus; the free variants as transcribed and merged. The wheel is cut by the
          rules learned on the manuscript without f57v (material.cut_in of the finder, read and checked).

Prediction (poznamky.txt, P1 to P3, written before the first run): with the page held the circles rise to a
median of 28 to 32 % and the rings (34 %) lie inside, at least 20 % of the windows as high; ten labels as long
as the words of the centre have 6 to 7 own in the median and 7 of 10 comes in at least 30 % of the draws; read
as the transliteration reads it the rings fall under 35 %.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/context_check.py > <this folder>/context_check_run.txt
"""

from __future__ import annotations

import corpus
import random
import material
import statistics
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

SIZE = 4000
SHUFFLES = 200
TOP = 0.05
KINDS = {"P": "paragraphs", "P1": "paragraphs of hand 1", "L": "labels", "K": "circles and rays"}
SETS = {
    "the whole wheel": ("1", "3", "4", material.CENTRE, material.OUTSIDE),
    "rings 1, 3 and 4": ("1", "3", "4"),
    "rings 1 and 3": ("1", "3"),
    "centre and the word outside": (material.CENTRE, material.OUTSIDE),
}
TEXT_LOCI = ("2", "4")
SHOWN_PAGES = 40


def main() -> None:
    words = material.wheel_words()
    for form in material.FORMS:
        for merged in (False, True):
            book = Book(form, merged)
            print(f"# Form {form}, free variants {'merged' if merged else 'as they are'}\n")
            for said, rings in SETS.items():
                sample = [material.spelled(unit, merged) for word in words if word.ring in rings for unit in material.cut_in(form, word.text)]
                compared(book, said, sample)
            if form == "written" and not merged:
                pages_one_by_one(book, len([word for word in words if word.ring in SETS["rings 1, 3 and 4"]]))
                shuffled_control(book, 55)
                long_words_of_the_centre(book, [word.text for word in words if word.ring in SETS["centre and the word outside"]])
                as_transliterated(book)


def compared(book: Book, said: str, sample: list[str]) -> None:
    """
    The own share of a set of the wheel against the windows of the book, both ways of "outside".
    """
    types = set(sample)
    own = sum(book.total[unit] == 0 for unit in types)
    share = own / len(types)
    print(f"  {said}: {len(sample)} units, {own} of {len(types)} different stand nowhere else ({share:.1%})")
    found = {}
    for kind, label in KINDS.items():
        by_stretch = sorted(book.stretches(kind, len(sample)))
        by_page = sorted(value for _, value in book.windows(kind, len(sample)))
        found[kind] = by_page
        print(f"    {label:<22} stretch way: {told(by_stretch, share)}")
        print(f"    {'':<22} page way:    {told(by_page, share)}")
    for one, other in (("L", "K"), ("K", "L"), ("L", "P1"), ("K", "P1")):
        if len(found[one]) >= 5 and len(found[other]) >= 5:
            bar = found[other][min(len(found[other]) - 1, int(len(found[other]) * (1 - TOP)))]
            print(f"    known answer, page way: windows of {KINDS[one]} above the top twentieth of {KINDS[other]} ({bar:.1%}): {sum(value > bar for value in found[one])} of {len(found[one])}")
    print()


def told(values: list[float], share: float) -> str:
    if not values:
        return "no window of this size"

    high = sum(value >= share for value in values)
    return f"{len(values):>4} windows, median {statistics.median(values):.1%}, lowest {values[0]:.1%}, highest {values[-1]:.1%}; as high as the wheel or higher {high} of {len(values)} ({high / len(values):.1%})"


def pages_one_by_one(book: Book, size: int) -> None:
    """
    The pages with circles and rays one by one, so that the claim "no circle of another page is like the wheel"
    can be read off a list.
    """
    print(f"# The pages with text in circles and along rays, windows of {size} units, own share outside the page\n")
    by_page: dict[str, list[float]] = defaultdict(list)
    for page, value in book.windows("K", size):
        by_page[page].append(value)
    print(f"  {'page':<8}{'hand':<6}{'picture':<9}{'units of the kind':>18}{'windows':>9}   own shares")
    for page, values in list(by_page.items())[:SHOWN_PAGES]:
        print(f"  {page:<8}{book.hand[page]:<6}{book.picture[page]:<9}{len(book.by_page['K'][page]):>18}{len(values):>9}   " + " ".join(f"{value:.1%}" for value in values))
    means = sorted(statistics.fmean(values) for values in by_page.values())
    print(f"\n  pages {len(means)}; mean own share of a page: median {statistics.median(means):.1%}, lowest {means[0]:.1%}, highest {means[-1]:.1%}")
    print()


def shuffled_control(book: Book, size: int) -> None:
    """
    The units of a kind dealt anew among the places of the kind: the page way and the stretch way must agree.
    """
    print(f"# Control: the units of a kind dealt anew among its places (windows of {size} units, {SHUFFLES} deals)\n")
    dealer = random.Random("pages")
    for kind, label in KINDS.items():
        if kind == "P1":
            continue

        page_medians, stretch_medians = [], []
        for _ in range(SHUFFLES):
            dealt = book.dealt(kind, dealer)
            page_medians.append(statistics.median(value for _, value in dealt.windows(kind, size)))
            stretch_medians.append(statistics.median(dealt.stretches(kind, size)))
        real_page = statistics.median(value for _, value in book.windows(kind, size))
        real_stretch = statistics.median(book.stretches(kind, size))
        print(f"  {label:<18} as it stands: page way {real_page:.1%}, stretch way {real_stretch:.1%}; dealt anew: page way {statistics.fmean(page_medians):.1%}, stretch way {statistics.fmean(stretch_medians):.1%}")
    print()


def long_words_of_the_centre(book: Book, centre: list[str]) -> None:
    """
    Is "7 of 10 stand nowhere else" more than the length of the words gives? Units of the book drawn with the
    lengths of the words of the centre.
    """
    lengths = [len(corpus.glyphs_of(text, False)) for text in centre]
    own = sum(book.total[text] == 0 for text in set(centre))
    print("# The centre and the word outside against units of the book of the same lengths\n")
    print(f"  words: {' '.join(centre)}; lengths in glyphs {' '.join(map(str, lengths))} (mean {statistics.fmean(lengths):.1f}); {own} of {len(set(centre))} stand nowhere else")
    dealer = random.Random("lengths")
    for kind, label in KINDS.items():
        by_length: dict[int, list[Unit]] = defaultdict(list)
        for unit in book.of_kind(kind):
            by_length[len(corpus.glyphs_of(unit.text, False))].append(unit)
        mean = statistics.fmean(len(corpus.glyphs_of(unit.text, False)) for unit in book.of_kind(kind))
        nearest = [min(by_length, key=lambda other: (abs(other - length), other)) for length in lengths]
        counts = []
        for _ in range(SIZE):
            drawn = [dealer.choice(by_length[length]) for length in nearest]
            seen = {unit.text: unit for unit in drawn}
            counts.append(sum(book.total[text] == book.on_page[unit.page][text] for text, unit in seen.items()) / len(seen))
        counts.sort()
        level = own / len(set(centre))
        by_size = {length: (sum(book.total[unit.text] == book.on_page[unit.page][unit.text] for unit in found) / len(found), len(found)) for length, found in sorted(by_length.items())}
        print(f"  {label:<22} mean length of a unit {mean:.2f}; draws of the same lengths: median {statistics.median(counts):.0%}, 2.5 % {counts[len(counts) // 40]:.0%}, 97.5 % {counts[-len(counts) // 40]:.0%}; as high as the centre or higher {sum(value >= level for value in counts) / len(counts):.1%}")
        print(f"  {'':<22} share of the units that stand on no other page, by length: " + ", ".join(f"{length}: {share:.0%} of {count}" for length, (share, count) in by_size.items() if 3 <= length <= 10))
    print()


def as_transliterated(book: Book) -> None:
    """
    Rings 1 and 3 as the transliteration reads them, split as the book is split; units of two glyphs and more
    on both sides, and all units on both sides.
    """
    print("# Rings 1 and 3 as the transliteration reads them (loci 2 and 4 of f57v in the corpus table)\n")
    rows = [token for token in corpus.tokens() if token.page == material.WHEEL and token.locus in TEXT_LOCI and token.noise != "unreadable"]
    for said, wanted in (("units of two glyphs and more", lambda text: len(corpus.glyphs_of(text, False)) > 1), ("all units", lambda text: True)):
        sample = [token.written for token in rows if wanted(token.written)]
        types = set(sample)
        own = [unit for unit in types if book.total[unit] == 0]
        share = len(own) / len(types)
        print(f"  {said}: {len(sample)} units, {len(own)} of {len(types)} different stand nowhere else ({share:.1%}): {' '.join(sorted(own))}")
        kept = Book(book.form, book.merged, wanted)
        for kind, label in KINDS.items():
            print(f"    {label:<22} page way:    {told(sorted(value for _, value in kept.windows(kind, len(sample))), share)}")
    print()


class Book:
    """
    The units of the book without f57v in one form: how often each stands in the whole book and on each page,
    and the units of each kind page by page.
    """

    def __init__(self, form: str, merged: bool, wanted=None, units: list[Unit] | None = None) -> None:
        self.form, self.merged = form, merged
        self.units = units if units is not None else [Unit(material.spelled(unit.text, merged), unit.kind, unit.hand, unit.page) for unit in material.book_units(form) if wanted is None or wanted(unit.text)]
        self.total = Counter(unit.text for unit in self.units)
        self.on_page: dict[str, Counter] = defaultdict(Counter)
        self.by_page: dict[str, dict[str, list[str]]] = {kind: defaultdict(list) for kind in KINDS}
        self.hand, self.picture = {}, {}
        for unit in self.units:
            self.on_page[unit.page][unit.text] += 1
            self.hand[unit.page] = unit.hand
            for kind in kinds_of(unit):
                self.by_page[kind][unit.page].append(unit.text)
        for token in corpus.tokens():
            self.picture[token.page] = token.picture

    def of_kind(self, kind: str) -> list[Unit]:
        return [unit for unit in self.units if kind in kinds_of(unit)]

    def windows(self, kind: str, size: int) -> list[tuple[str, float]]:
        """
        The own share of every window of the kind, counted outside the whole page of the window.
        """
        out = []
        for page, texts in self.by_page[kind].items():
            for start in range(0, len(texts) - size + 1, size):
                types = set(texts[start : start + size])
                out.append((page, sum(self.total[unit] == self.on_page[page][unit] for unit in types) / len(types)))
        return out

    def stretches(self, kind: str, size: int) -> list[float]:
        """
        The finder's way: stretches in the order of the book, counted outside the stretch.
        """
        texts = [text for found in self.by_page[kind].values() for text in found]
        out = []
        for start in range(0, len(texts) - size + 1, size):
            stretch = Counter(texts[start : start + size])
            out.append(sum(self.total[unit] == count for unit, count in stretch.items()) / len(stretch))
        return out

    def dealt(self, kind: str, dealer: random.Random) -> Book:
        """
        The book with the units of the kind dealt anew among the places of the kind.
        """
        places = [at for at, unit in enumerate(self.units) if kind in kinds_of(unit)]
        texts = [self.units[at].text for at in places]
        dealer.shuffle(texts)
        units = list(self.units)
        for at, text in zip(places, texts):
            units[at] = Unit(text, units[at].kind, units[at].hand, units[at].page)
        return Book(self.form, self.merged, units=units)


def kinds_of(unit: Unit) -> tuple[str, ...]:
    return ("P", "P1") if unit.kind == "P" and unit.hand == "1" else (unit.kind,)


@dataclass(frozen=True)
class Unit:
    text: str
    kind: str
    hand: str
    page: str


if __name__ == "__main__":
    main()
