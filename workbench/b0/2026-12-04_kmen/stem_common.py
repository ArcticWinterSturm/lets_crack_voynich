"""
Do the STEMS of consecutive words of a line stand on neighbouring items of a ring of the wheel of f57v? The stem, the
match with an item, the step, the three nulls, the walk inside a line and the planted texts. Shared by stem_walk.py,
stem_show.py and test_stem_common.py.

Hypothesis  "carrier stem and adjustment": the scribe goes along the items of one ring, item by item; the item gives
            the base of the word and the plain letter says how the base is adjusted (a prefix, the number of `e`,
            the ending). Babble is the same item adjusted twice: the finger stands.
Stem        of a word and of an item, by one rule, on the units of box.sources (`ch`, `sh` signs of the wheel, a
            bench with a tall sign one unit). Four levels, registered as an axis:
              N1  a prefix is cut once: `q o` before a tall sign (`t k p f`) or `ch` / `sh`, else `o` or `y` before
                  one. Nothing else is a prefix (not a lone `q`, not before a bench).
              N2  N1, and every run of `e` is one `e`.
              N3  N2, and `f` is `p` (`cfh` is `cph`), a last `aiin` is `ain`, and an ending `e d y`, else `d y`, is
                  `y` when at least one unit is left before it. Applied once.
              N4  N3, and an ending `e y` is `y` when at least one unit is left before it. N3 as worded leaves
                  `otey` and `oteedy` apart (`t e y`, `t y`); N4 is the level that joins them.
            The first word of a paragraph that starts with a tall sign is read both as written and without that
            sign (`pdaiin` = `p d aiin` or `d aiin`): whether the sign is glued on is not decided by the reader.
Match       exact: a stem of the word (any reading) is the stem of the item. loose (shown beside, no verdict): the
            stem of the item starts the stem of the word or the other way round, the shorter at least 2 units, or
            they are the same.
Place       the number of the item along the ring in the order of reading, marks of one sign among them (`all`);
            beside it `words`: only the items box.sources calls a word, numbered among themselves. The centre is
            its nine inscriptions in the order box.sources gives them.
Step        of two consecutive words of a line that both have an item on the ring. With several items the nearest
            pair is taken (the same on every null): `stand` when the two sets share an item, else `forward` when an
            item of the second is the next after an item of the first, `backward` the other way. The main value is
            the share of pairs that stand or step one forward; the backward reading of the ring is stand or one
            backward. Beside: forward alone, within 1 and within 2 either way.
Nulls       a  the wheel dealt matched (box.wheel.dealt_items through order_common.dealt_places; rings 1, 3, 4)
            b  the items of the ring in a random order (order_common.shuffled_places)
            c  the words dealt within their line, the wheel as drawn
            a and b keep every set of items and so every pair that stands.
Walk        in a line: consecutive words with items and one item per word such that every step is 0 or one in the
            direction read. Its size is the number of moving steps, then the number of words.
Plant       a text of a given shape written from one ring: per word the finger stands (0.3) or goes one item on, a
            line starts at a random item; the item is adjusted (prefix, runs of `e`, ending) at the frequencies of
            the book given. Local errors: 0.05 of the words are a word of the book instead. `share` < 1: only that
            share of the words comes from the finger (it moves only when it writes), the rest are book words.
            `walk=False`: every finger word comes from a random item.
Merged      nothing but what the level says; every reading of a word counts.
"""

from __future__ import annotations

import random
import functools
import itertools
import collections
from dataclasses import dataclass

import numpy as np

import order_common as order
from box import sources
from box.sources import f66r

Units = tuple[str, ...]
Word = tuple[Units, ...]
ItemSet = tuple[int, ...]
TALL = ("t", "k", "p", "f")
OPENERS = (*TALL, "ch", "sh")
LEVELS = ("N1", "N2", "N3", "N4")
RINGS = (1, 3, 4, 0)
DEALT_RINGS = (1, 3, 4)
MATCHES = ("exact", "loose")
VIEWS = ("all", "words")
DIRECTIONS = ("forward", "backward")
LOOSE_UNITS = 2
STAND = 1
FORWARD = 2
BACKWARD = 4
WITHIN1 = 8
WITHIN2 = 16
MEASURES = {
    "stand or forward": STAND | FORWARD,
    "stand or backward": STAND | BACKWARD,
    "stand": STAND,
    "forward": FORWARD,
    "backward": BACKWARD,
    "within 1": WITHIN1,
    "within 2": WITHIN2,
}
MAIN = {"forward": "stand or forward", "backward": "stand or backward"}
STAY = 0.3
ERRORS = 0.05
CACHE_LIMIT = 20000


