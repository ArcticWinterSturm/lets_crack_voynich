"""
Where on the wheel of f57v do the common words stand and where the words the wheel has for itself: do they
take turns, do they gather by rings or quarters, does a word of the wheel's own stand beside a group of marks?
(RemoteFox, 9 Oct 2026: is the cipher aid itself enciphered, and how.)

Words     The 65 words of the wheel as we read it (material.py): 30 in ring 1, 18 in ring 3, 7 in ring 4, 9 in
          the centre, 1 outside the circle. A word is "own" under a labelling; the labellings are: a unit of
          the word that the form of the book does not have (six forms, each as transcribed and with the free
          variants merged; in the book as written that is the 24 words that stand only on the wheel); the
          word stands elsewhere FEW times at most; the word is not one word of the pattern; the word is
          neither of the pattern nor a chain of units of the book (rung D of structure.py).
Measures  by place     how uneven the table place (ring 1, 3, 4, centre, outside) by label is (likelihood
                       ratio against its margins);
          by quarter   the same for the quarter by label, words of rings 1, 3 and 4;
          changes      how many neighbouring words round rings 1 and 3 have different labels (many: the kinds
                       take turns; few: they gather), all neighbours, only words side by side, only words
                       with marks between them;
          after marks  how many own words stand right behind a group of marks (any, and of two glyphs and
                       more), and right before one;
          on one ray   how many words of ring 3 have a word of ring 1 over their middle, both own.
Null      The labels dealt anew among the words of each ring (DEALS times), for the measure by place among
          all 65 words. Both tails are printed; a fresh deal is flagged in one case in twenty by construction.
Control   Layouts with a known answer planted in the rings, with as many own words in each ring as the wheel
          has: own words never side by side (and with a share of them moved at random), own words in one
          block, own words drawn to the places behind marks, to one quarter, and in ring 3 to the rays of the
          own words of ring 1, with odds WEIGHTS. Printed: how often the measure flags the planted layout
          at one case in twenty on the planted side. That is what 48 words in two rings can tell apart.

Prediction (poznamky.txt, before the first run): uneven by place (the centre), nothing by quarter, changes
inside the null, own words behind marks a little more often but inside the null; the measures see a strict
layout and a strong pull to the marks, a mild one not.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/places.py > <this folder>/places_run.txt
"""

from __future__ import annotations

import math
import bisect
import corpus
import random
import unglued
import material
import structure
from typing import Callable
from collections import Counter

DEALS = 5000
PLANTS = 1000
FLAGGED = 0.05
TEXT_RINGS = ("1", "3")
RINGS = ("1", "3", "4")
NOISES = (0.0, 0.3, 0.5)
WEIGHTS = (math.inf, 6.0, 3.0)
TRIES = 20000

Labels = dict[str, list[bool]]


def main() -> None:
    layout = Layout()
    labellings = labellings_of()
    shown_map(layout, labellings["written, as is: the book does not have it"], labellings["written, as is: elsewhere five times at most"])
    for name, own in labellings.items():
        reported(layout, name, own)
    planted_layouts(layout, labellings["written, as is: the book does not have it"])


def labellings_of() -> dict[str, Callable[[str], bool]]:
    out: dict[str, Callable[[str], bool]] = {}
    for form in material.FORMS:
        for merged in (False, True):
            out[f"{form}, {'merged' if merged else 'as is'}: the book does not have it"] = lambda text, form=form, merged=merged: any(material.counts(form, merged)[material.spelled(unit, merged)] == 0 for unit in material.cut_in(form, text))
    scale = structure.Scale("written", False)
    out["written, as is: elsewhere five times at most"] = lambda text: material.stands_elsewhere(text) <= material.FEW
    out["not one word of the pattern"] = lambda text: not unglued.fits(corpus.glyphs_of(text, True))
    out["rung D: neither of the pattern nor a chain of units of the book"] = lambda text: scale.measured(text).rung == "D"
    return out


def shown_map(layout: Layout, own: Callable[[str], bool], rare: Callable[[str], bool]) -> None:
    print("# The rings as they run, quarter by quarter\n")
    print("a word the book does not have is marked *, a word that stands elsewhere five times at most +, marks stand in brackets\n")
    for ring, items in layout.rings.items():
        for quarter in range(1, 5):
            cells = []
            for item in items:
                if item.quarter != quarter:
                    continue

                cells.append(item.text + ("*" if own(item.text) else "+" if rare(item.text) else "") if item.word else f"[{without_code(item.text)}]")
            print(f"  ring {ring}, quarter {quarter}: " + " ".join(cells))
    print("  centre and outside: " + " ".join(word.text + ("*" if own(word.text) else "+" if rare(word.text) else "") for word in layout.beyond))
    print()


