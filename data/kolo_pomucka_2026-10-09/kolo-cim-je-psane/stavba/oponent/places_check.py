"""
Does a word the wheel of f57v has for itself stand right before a group of marks and not behind it, and is
the unevenness by place more than the length of the words? (Opponent's check of the finder's claims 6 and 8.)

Question  The finder: in rings 1 and 3 the word right before a group of marks is one the book does not have
          12 times of 21, elsewhere 5 of 27 (the labels dealt anew inside the ring give as many in 0.6 %);
          right behind marks 9 of 21 (25 %). "Before, not behind." And: by place the own words stand
          unevenly (centre 7 of 9, ring 4 none of 7; 0.9 %). Doubts:
          (1) before against behind is never tested as a difference;
          (2) 0.6 % is the smallest of the tail shares of nine measures and two tails;
          (3) what is a mark is our reading (vs, ar, yf, vo read as marks; the pair across the drawn line of
              the start counted as neighbours; sal y, dy das, s aiin joined);
          (4) the null deals the labels over the whole ring: marks and own words may simply share a quarter;
          (5) by place: the words of the centre are long and a long word is own almost anywhere.
Measures  before    own words with marks right behind them (the finder's "own right before marks");
          behind    own words with marks right before them;
          gap       before minus behind;
          beside    own words with marks on either side.
Readings  ours            f57v_reading.joined, a single sign and the four items of RED are marks, the ring
                          closed into a circle (the finder's);
          no seam         the same, but the last and the first item of a ring are not neighbours;
          RED as words    vs, ar, yf, vo counted as words (as the transliteration has them);
          transliterated  the rows of the corpus table for loci 2 and 4 of f57v (split at every space, the
                          uncertain ones too), a unit of two glyphs and more is a word, a single glyph or an
                          unreadable sign a mark.
          own is always: the book as written (f57v left out) does not have the word.
Null      The labels own / not own dealt anew among the words of each ring, DEALS times; for our reading
          also among the words of each ring and quarter.
Control   What the gap can see: own words planted with a pull to the places before marks (odds WEIGHTS) and
          never behind them more than chance; how often the gap is flagged at one case in twenty. And fresh
          deals, which must be flagged in about one case in twenty.
Looks     All eight measures of the finder inside the rings (places.MEASURES but the one by place), both
          tails: how often a wheel dealt anew has a tail share as small as the smallest of the wheel.
Length    By place: the labels dealt anew among the words of the whole wheel of the same length class
          (up to 4 glyphs, 5 or 6, 7 and more), the finder's unevenness.
Edge      Is the odd word made by where our reading ends the word and begins the marks? The own words next
          to marks with their last (first) glyph taken off: does the book write the rest?

Prediction (poznamky.txt, P4 to P6 and P9, written before the first run): the gap of 3 comes in at least
20 % of the deals; the smallest tail share comes in 5 to 10 % of the deals; with RED as words and without the
seam "before" falls to 3 to 15 %; by place with the length held at least 5 %.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/places_check.py > <this folder>/places_check_run.txt
"""

from __future__ import annotations

import math
import bisect
import corpus
import places
import random
import material
from collections import Counter
from dataclasses import dataclass

DEALS = 5000
PLANTS = 1000
TOP = 0.05
WEIGHTS = (math.inf, 6.0, 3.0)
TEXT_RINGS = ("1", "3")
TEXT_LOCI = {"1": "2", "3": "4"}
RED = ("vs", "ar", "yf", "vo")
CLASSES = ((1, 4), (5, 6), (7, 99))
MEASURES = ("before", "behind", "gap", "beside")
KNOWN = 2

Item = tuple[str, bool, int]