@dataclass(frozen=True)
class Line:
    locus: str
    first: bool
    written: tuple[str, ...]
    words: tuple[Word, ...]


@dataclass(frozen=True)
class Text:
    name: str
    lines: tuple[Line, ...]

    def only(self, name: str, first: bool) -> Text:
        return Text(name, tuple(line for line in self.lines if line.first == first))

    def without(self, loci: tuple[str, ...]) -> Text:
        return Text(self.name, tuple(line for line in self.lines if line.locus not in loci))


@dataclass(frozen=True)
class Adjustment:
    """What a word adds to its stem: the prefix cut by N1, the lengths of its runs of `e` and the ending."""

    prefix: str
    e_runs: tuple[int, ...]
    ending: str

    def __str__(self) -> str:
        runs = ",".join(str(run) for run in self.e_runs) or "-"
        return f"{self.prefix or '-'}/e{runs}/{self.ending or '-'}"


@dataclass(frozen=True)
class Variant:
    ring: int
    level: str
    match: str = "exact"
    view: str = "all"

    def __str__(self) -> str:
        return f"ring {self.ring or 'centre'} {self.level} {self.match} {self.view}"


@dataclass(frozen=True)
class Chain:
    """The best walk of a line: its words (first, last index) and the item of every word."""

    moves: int
    words: int
    start: int
    items: tuple[int, ...]


@dataclass(frozen=True)
class Book:
    """The frequencies a plant adjusts by, and the words it errs with."""

    prefixes: tuple[tuple[Units, ...], tuple[int, ...]]
    e_runs: tuple[tuple[int, ...], tuple[int, ...]]
    y_endings: tuple[tuple[Units, ...], tuple[int, ...]]
    a_endings: tuple[tuple[Units, ...], tuple[int, ...]]
    words: tuple[tuple[Units, ...], tuple[int, ...]]


def manuscript_text(name: str, paragraphs: list[list[list]]) -> Text:
    """
    Paragraphs of lines of box.sources words as a Text; empty lines are dropped.

    Args:
        name: The name of the text.
        paragraphs: Paragraphs as box.sources gives them (Page.paragraphs), of any number of pages.
    """
    lines = []
    for paragraph in paragraphs:
        kept = [line for line in paragraph if line]
        for number, line in enumerate(kept):
            words = [tuple(tuple(reading) for reading in word.readings()) for word in line]
            if number == 0:
                words[0] = with_bare_start(words[0])
            lines.append(Line(line[0].locus, number == 0, tuple(word.written for word in line), tuple(words)))
    return Text(name, tuple(lines))


def paper_f66r() -> Text:
    """f66r from the paper transcript, its lines cut into the paragraphs box.sources gives the page."""
    starts = {paragraph[0][0].locus for paragraph in sources.page("f66r")[0].paragraphs}
    paragraphs: list[list[list]] = []
    for line in f66r.lines("paper"):
        if line[0].locus in starts or not paragraphs:
            paragraphs.append([])
        paragraphs[-1].append(line)
    return manuscript_text("f66r", paragraphs)


def pages_text(name: str, text: sources.manuscript.Text) -> Text:
    return manuscript_text(name, [paragraph for page in text for paragraph in page.paragraphs])


def with_bare_start(word: Word) -> Word:
    """The first word of a paragraph: every reading that starts with a tall sign also without it."""
    bare = [reading[1:] for reading in word if len(reading) > 1 and reading[0] in TALL]
    return tuple(dict.fromkeys((*word, *bare)))


def split_prefix(units: Units) -> tuple[Units, Units]:
    if len(units) > 2 and units[:2] == ("q", "o") and units[2] in OPENERS:
        return units[:2], units[2:]
    if len(units) > 1 and units[0] in ("o", "y") and units[1] in OPENERS:
        return units[:1], units[1:]
    return (), units


def collapse_e(units: Units) -> Units:
    return tuple(unit for unit, before in zip(units, (None, *units)) if not (unit == "e" and before == "e"))