def without_code(text: str) -> str:
    return text.replace("@", "").replace(";", "")


def reported(layout: Layout, name: str, own: Callable[[str], bool]) -> None:
    labels = layout.labelled(own)
    print(f"# Labelling: {name}\n")
    print("  own words: " + ", ".join(f"{place} {sum(found)} of {len(found)}" for place, found in labels.items()))
    by_quarter = Counter((item.quarter, own(item.text)) for ring in RINGS for item in layout.words[ring])
    print("  by quarter (rings 1, 3, 4): " + ", ".join(f"quarter {quarter}: {by_quarter[quarter, True]} of {by_quarter[quarter, True] + by_quarter[quarter, False]}" for quarter in range(1, 5)))
    behind = [labels[ring][at] for ring in TEXT_RINGS for at, marks in enumerate(layout.marks_before[ring]) if marks]
    others = [labels[ring][at] for ring in TEXT_RINGS for at, marks in enumerate(layout.marks_before[ring]) if not marks]
    print(f"  rings 1 and 3: right behind marks {sum(behind)} of {len(behind)} words are own, elsewhere {sum(others)} of {len(others)}")
    dealer = random.Random(name)
    print(f"  {'measure':<34}{'wheel':>8}{'dealt, mean':>13}{'as low or lower':>17}{'as high or higher':>19}")
    for measure, (function, everywhere) in MEASURES.items():
        seen = function(layout, labels)
        null = sorted(function(layout, dealt(labels, dealer, everywhere)) for _ in range(DEALS))
        print(f"  {measure:<34}{seen:>8.2f}{sum(null) / len(null):>13.2f}{bisect.bisect_right(null, seen) / len(null):>17.1%}{(len(null) - bisect.bisect_left(null, seen)) / len(null):>19.1%}")
    print()


def dealt(labels: Labels, dealer: random.Random, everywhere: bool) -> Labels:
    """
    The labels dealt anew among the words of each ring; everywhere: among all the words of the wheel.
    """
    if everywhere:
        pooled = [label for found in labels.values() for label in found]
        dealer.shuffle(pooled)
        out, at = {}, 0
        for place, found in labels.items():
            out[place] = pooled[at : at + len(found)]
            at += len(found)
        return out

    out = {place: list(found) for place, found in labels.items()}
    for ring in RINGS:
        dealer.shuffle(out[ring])
    return out


def by_place(layout: Layout, labels: Labels) -> float:
    return unevenness([(place, label) for place, found in labels.items() for label in found])


def by_quarter(layout: Layout, labels: Labels) -> float:
    return unevenness([(item.quarter, label) for ring in RINGS for item, label in zip(layout.words[ring], labels[ring])])


def unevenness(pairs: list[tuple]) -> float:
    """
    The likelihood ratio of the table of the pairs against its margins.
    """
    table = Counter(pairs)
    rows = Counter(row for row, _ in pairs)
    columns = Counter(column for _, column in pairs)
    return sum(2 * seen * math.log(seen * len(pairs) / (rows[row] * columns[column])) for (row, column), seen in table.items())


def changes(layout: Layout, labels: Labels) -> float:
    return sum(labels[ring][at] != labels[ring][(at + 1) % len(labels[ring])] for ring in TEXT_RINGS for at in range(len(labels[ring])))


def changes_side_by_side(layout: Layout, labels: Labels) -> float:
    return sum(labels[ring][at] != labels[ring][(at + 1) % len(labels[ring])] for ring in TEXT_RINGS for at, marks in enumerate(layout.marks_after[ring]) if not marks)


def changes_across_marks(layout: Layout, labels: Labels) -> float:
    return sum(labels[ring][at] != labels[ring][(at + 1) % len(labels[ring])] for ring in TEXT_RINGS for at, marks in enumerate(layout.marks_after[ring]) if marks)


def behind_marks(layout: Layout, labels: Labels) -> float:
    return sum(labels[ring][at] for ring in TEXT_RINGS for at, marks in enumerate(layout.marks_before[ring]) if marks)


