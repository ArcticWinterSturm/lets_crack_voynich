"""
Control of the proposal 'priklady': the mark groups of rings 1 and 3 dealt anew among the gaps between the words.

Question  The proposal says the word right after a group is the odd one (median 2.5 times in the book, 9 of 20
          nowhere else, its rest begins with a rare sign in 8 of 20) and the later words of an entry are common
          (median 40). Does a ring whose groups stand in gaps chosen by lot say the same?
Null      bar    The words of each ring stay in their order, each ring is closed. The gap at the start bar
                 keeps its group; the other groups of the ring go to other gaps drawn without return, one
                 group to a gap. As in the reader's cut, the word after the bar of ring 3 (the header) is not
                 a word after a group.
          free   The same with the start bar dealt like any other gap and its word counted.
          words  The groups stay where they are and the 48 words are dealt over the 48 word places.
Counted   For the words right after a group: median of times in the book, how many nowhere else, how many at
          most five times, their mean rank among the 48 ring words, how many rests begin with a rare sign, with
          the reader's set (o e l r p) and with every sign but the three common ones (k, ch, a). The same for
          the words right before a group, and for the words that touch a group on any side.
          Times in the book: as written and with free variants merged over joined runs (base.WAYS).
Share     How many of DEALS deals are at least as far out as the rings on each count.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > deal_run.txt
"""

from __future__ import annotations

import base
import random
import statistics

SEED = 5701
DEALS = 20000
READER_RARE = set("oelrp")
COMMON_FIRST = {"k", "ch", "a"}


def main() -> None:
    rings = {name: Ring(base.rings()[name]) for name in ("ring3", "ring1")}
    for name, ring in rings.items():
        print(f"{name}: {len(ring.words)} words, groups in the gaps before the words {sorted(ring.gaps)} ({len(ring.gaps)} groups)")

    for way in ("written", "both"):
        print(f"\n######## times in the book counted '{way}'")
        every = [word for ring in rings.values() for word in ring.words]
        known = Known(every, way)
        for variant in ("bar", "free", "words"):
            rng = random.Random(SEED)
            real = measured(rings, {name: ring.gaps for name, ring in rings.items()}, {name: ring.words for name, ring in rings.items()}, variant, known)
            dealt = []
            for _ in range(DEALS):
                gaps, words = deal(rings, variant, rng)
                dealt.append(measured(rings, gaps, words, variant, known))
            print(f"\n   variant '{variant}'")
            for key, low in KEYS:
                values = [row[key] for row in dealt]
                out = sum(value <= real[key] if low else value >= real[key] for value in values) / DEALS
                print(f"      {key:50} rings {real[key]:6.2f}   deals mean {statistics.mean(values):6.2f}   as far out in {out:6.1%}")
            both = sum(row["after: nowhere else"] >= real["after: nowhere else"] and row["after: median"] <= real["after: median"] for row in dealt) / DEALS
            print(f"      after: median as low AND as many nowhere else: {both:6.1%}")


def deal(rings: dict[str, Ring], variant: str, rng: random.Random) -> tuple[dict[str, set[int]], dict[str, list[str]]]:
    if variant == "words":
        every = [word for ring in rings.values() for word in ring.words]
        rng.shuffle(every)
        words, at = {}, 0
        for name, ring in rings.items():
            words[name] = every[at : at + len(ring.words)]
            at += len(ring.words)
        return {name: ring.gaps for name, ring in rings.items()}, words

    gaps = {}
    for name, ring in rings.items():
        size = len(ring.words)
        if variant == "bar":
            gaps[name] = {0} | set(rng.sample(range(1, size), len(ring.gaps) - 1))
        else:
            gaps[name] = set(rng.sample(range(size), len(ring.gaps)))
    return gaps, {name: ring.words for name, ring in rings.items()}


def measured(rings: dict[str, Ring], gaps: dict[str, set[int]], words: dict[str, list[str]], variant: str, known: Known) -> dict[str, float]:
    after, before, touching, apart = [], [], [], []
    for name in rings:
        size = len(words[name])
        for place, word in enumerate(words[name]):
            is_after = place in gaps[name] and not (variant != "free" and name == "ring3" and place == 0)
            is_before = (place + 1) % size in gaps[name]
            if is_after:
                after.append(word)
            if is_before:
                before.append(word)
            (touching if place in gaps[name] or is_before else apart).append(word)

    found = {}
    for label, group in (("after", after), ("before", before), ("touching", touching)):
        values = [known.times[word] for word in group]
        found[f"{label}: median"] = statistics.median(values)
        found[f"{label}: nowhere else"] = sum(value == 0 for value in values)
        found[f"{label}: share nowhere else"] = sum(value == 0 for value in values) / len(values)
        found[f"{label}: at most five times"] = sum(value <= 5 for value in values)
        found[f"{label}: mean rank among the 48"] = statistics.mean(known.rank[word] for word in group)
    firsts = [known.first[word] for word in after]
    found["after: rest begins with o e l r p"] = sum(first in READER_RARE for first in firsts)
    found["after: rest begins with a sign other than k ch a"] = sum(first not in COMMON_FIRST for first in firsts)
    rest = [known.times[word] for word in apart]
    found["touching minus apart: share nowhere else"] = found["touching: share nowhere else"] - sum(value == 0 for value in rest) / len(rest)
    return found


def ranks(values: list[int]) -> list[float]:
    order = sorted(range(len(values)), key=lambda place: values[place])
    out = [0.0] * len(values)
    place = 0
    while place < len(order):
        stop = place
        while stop + 1 < len(order) and values[order[stop + 1]] == values[order[place]]:
            stop += 1
        for at in range(place, stop + 1):
            out[order[at]] = (place + stop) / 2 + 1
        place = stop + 1
    return out


class Ring:
    """
    A ring as its words in order and the gaps that hold a mark group; gap n is the gap before word n, gap 0 the
    start bar.
    """

    def __init__(self, items: tuple[base.Item, ...]) -> None:
        self.words: list[str] = []
        self.gaps: set[int] = set()
        for text, is_mark in items:
            if is_mark:
                self.gaps.add(len(self.words))
            else:
                self.words.append(text)
        self.gaps = {gap % len(self.words) for gap in self.gaps}


class Known:
    """
    What is known of every ring word once and for all deals: times in the book, rank among the ring words, the
    first glyph of its rest.
    """

    def __init__(self, every: list[str], way: str) -> None:
        self.times = {word: base.times(word, way) for word in every}
        self.rank = dict(zip(every, ranks([self.times[word] for word in every])))
        self.first = {word: base.rest_first(word) for word in every}


KEYS = (
    ("after: median", True),
    ("after: nowhere else", False),
    ("after: at most five times", False),
    ("after: mean rank among the 48", True),
    ("after: rest begins with o e l r p", False),
    ("after: rest begins with a sign other than k ch a", False),
    ("before: median", True),
    ("before: nowhere else", False),
    ("before: at most five times", False),
    ("before: mean rank among the 48", True),
    ("touching: median", True),
    ("touching: share nowhere else", False),
    ("touching: mean rank among the 48", True),
    ("touching minus apart: share nowhere else", False),
)


if __name__ == "__main__":
    main()