def stem(units: Units, level: str) -> Units:
    """The stem of a word or an item at a level (module, Stem)."""
    found = split_prefix(units)[1]
    if level == "N1":
        return found

    found = collapse_e(found)
    if level == "N2":
        return found

    found = tuple({"f": "p", "cfh": "cph"}.get(unit, unit) for unit in found)
    if found[-1] == "aiin":
        found = (*found[:-1], "ain")
    if len(found) > 3 and found[-3:] == ("e", "d", "y"):
        found = (*found[:-3], "y")
    elif len(found) > 2 and found[-2:] == ("d", "y"):
        found = (*found[:-2], "y")
    if level == "N3":
        return found

    if len(found) > 2 and found[-2:] == ("e", "y"):
        found = (*found[:-2], "y")
    return found


def split_ending(units: Units) -> tuple[Units, Units]:
    """The ending N4 joins: a last `aiin` / `ain`, or a run of `e`, a `d` and the last `y`, one unit left before."""
    if len(units) > 1 and units[-1] in ("aiin", "ain"):
        return units[:-1], units[-1:]
    if len(units) < 2 or units[-1] != "y":
        return units, ()

    cut = len(units) - 1
    if cut > 1 and units[cut - 1] == "d":
        cut -= 1
    while cut > 1 and units[cut - 1] == "e":
        cut -= 1
    return units[:cut], units[cut:]


def adjustment(units: Units) -> Adjustment:
    prefix, rest = split_prefix(units)
    runs = tuple(len(list(run)) for unit, run in itertools.groupby(rest) if unit == "e")
    return Adjustment("".join(prefix), runs, "".join(split_ending(rest)[1]))


@functools.cache
def ring_stems(ring: int, level: str) -> tuple[Units, ...]:
    return tuple(stem(item, level) for item in order.items_of(ring))


@functools.cache
def kept_items(ring: int, view: str) -> tuple[int, ...]:
    """The items that are places under a view: all of them, or only those box.sources calls a word."""
    kinds = [item.kind for item in order.wheel_data.glyphs(ring)]
    return tuple(k for k, kind in enumerate(kinds) if view == "all" or kind == "word")


def loosely(mine: Units, theirs: Units) -> bool:
    if mine == theirs:
        return True
    shared = min(len(mine), len(theirs))
    return shared >= LOOSE_UNITS and mine[:shared] == theirs[:shared]


@functools.lru_cache(maxsize=400000)
def item_set(word: Word, variant: Variant) -> ItemSet:
    """The items of the ring a word may be an adjustment of, as their numbers in the ring as drawn."""
    stems = {stem(reading, variant.level) for reading in word if reading}
    same = (lambda mine, theirs: mine == theirs) if variant.match == "exact" else loosely
    ring = ring_stems(variant.ring, variant.level)
    return tuple(k for k in kept_items(variant.ring, variant.view) if any(same(mine, ring[k]) for mine in stems))


def sets_of(text: Text, variant: Variant) -> tuple[tuple[ItemSet, ...], ...]:
    return tuple(tuple(item_set(word, variant) for word in line.words) for line in text.lines)


def pairs_of(sets: tuple[tuple[ItemSet, ...], ...]) -> collections.Counter:
    """Consecutive words of a line that both have an item, counted per pair of sets."""
    return collections.Counter(
        (first, second) for line in sets for first, second in itertools.pairwise(line) if first and second
    )


def drawn_places(ring: int) -> np.ndarray:
    return order.drawn_places(ring)


def null_places(ring: int, null: str, draws: int, seed: int) -> np.ndarray:
    """
    The wheels of null a or b as [draw][item] the place of the item.

    Raises:
        ValueError: Null a of the centre, which box.wheel.dealt_items does not deal.
    """
    if null == "b":
        return order.shuffled_places(ring, draws, seed)
    if ring not in DEALT_RINGS:
        raise ValueError(f"ring {ring} is not dealt by box.wheel.dealt_items")
    return order.dealt_places(ring, draws, seed)


def view_places(places: np.ndarray, ring: int, view: str) -> np.ndarray:
    """The places of a view: the rank of every kept item among the kept ones; the other items get -1."""
    kept = list(kept_items(ring, view))
    out = np.full_like(places, -1)
    out[:, kept] = places[:, kept].argsort(axis=1).argsort(axis=1)
    return out