def main() -> None:
    book = material.counts("written", False)
    own = lambda text: book[text] == 0
    as_read = {ring: [(item.text, item.word, item.quarter) for item in items] for ring, items in material.ring_items().items() if ring in TEXT_RINGS}
    readings = {
        "ours": [Ring(items, True) for items in as_read.values()],
        "no seam": [Ring(items, False) for items in as_read.values()],
        "RED as words": [Ring([(text, word or text in RED, quarter) for text, word, quarter in items], True) for items in as_read.values()],
        "RED as words, no seam": [Ring([(text, word or text in RED, quarter) for text, word, quarter in items], False) for items in as_read.values()],
        "transliterated": [Ring(transliterated(locus), True) for locus in TEXT_LOCI.values()],
        "transliterated, no seam": [Ring(transliterated(locus), False) for locus in TEXT_LOCI.values()],
    }
    dealer = random.Random("places check")
    print("# 1. Before marks, behind marks and the gap between them, by reading\n")
    for said, rings in readings.items():
        told(said, rings, own, dealer, False)
    told("ours, labels dealt inside ring and quarter", readings["ours"], own, dealer, True)
    what_the_gap_sees(readings["ours"], own, dealer)
    looks(dealer)
    by_place_and_length(own, dealer)
    edge_of_the_word(readings["ours"], book)


def told(said: str, rings: list[Ring], own, dealer: random.Random, in_quarters: bool) -> None:
    labels = [[own(text) for text in ring.words] for ring in rings]
    seen = measured(rings, labels)
    nulls = {name: [] for name in MEASURES}
    for _ in range(DEALS):
        found = measured(rings, [dealt(ring, found, dealer, in_quarters) for ring, found in zip(rings, labels)])
        for name in MEASURES:
            nulls[name].append(found[name])
    before = sum(sum(ring.after) for ring in rings)
    behind = sum(sum(ring.before) for ring in rings)
    words = sum(len(ring.words) for ring in rings)
    print(f"  {said}: {words} words, {sum(map(sum, labels))} own; right before marks {before} words, right behind marks {behind}")
    print("    own words before marks: " + " ".join(text for ring, found in zip(rings, labels) for text, label, flag in zip(ring.words, found, ring.after) if label and flag))
    print("    own words behind marks: " + " ".join(text for ring, found in zip(rings, labels) for text, label, flag in zip(ring.words, found, ring.before) if label and flag))
    for name in MEASURES:
        null = sorted(nulls[name])
        print(f"    {name:<8} wheel {seen[name]:>3}; dealt mean {sum(null) / len(null):>5.2f}; as much or more {as_much(seen[name], null):>6.1%}; as little or less {as_little(seen[name], null):>6.1%}")
    print()


def measured(rings: list[Ring], labels: list[list[bool]]) -> dict[str, int]:
    before = sum(label and flag for ring, found in zip(rings, labels) for label, flag in zip(found, ring.after))
    behind = sum(label and flag for ring, found in zip(rings, labels) for label, flag in zip(found, ring.before))
    beside = sum(label and (first or second) for ring, found in zip(rings, labels) for label, first, second in zip(found, ring.before, ring.after))
    return {"before": before, "behind": behind, "gap": before - behind, "beside": beside}


def dealt(ring: Ring, labels: list[bool], dealer: random.Random, in_quarters: bool) -> list[bool]:
    if not in_quarters:
        return dealer.sample(labels, len(labels))

    out = list(labels)
    for quarter in set(ring.quarters):
        at = [place for place, found in enumerate(ring.quarters) if found == quarter]
        mixed = [labels[place] for place in at]
        dealer.shuffle(mixed)
        for place, label in zip(at, mixed):
            out[place] = label
    return out


def what_the_gap_sees(rings: list[Ring], own, dealer: random.Random) -> None:
    """
    Own words planted with a pull to the places before marks: how often the count before and the gap are
    flagged at one case in twenty.
    """
    labels = [[own(text) for text in ring.words] for ring in rings]
    nulls = {name: sorted(measured(rings, [dealt(ring, found, dealer, False) for ring, found in zip(rings, labels)])[name] for _ in range(DEALS)) for name in ("before", "gap")}
    print("# 2. What the measures see on rings of this size (our reading; own words drawn to the places before marks)\n")
    for weight in WEIGHTS:
        values = [measured(rings, [places.drawn_to(ring.after, sum(found), weight, dealer) for ring, found in zip(rings, labels)]) for _ in range(PLANTS)]
        print(f"  odds {weight:g}: before flagged {sum(as_much(value['before'], nulls['before']) <= TOP for value in values) / PLANTS:.1%}, gap flagged {sum(as_much(value['gap'], nulls['gap']) <= TOP for value in values) / PLANTS:.1%} (planted means: before {sum(value['before'] for value in values) / PLANTS:.2f}, behind {sum(value['behind'] for value in values) / PLANTS:.2f})")
    fresh = [measured(rings, [dealt(ring, found, dealer, False) for ring, found in zip(rings, labels)]) for _ in range(PLANTS)]
    print(f"  fresh deals: before flagged {sum(as_much(value['before'], nulls['before']) <= TOP for value in fresh) / PLANTS:.1%}, gap flagged {sum(as_much(value['gap'], nulls['gap']) <= TOP for value in fresh) / PLANTS:.1%}\n")