def behind_two_marks(layout: Layout, labels: Labels) -> float:
    return sum(labels[ring][at] for ring in TEXT_RINGS for at, marks in enumerate(layout.marks_before[ring]) if marks >= 2)


def before_marks(layout: Layout, labels: Labels) -> float:
    return sum(labels[ring][at] for ring in TEXT_RINGS for at, marks in enumerate(layout.marks_after[ring]) if marks)


def on_one_ray(layout: Layout, labels: Labels) -> float:
    return sum(labels["3"][inner] and labels["1"][outer] for inner, outer in layout.rays)


MEASURES: dict[str, tuple[Callable[[Layout, Labels], float], bool]] = {
    "by place (unevenness)": (by_place, True),
    "by quarter (unevenness)": (by_quarter, False),
    "changes, all neighbours": (changes, False),
    "changes, words side by side": (changes_side_by_side, False),
    "changes, words across marks": (changes_across_marks, False),
    "own right behind marks": (behind_marks, False),
    "own behind two marks and more": (behind_two_marks, False),
    "own right before marks": (before_marks, False),
    "own over own on one ray (3, 1)": (on_one_ray, False),
}


def planted_layouts(layout: Layout, own: Callable[[str], bool]) -> None:
    """
    What the measures can tell apart on rings of this size: layouts with a known answer, with as many own
    words in each ring as the wheel has under the labelling of the book as written.
    """
    labels = layout.labelled(own)
    dealer = random.Random("planted")
    nulls = {measure: sorted(function(layout, dealt(labels, dealer, everywhere)) for _ in range(DEALS)) for measure, (function, everywhere) in MEASURES.items()}
    print("# What rings of this size can tell apart\n")
    print(f"own words in rings 1 and 3 as on the wheel ({sum(labels['1'])} of {len(labels['1'])} and {sum(labels['3'])} of {len(labels['3'])}); how often the planted layout is flagged at one case in twenty on its side")
    quarter_of = {ring: [item.quarter for item in layout.words[ring]] for ring in TEXT_RINGS}
    behind = {ring: [bool(marks) for marks in layout.marks_before[ring]] for ring in TEXT_RINGS}
    plants: dict[str, tuple[str, str, Callable[[], Labels]]] = {}
    for noise in NOISES:
        plants[f"own words never side by side, {noise:.0%} of them moved at random"] = ("changes, all neighbours", "higher", lambda noise=noise: in_rings(labels, lambda ring, size, count: moved(spaced(size, count, dealer), noise, dealer)))
        plants[f"own words in one block, {noise:.0%} of them moved at random"] = ("changes, all neighbours", "lower", lambda noise=noise: in_rings(labels, lambda ring, size, count: moved(block(size, count, dealer), noise, dealer)))
    for weight in WEIGHTS:
        plants[f"own words drawn behind marks, odds {weight:g}"] = ("own right behind marks", "higher", lambda weight=weight: in_rings(labels, lambda ring, size, count: drawn_to(behind[ring], count, weight, dealer)))
        plants[f"own words drawn to one quarter, odds {weight:g}"] = ("by quarter (unevenness)", "higher", lambda weight=weight: to_one_quarter(labels, quarter_of, weight, dealer))
        plants[f"own words of ring 3 drawn under own words of ring 1, odds {weight:g}"] = ("own over own on one ray (3, 1)", "higher", lambda weight=weight: under_own(layout, labels, weight, dealer))

    for said, (measure, side, plant) in plants.items():
        function, _ = MEASURES[measure]
        values = [function(layout, plant()) for _ in range(PLANTS)]
        null = nulls[measure]
        found = sum(flagged(value, null, side) for value in values) / len(values)
        print(f"  {said:<62} {measure:<34} flagged {found:>5.1%}   (planted mean {sum(values) / len(values):.2f}, dealt mean {sum(null) / len(null):.2f})")
    fresh = {measure: sum(flagged(function(layout, dealt(labels, dealer, everywhere)), nulls[measure], "higher") for _ in range(PLANTS)) / PLANTS for measure, (function, everywhere) in MEASURES.items()}
    print("  fresh deals flagged on the high side: " + ", ".join(f"{measure} {found:.1%}" for measure, found in fresh.items()))


def flagged(seen: float, null: list[float], side: str) -> bool:
    as_far = len(null) - bisect.bisect_left(null, seen) if side == "higher" else bisect.bisect_right(null, seen)
    return as_far / len(null) <= FLAGGED