def pair_bits(first: ItemSet, second: ItemSet, places: np.ndarray, size: int) -> np.ndarray:
    """Per wheel what the nearest pair of items of two sets does, as bits STAND, FORWARD, BACKWARD, WITHIN1, WITHIN2."""
    ahead = (places[:, second][:, None, :] - places[:, first][:, :, None]) % size
    ahead = ahead.reshape(len(places), -1)
    back = (-ahead) % size
    near = np.minimum(ahead, back).min(axis=1)
    stand = near == 0
    out = stand * STAND
    out = out + (~stand & (ahead == 1).any(axis=1)) * FORWARD
    out = out + (~stand & (back == 1).any(axis=1)) * BACKWARD
    out = out + (near <= 1) * WITHIN1
    out = out + (near <= 2) * WITHIN2
    return out.astype(np.uint8)


class Wheels:
    """A set of wheels of one ring and view with the bits of every pair of sets it was asked for."""

    def __init__(self, ring: int, view: str, places: np.ndarray) -> None:
        self.size = len(kept_items(ring, view))
        self.places = view_places(places, ring, view)
        self.known: dict[tuple[ItemSet, ItemSet], np.ndarray] = {}

    def bits(self, pair: tuple[ItemSet, ItemSet]) -> np.ndarray:
        if pair not in self.known:
            if len(self.known) >= CACHE_LIMIT:
                self.known.clear()
            self.known[pair] = pair_bits(*pair, self.places, self.size)
        return self.known[pair]

    def shares(self, pairs: collections.Counter, names: tuple[str, ...] = tuple(MEASURES)) -> dict[str, np.ndarray]:
        """Per measure named and wheel the share of the pairs that do it; nan with no pair."""
        total = sum(pairs.values())
        if not total:
            return {name: np.full(len(self.places), np.nan) for name in names}

        out = {name: np.zeros(len(self.places)) for name in names}
        for pair, count in pairs.items():
            bits = self.bits(pair)
            for name in names:
                out[name] += count * ((bits & MEASURES[name]) > 0)
        return {name: found / total for name, found in out.items()}


def line_shuffled_shares(
    sets: tuple[tuple[ItemSet, ...], ...], wheel: Wheels, draws: int, rng: np.random.Generator
) -> dict[str, list[float]]:
    """Null c: the shares of the text with the words dealt within every line, `draws` times, on one wheel."""
    known = sorted({found for line in sets for found in line if found})
    number = {found: k for k, found in enumerate(known)}
    table = np.zeros((len(known), len(known)), dtype=np.uint8)
    for first, second in itertools.product(known, repeat=2):
        table[number[first], number[second]] = wheel.bits((first, second))[0]

    word = np.array([number.get(found, -1) for line in sets for found in line], dtype=np.int64)
    line_of = np.repeat(np.arange(len(sets)), [len(line) for line in sets])
    inside = line_of[1:] == line_of[:-1]
    out: dict[str, list[float]] = {name: [] for name in MEASURES}
    for _ in range(draws):
        dealt = word[np.argsort(line_of + rng.random(len(word)))]
        both = inside & (dealt[1:] >= 0) & (dealt[:-1] >= 0)
        bits = table[dealt[:-1][both], dealt[1:][both]]
        for name, mask in MEASURES.items():
            out[name].append(float(((bits & mask) > 0).mean()) if len(bits) else float("nan"))
    return out


def best_chain(
    line: tuple[ItemSet, ...], places: np.ndarray, size: int, direction: str, longest: bool = False
) -> Chain | None:
    """
    The best walk of a line on one wheel (module, Walk).

    Args:
        line: The set of items of every word, empty for a word with none.
        places: [item] the place of the item.
        size: The number of places of the ring.
        direction: "forward" or "backward".
        longest: Rank by the number of words first (the longest run of steps); else by the moving steps first.

    Returns:
        The best chain of at least two words, None when the line has none.
    """
    sign = 1 if direction == "forward" else -1
    best: tuple[tuple[int, int], int, int] | None = None
    before: dict[int, tuple[int, int, int | None]] = {}
    trail: list[dict[int, tuple[int, int, int | None]]] = []
    for at, found in enumerate(line):
        now: dict[int, tuple[int, int, int | None]] = {}
        for item in found:
            now[item] = (0, 1, None)
            for last, (moves, words, _) in before.items():
                step = (int(places[item]) - int(places[last])) * sign % size
                if step > 1:
                    continue
                reached = (moves + step, words + 1, last)
                if rank(reached, longest) > rank(now[item], longest):
                    now[item] = reached
            if now[item][1] > 1 and (best is None or rank(now[item], longest) > best[0]):
                best = (rank(now[item], longest), at, item)
        trail.append(now)
        before = now

    if best is None:
        return None

    _, at, item = best
    moves, words, _ = trail[at][item]
    items = []
    while item is not None:
        items.append(item)
        item = trail[at][item][2]
        at -= 1
    return Chain(moves, words, at + 1, tuple(reversed(items)))