def looks(dealer: random.Random) -> None:
    """
    The finder's eight measures inside the rings, both tails: the smallest tail share of the wheel against the
    smallest tail share of wheels dealt anew.
    """
    layout = places.Layout()
    labels = layout.labelled(places.labellings_of()["written, as is: the book does not have it"])
    inside = {name: function for name, (function, everywhere) in places.MEASURES.items() if not everywhere}
    deals = [places.dealt(labels, dealer, False) for _ in range(DEALS)]
    nulls = {name: sorted(function(layout, deal) for deal in deals) for name, function in inside.items()}
    seen = {name: function(layout, labels) for name, function in inside.items()}
    tails = {name: (as_much(value, nulls[name]), as_little(value, nulls[name])) for name, value in seen.items()}
    smallest = min(min(pair) for pair in tails.values())
    print("# 3. How many looks: the finder's eight measures inside the rings, both tails\n")
    for name, (high, low) in tails.items():
        print(f"  {name:<34} wheel {seen[name]:>6.2f}; as high or higher {high:>6.1%}; as low or lower {low:>6.1%}")
    as_small = 0
    for deal in deals:
        found = min(min(as_much(function(layout, deal), nulls[name]), as_little(function(layout, deal), nulls[name])) for name, function in inside.items())
        as_small += found <= smallest
    print(f"\n  the smallest tail share of the wheel {smallest:.2%}; wheels dealt anew with a tail share as small somewhere among the sixteen: {as_small / len(deals):.1%}\n")


def by_place_and_length(own, dealer: random.Random) -> None:
    words = material.wheel_words()
    lengths = [len(corpus.glyphs_of(word.text, False)) for word in words]
    labels = [own(word.text) for word in words]
    classes = [next(at for at, (low, high) in enumerate(CLASSES) if low <= length <= high) for length in lengths]
    place = [word.ring for word in words]
    print("# 4. By place with the length of the word held\n")
    print(f"  {'place':<10}" + "".join(f"{f'{low} to {high} glyphs' if high < 99 else f'{low} and more':<18}" for low, high in CLASSES) + "all")
    for ring in dict.fromkeys(place):
        cells = []
        for at in range(len(CLASSES)):
            mine = [label for label, found, where in zip(labels, classes, place) if found == at and where == ring]
            cells.append(f"{sum(mine)} of {len(mine)}")
        mine = [label for label, where in zip(labels, place) if where == ring]
        print(f"  {ring:<10}" + "".join(f"{cell:<18}" for cell in cells) + f"{sum(mine)} of {len(mine)}")
    cells = [f"{sum(label for label, found in zip(labels, classes) if found == at)} of {classes.count(at)}" for at in range(len(CLASSES))]
    print(f"  {'all':<10}" + "".join(f"{cell:<18}" for cell in cells) + f"{sum(labels)} of {len(labels)}")

    seen = places.unevenness(list(zip(place, labels)))
    plain, held = [], []
    for _ in range(DEALS):
        plain.append(places.unevenness(list(zip(place, dealer.sample(labels, len(labels))))))
        mixed = list(labels)
        for at in range(len(CLASSES)):
            where = [k for k, found in enumerate(classes) if found == at]
            moved = [labels[k] for k in where]
            dealer.shuffle(moved)
            for k, label in zip(where, moved):
                mixed[k] = label
        held.append(places.unevenness(list(zip(place, mixed))))
    plain.sort()
    held.sort()
    print(f"\n  unevenness of the table place by label: wheel {seen:.2f}; labels dealt over the whole wheel: mean {sum(plain) / len(plain):.2f}, as much or more {as_much(seen, plain):.1%}; dealt among words of the same length class: mean {sum(held) / len(held):.2f}, as much or more {as_much(seen, held):.1%}")
    centre = [k for k, where in enumerate(place) if where == material.CENTRE]
    count = sum(labels[k] for k in centre)
    null = []
    for _ in range(DEALS):
        mixed = list(labels)
        for at in range(len(CLASSES)):
            where = [k for k, found in enumerate(classes) if found == at]
            moved = [labels[k] for k in where]
            dealer.shuffle(moved)
            for k, label in zip(where, moved):
                mixed[k] = label
        null.append(sum(mixed[k] for k in centre))
    null.sort()
    print(f"  own words of the centre {count} of {len(centre)}; with the labels dealt among words of the same length class: mean {sum(null) / len(null):.2f}, as many or more {as_much(count, null):.1%}\n")