def in_rings(labels: Labels, plant: Callable[[str, int, int], list[bool]]) -> Labels:
    out = {place: list(found) for place, found in labels.items()}
    for ring in TEXT_RINGS:
        out[ring] = plant(ring, len(labels[ring]), sum(labels[ring]))
    return out


def spaced(size: int, count: int, dealer: random.Random) -> list[bool]:
    """
    A ring of the size with the count of own words, no two of them neighbours round the ring.
    """
    found = [True] * count + [False] * (size - count)
    for _ in range(TRIES):
        dealer.shuffle(found)
        if not any(found[at] and found[at - 1] for at in range(size)):
            return list(found)

    raise ValueError(f"no ring of {size} with {count} own words apart found")


def block(size: int, count: int, dealer: random.Random) -> list[bool]:
    start = dealer.randrange(size)
    return [(at - start) % size < count for at in range(size)]


def moved(found: list[bool], share: float, dealer: random.Random) -> list[bool]:
    """
    The ring with a share of its own words moved to places drawn at random among the other words.
    """
    out = list(found)
    for at in [place for place, label in enumerate(found) if label]:
        if dealer.random() < share:
            to = dealer.choice([place for place, label in enumerate(out) if not label])
            out[at], out[to] = False, True
    return out


def drawn_to(wanted: list[bool], count: int, weight: float, dealer: random.Random) -> list[bool]:
    """
    The count of own words dealt among the places, a wanted place drawn with the weight against one.
    """
    keys = [(dealer.random() ** (1 / weight) if wanted[at] and weight != math.inf else 1 + dealer.random() if wanted[at] else dealer.random()) for at in range(len(wanted))]
    chosen = set(sorted(range(len(wanted)), key=lambda at: -keys[at])[:count])
    return [at in chosen for at in range(len(wanted))]


def to_one_quarter(labels: Labels, quarter_of: dict[str, list[int]], weight: float, dealer: random.Random) -> Labels:
    quarter = dealer.randrange(1, 5)
    return in_rings(labels, lambda ring, size, count: drawn_to([found == quarter for found in quarter_of[ring]], count, weight, dealer))


def under_own(layout: Layout, labels: Labels, weight: float, dealer: random.Random) -> Labels:
    out = {place: list(found) for place, found in labels.items()}
    dealer.shuffle(out["1"])
    under = {inner for inner, outer in layout.rays if out["1"][outer]}
    out["3"] = drawn_to([at in under for at in range(len(labels["3"]))], sum(labels["3"]), weight, dealer)
    return out


class Layout:
    """
    Where the words of the wheel stand: the words of every ring in its order, how many glyphs of marks stand
    before and after each (and which, after it), and which word of ring 1 lies over the middle of which word
    of ring 3.
    """

    def __init__(self) -> None:
        self.rings = material.ring_items()
        self.words = {ring: [item for item in items if item.word] for ring, items in self.rings.items()}
        self.beyond = material.words_beyond_rings()
        self.marks_before: dict[str, list[int]] = {}
        self.marks_after: dict[str, list[int]] = {}
        self.groups_after: dict[str, list[tuple[str, ...]]] = {}
        for ring, items in self.rings.items():
            at_place = {item.place: at for at, item in enumerate(self.words[ring])}
            self.marks_before[ring] = [0] * len(self.words[ring])
            self.marks_after[ring] = [0] * len(self.words[ring])
            self.groups_after[ring] = [()] * len(self.words[ring])
            for before, marks, after in material.across_marks(items):
                self.groups_after[ring][at_place[before.place]] = material.mark_glyphs(marks)
                self.marks_after[ring][at_place[before.place]] = len(material.mark_glyphs(marks))
                self.marks_before[ring][at_place[after.place]] = len(material.mark_glyphs(marks))
        self.rays = [(inner, outer) for inner, word in enumerate(self.words["3"]) for outer, over in enumerate(self.words["1"]) if (word.middle - over.start) % 360 <= (over.end - over.start) % 360]

    def labelled(self, own: Callable[[str], bool]) -> Labels:
        out = {ring: [own(item.text) for item in self.words[ring]] for ring in RINGS}
        out[material.CENTRE] = [own(word.text) for word in self.beyond if word.ring == material.CENTRE]
        out[material.OUTSIDE] = [own(word.text) for word in self.beyond if word.ring == material.OUTSIDE]
        return out


if __name__ == "__main__":
    main()