def rank(reached: tuple[int, int, int | None], longest: bool) -> tuple[int, int]:
    return (reached[1], reached[0]) if longest else (reached[0], reached[1])


def segments_of(sets: tuple[tuple[ItemSet, ...], ...]) -> collections.Counter:
    """The lines with at least one pair of consecutive words with items, counted per line of sets."""
    return collections.Counter(
        line for line in sets if any(first and second for first, second in itertools.pairwise(line))
    )


def chain_sizes(
    segments: collections.Counter, places: np.ndarray, size: int, direction: str, longest: bool = False
) -> collections.Counter:
    """How many lines have a best walk of every (moves, words) on one wheel."""
    out: collections.Counter = collections.Counter()
    for line, count in segments.items():
        chain = best_chain(line, places, size, direction, longest)
        if chain is not None:
            out[chain.moves, chain.words] += count
    return out


def book_of(words: list[Units]) -> Book:
    """The frequencies of prefixes, runs of `e` and endings among the words given (their first reading)."""
    prefixes: collections.Counter = collections.Counter()
    runs: collections.Counter = collections.Counter()
    y_endings: collections.Counter = collections.Counter()
    a_endings: collections.Counter = collections.Counter()
    for word in words:
        prefix, rest = split_prefix(word)
        if rest and rest[0] in OPENERS:
            prefixes[prefix] += 1
        runs.update(len(list(run)) for unit, run in itertools.groupby(rest) if unit == "e")
        ending = split_ending(rest)[1]
        if ending and ending[-1] == "y":
            y_endings[ending] += 1
        elif ending:
            a_endings[ending] += 1
    return Book(*(weighted(found) for found in (prefixes, runs, y_endings, a_endings, collections.Counter(words))))


def weighted(found: collections.Counter) -> tuple[tuple, tuple[int, ...]]:
    ordered = sorted(found.items(), key=lambda pair: (-pair[1], str(pair[0])))
    return tuple(key for key, _ in ordered), tuple(count for _, count in ordered)


def adjusted(item: Units, book: Book, rng: random.Random) -> Units:
    """An item written as a word: its prefix, runs of `e` and ending drawn anew from the book."""
    _, rest = split_prefix(item)
    core, ending = split_ending(rest)
    out: list[str] = []
    if core[0] in OPENERS:
        out.extend(rng.choices(*book.prefixes)[0])
    for unit, run in itertools.groupby(core):
        length = len(list(run))
        out.extend([unit] * (rng.choices(*book.e_runs)[0] if unit == "e" else length))
    if ending and ending[-1] == "y":
        out.extend(rng.choices(*book.y_endings)[0])
    elif ending:
        out.extend(rng.choices(*book.a_endings)[0])
    return tuple(out)


def planted(
    name: str, shape: tuple[int, ...], ring: int, book: Book, rng: random.Random, walk: bool = True, share: float = 1.0
) -> Text:
    """A text of `shape` (words per line) written from the ring (module, Plant)."""
    items = order.items_of(ring)
    lines = []
    for number, length in enumerate(shape):
        finger = rng.randrange(len(items))
        line = []
        for _ in range(length):
            if rng.random() >= share or rng.random() < ERRORS:
                line.append(rng.choices(*book.words)[0])
                continue

            if not walk:
                finger = rng.randrange(len(items))
            elif rng.random() >= STAY:
                finger = (finger + 1) % len(items)
            line.append(adjusted(items[finger], book, rng))
        lines.append(
            Line(f"{name}.{number}", False, tuple("".join(word) for word in line), tuple((word,) for word in line))
        )
    return Text(name, tuple(lines))