def edge_of_the_word(rings: list[Ring], book: Counter) -> None:
    """
    The own words next to marks with the glyph nearest to the marks taken off: does the book write the rest?
    """
    print("# 5. Is the odd word made by where the word ends and the marks begin?\n")
    print(f"  an own word right before marks without its last glyph, right behind marks without its first; the rest counts when the book writes it {KNOWN} times and more")
    for side, flags_of, cut in (("before marks, last glyph off", lambda ring: ring.after, lambda glyphs: glyphs[:-1]), ("behind marks, first glyph off", lambda ring: ring.before, lambda glyphs: glyphs[1:])):
        cells, hits, tried = [], 0, 0
        for ring in rings:
            for text, flag in zip(ring.words, flags_of(ring)):
                if not flag or book[text]:
                    continue

                rest = "".join(cut(corpus.glyphs_of(text, False)))
                cells.append(f"{text} -> {rest} ({book[rest]})")
                hits += book[rest] >= KNOWN
                tried += 1
        print(f"  {side}: {hits} of {tried}: " + ", ".join(cells))
    for kind, label in (("P", "paragraphs"), ("L", "labels"), ("K", "circles and rays")):
        once = [corpus.glyphs_of(unit.text, False) for unit in material.book_units("written") if unit.kind == kind and unit.noise == "-" and book[unit.text] == 1]
        long = [unit for unit in once if 4 <= len(unit) <= 8]
        print(f"  units the book writes once, {label}, 4 to 8 glyphs ({len(long)}): the rest stands {KNOWN} times and more without the last glyph {sum(book[''.join(unit[:-1])] >= KNOWN for unit in long) / len(long):.0%}, without the first {sum(book[''.join(unit[1:])] >= KNOWN for unit in long) / len(long):.0%}")
    print()


def transliterated(locus: str) -> list[Item]:
    rows = [token for token in corpus.tokens() if token.page == material.WHEEL and token.locus == locus]
    return [(token.written, token.noise != "unreadable" and len(corpus.glyphs_of(token.written, False)) > 1, 0) for token in rows]


def as_much(seen: float, null: list[float]) -> float:
    return (len(null) - bisect.bisect_left(null, seen)) / len(null)


def as_little(seen: float, null: list[float]) -> float:
    return bisect.bisect_right(null, seen) / len(null)


@dataclass
class Ring:
    """
    The words of a ring in its order, and for each whether marks stand right before it and right behind it;
    closed: the last and the first item are neighbours.
    """

    items: list[Item]
    closed: bool

    def __post_init__(self) -> None:
        self.words, self.quarters, self.before, self.after = [], [], [], []
        size = len(self.items)
        for at, (text, word, quarter) in enumerate(self.items):
            if not word:
                continue

            self.words.append(text)
            self.quarters.append(quarter)
            self.before.append((self.closed or at > 0) and not self.items[(at - 1) % size][1])
            self.after.append((self.closed or at < size - 1) and not self.items[(at + 1) % size][1])


if __name__ == "__main__":
    main()
