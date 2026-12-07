"""
Two readers of "the stem is an anchor on the wheel and the adjustments of the words say where to go from it", the
halves of the picture the readers of 7 Dec 2026 (grouped edits: the stem dropped; anchor and shift: one letter per
word) left unmeasured. The texts are spoj_text.py; the readers, the nulls, the planted texts and the end through the
battery are here. Shared by spoj_run.py, spoj_show.py and the tests.

Anchor    the place of the stem N4 on the row of seventeen of ring 2 (box.battery.stem_runs, rules tall / first /
          last); a stem with no sign of the row is BARE.
Family B  ANCHOR AND GROUP. The words of a segment (axis `reset`: a line or a paragraph; the phase is zero at its
          start) are taken k at a time (k = 2, 3); the words left at the end of the segment carry nothing and are
          counted (`idle`). A group is ONE letter: letter = alphabet[(pos + shift(symbol)) mod 17], where the symbol
          is the k digits of the words' edits under a view of box.battery.edit_digits (the views of the hand, built
          from its learning pages; of f57r + f66r from both pages) and pos is, axis `anchors`, the place of the anchor of the first word (`first`)
          or the sum mod 17 of the places of all k words (`sum`). The shift of every symbol is a searched value, any
          of the seventeen; a bare stem has one searched place; the order of the alphabet on the row is searched
          with them (box.battery.additive_key, the anchors given).
Family C  WHICH RING. The stem says a ray (the place of its anchor on the row, in one of the four quarters of the
          wheel), one part of the edit says the ring (axis `part`: the prefix `- o qo y`, the number of `e` 0 1 2 3,
          or the ending `- y dy ain/aiin`; four values, four rings), and the word is the SIGN that lies on that ray
          on that ring of the wheel as drawn (box.wheel.rays; ring 2 is the row itself). A bare stem has no ray and
          is a sign of its own per ring. The table value -> ring (24 of them) and the quarter (4) are searched: for
          each of the 96 a key sign -> one of seventeen letters is searched (box.battery.many_to_one) and the one
          with the best score of the learning pages is taken, the score counted over the classes (place, value) so
          that it is the same text under every table: score of the search - sum over signs of n log2 n. Two
          steps: a quick search (QUICK_BUDGET) for all 96, the full one (RING_BUDGET) for the FULL_SEARCHES best.
Split     pages alternately (spoj_text): the key is searched on the learning pages, the held-out pages are read
          with it; a unit with a symbol or sign the learning pages did not have is UNREAD.
Reader    own value, never the verdict: `order` = trigram minus unigram, bits per letter, on the held-out letters.
Battery   the held-out letters as decrypt.Reading (a section per page, a read unit a word of one place, an unread
          one a slip), decrypt.solve(shifts=False), decrypt.segment: C = Latin bits per letter, E = the share of
          letters inside dictionary forms of three letters and more.
Nulls     each through the same reader and battery, searched anew:
            line      the words of every line in a new order, the first and the last word in place
            adjust    the edits dealt among the words of the same stem within the page (box.control.dealt_values)
            r2_order  the text as it is, read with the seventeen places of the row in a random order
            matched   family C only: the text as it is, read over a wheel whose items of rings 1, 3, 4 are dealt
                      among the places of items with as many signs (box.wheel.dealt_items.dealt_rings)
Plant     Latin written by the SAME rule on the shape of a manuscript text with the manuscript's own words, so the
          tie of an edit to its stem stays. B: the groups of the text are the stock; a key of the reader's kind is
          fitted so that the groups of every letter come near the language's share (anchor_common.balanced_key);
          a letter is written by a group of the stock that the key reads as it, drawn by count. C: a table, a quarter
          and a key sign -> letter (the signs by falling count, each to the letter that lacks most); a letter is
          written by a word of the stock whose sign carries it. The scribe's knobs (anchor_common.Writer: the same
          class for a repeated letter, the finger stays, a unit written twice) are set to the manuscript's shares
          of neighbouring units of the same class and of the same anchor. errors > 0: that share of local slips,
          half a wrong unit, half two neighbouring words of a line swapped. profile() says how far a plant is
          from the manuscript.
Merged    what the stem N4 and the edit merge, `ain` and `aiin` as one value of the ending in family C.
"""

from __future__ import annotations

import random
import itertools
import collections
from dataclasses import dataclass

import numpy as np

import spoj_text
import anchor_common as anchor
from box.wheel import rays
from box.wheel import dealt_items
from box.battery import decrypt
from box.battery import stem_runs
from box.battery import edit_digits
from box.battery import many_to_one
from box.battery import additive_key
from box.control import streams
from box.control import line_nulls
from box.control import dealt_values
from box.plaintext import folded17

SEED = 20261207
DRAWS = 20
PLACES = stem_runs.PLACES
BARE_PARAM = PLACES
ZERO_PARAM = PLACES + 1
FIRST_SYMBOL = PLACES + 2
RING_VALUES = {"prefix": ("", "o", "qo", "y"), "e": (0, 1, 2, 3), "ending": ("", "y", "dy", "ain")}
ENDING_MERGED = {"aiin": "ain"}
TABLES = tuple(itertools.permutations(range(len(rays.RINGS))))
RING_BUDGET = many_to_one.Budget(restarts=4, heats=60, moves=40, hot=6.0, cold=0.3, kicks=4, kick=3, sweeps=30)
QUICK_BUDGET = many_to_one.Budget(restarts=1, heats=30, moves=20, hot=6.0, cold=0.3, kicks=0, kick=3, sweeps=10)
FULL_SEARCHES = 6
NULLS = {"B": ("line", "adjust", "r2_order"), "C": ("line", "adjust", "r2_order", "matched")}
VIEWS_B = ("k2s4", "k2s6", "k2s8", "k3prefix", "k3e", "k3ending", "k3sum")
VIEW_PAGES = 12


@dataclass(frozen=True)
class Axis:
    """An axis of a family (module): B has view, reset and anchors; C has part."""

    family: str
    rule: str
    view: str = ""
    reset: str = ""
    anchors: str = ""
    part: str = ""

    def __str__(self) -> str:
        if self.family == "B":
            return f"B {self.view} {self.reset} anchors {self.anchors} rule {self.rule}"
        return f"C ring by {self.part} rule {self.rule}"


@dataclass(frozen=True)
class Read:
    """
    Held-out pages read: per page the letter of every unit (-1 unread), the share of unread units, the share of
    words that carry nothing by the rule, the reader's own order, the score of the learning pages and what was found
    (B: the additive key; C: table, quarter and the key of the signs).
    """

    letters: tuple[np.ndarray, ...]
    unread: float
    idle: float
    order: float
    learned: float
    learned_letters: int
    found: dict


@dataclass(frozen=True)
class Judged:
    c: float
    e: float
    letters: int
    latin: str


@dataclass(frozen=True)
class Plant:
    text: spoj_text.Text
    truth: tuple[np.ndarray, ...]
    knobs: anchor.Knobs
    balance: float
    secret: dict


@dataclass(frozen=True)
class Reach:
    """The reach and the given value of every parameter, as anchor_common.balanced_key takes them."""

    spans: np.ndarray
    fixed: np.ndarray


def axes_b() -> list[Axis]:
    """Family B: every view, reset and kind of anchor under the rule tall; the rules first and last on two views."""
    out = [
        Axis("B", "tall", view, reset, anchors)
        for view in VIEWS_B
        for reset in spoj_text.RESETS
        for anchors in ("first", "sum")
    ]
    out += [
        Axis("B", rule, view, "line", anchors)
        for rule in ("first", "last")
        for view in ("k2s4", "k3sum")
        for anchors in ("first", "sum")
    ]
    return out


def axes_c() -> list[Axis]:
    return [Axis("C", rule, part=part) for part in RING_VALUES for rule in stem_runs.RULES]


def hand_views(unit: str) -> dict[str, edit_digits.View]:
    """
    The views of a unit, built from the edits of the learning pages of its VIEW_PAGES pages; for the stretch of two
    pages from both of them (its one learning page does not have every value of the ending).
    """
    text = spoj_text.manuscript(unit, VIEW_PAGES)
    whole = len(text.pages) <= 2
    return edit_digits.views([edit for edit, learned in zip(text.edits, text.learning()) if learned or whole])


def anchors_of(text: spoj_text.Text, rule: str) -> np.ndarray:
    """Per word the place of its anchor on the row, BARE_PARAM for a bare stem."""
    table = {stem: stem_runs.anchor(stem, rule) for stem in set(text.stems)}
    found = np.array([table[stem] for stem in text.stems], dtype=np.int64)
    return np.where(found == stem_runs.BARE, BARE_PARAM, found)


def unit_words(text: spoj_text.Text, k: int, reset: str) -> np.ndarray:
    """The groups of family B: per group the numbers of its k words, in reading order."""
    found = [
        segment[: len(segment) // k * k].reshape(-1, k)
        for page in text.segments(reset)
        for segment in page
        if len(segment) >= k
    ]
    return np.concatenate(found) if found else np.zeros((0, k), dtype=np.int64)


def grouped_rows(
    text: spoj_text.Text, axis: Axis, view: edit_digits.View, order: np.ndarray | None = None
) -> tuple[np.ndarray, np.ndarray]:
    """
    Family B: per group its row of parameters and the numbers of its words. The row is the given place (of the first
    word's anchor, or the sum mod 17 of the places of the anchors of all k words: they are given, so their sum is
    one given place), then per word counted in it BARE_PARAM for a bare stem (one searched place) or ZERO_PARAM, then
    the symbol. `order` is the place every place of the row is taken for (the null r2_order).
    """
    words = unit_words(text, view.k, axis.reset)
    digits = view.digits(text.edits)[words]
    symbols = digits @ (view.states ** np.arange(view.k - 1, -1, -1))
    places = anchors_of(text, axis.rule)[words]
    if axis.anchors == "first":
        places = places[:, :1]
    bare = places == BARE_PARAM
    given = np.arange(PLACES) if order is None else np.asarray(order, dtype=np.int64)
    total = np.where(bare, 0, np.append(given, 0)[places]).sum(1) % PLACES
    return np.column_stack([total, np.where(bare, BARE_PARAM, ZERO_PARAM), FIRST_SYMBOL + symbols]), words


def reach_of(size: int) -> Reach:
    """Family B: the places of the row and the zero given, the place of a bare stem and the shifts searched freely."""
    fixed = np.concatenate([np.arange(PLACES), [-1, 0], np.full(size, -1)]).astype(np.int64)
    return Reach(np.full(len(fixed), additive_key.FREE, dtype=np.int64), fixed)


def read_grouped(
    text: spoj_text.Text,
    axis: Axis,
    view: edit_digits.View,
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None = None,
) -> Read:
    """Family B: the key searched on the groups of the learning pages, the held-out groups read with it."""
    rows, words = grouped_rows(text, axis, view, order)
    page = text.page[words[:, 0]] if len(words) else np.zeros(0, dtype=np.int64)
    reach = reach_of(view.size)
    learned = page % 2 == 0
    stream = additive_key.Stream(
        [rows[page == number] for number in range(0, len(text.pages), 2)], reach.spans, reach.fixed
    )
    found = additive_key.search(stream, model, anchor.BUDGET, rng, anchor.STAGES)
    seen = np.zeros(len(reach.fixed), dtype=bool)
    seen[np.unique(rows[learned])] = True
    held = np.where(seen[rows], rows, -1)
    letters = additive_key.apply(found.key, [held[page == number] for number in range(1, len(text.pages), 2)])
    return read_of(letters, 1 - words.size / max(1, len(text)), found.per_letter, found.letters, model, {
        "theta": found.key.theta.tolist(), "sigma": found.key.sigma.tolist(),
    })  # fmt: skip


def read_of(
    letters: list[np.ndarray], idle: float, learned: float, learned_letters: int, model: folded17.Model, found: dict
) -> Read:
    units = sum(len(page) for page in letters)
    unread = sum(int((page < 0).sum()) for page in letters) / max(1, units)
    return Read(tuple(letters), unread, idle, anchor.order_of(letters, model), learned, learned_letters, found)


def ring_values(text: spoj_text.Text, part: str) -> np.ndarray:
    """Family C: per word the value 0..3 of the part of its edit that says the ring."""
    index = {value: number for number, value in enumerate(RING_VALUES[part])}
    return np.array([index[ENDING_MERGED.get(value, value)] for value in map(part_value(part), text.edits)])


def part_value(part: str):
    return lambda edit: getattr(edit, part)


def sign_table(rings: rays.Rings | None = None) -> tuple[np.ndarray, list[str]]:
    """
    Family C: per (quarter, place or BARE_PARAM, ring index) the number of the sign on that ray, and the signs by
    number; a bare stem is a sign of its own per ring.
    """
    table = rays.table(rings)
    names = sorted(set(table.values())) + [f"bare on ring {ring}" for ring in rays.RINGS]
    number = {name: at for at, name in enumerate(names)}
    out = np.zeros((rays.QUARTERS, PLACES + 1, len(rays.RINGS)), dtype=np.int64)
    for (quarter, place, ring), sign in table.items():
        out[quarter, place, rays.RINGS.index(ring)] = number[sign]
    out[:, BARE_PARAM, :] = [number[f"bare on ring {ring}"] for ring in rays.RINGS]
    return out, names


def read_ringed(
    text: spoj_text.Text,
    axis: Axis,
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None = None,
    rings: rays.Rings | None = None,
) -> Read:
    """Family C: table, quarter and key searched on the learning pages (module), the held-out pages read with them."""
    places = anchors_of(text, axis.rule)
    if order is not None:
        places = np.append(np.asarray(order, dtype=np.int64), BARE_PARAM)[places]
    values = ring_values(text, axis.part)
    signs, names = sign_table(rings)
    learned = text.learning()
    pages = range(0, len(text.pages), 2)

    def searched(table: tuple[int, ...], quarter: int, budget: many_to_one.Budget) -> tuple:
        symbols = signs[quarter, places, np.array(table)[values]]
        stream = many_to_one.Stream([symbols[text.page == number] for number in pages], len(names))
        found = many_to_one.search(stream, model, budget, rng)
        counts = np.bincount(symbols[learned], minlength=len(names)).astype(float)
        return found.score - float(many_to_one.xlog(counts).sum()), table, quarter, found, symbols

    quick = [searched(table, quarter, QUICK_BUDGET) for table in TABLES for quarter in range(rays.QUARTERS)]
    quick.sort(key=lambda found: -found[0])
    full = [searched(table, quarter, RING_BUDGET) for _, table, quarter, _, _ in quick[:FULL_SEARCHES]]
    best = max(full, key=lambda found: found[0])

    _, table, quarter, found, symbols = best
    seen = np.bincount(symbols[learned], minlength=len(names)) > 0
    read = np.where(seen[symbols], found.key[symbols], -1)
    letters = [read[text.page == number] for number in range(1, len(text.pages), 2)]
    return read_of(letters, 0.0, found.per_letter, found.letters, model, {
        "table": {str(value): rays.RINGS[table[at]] for at, value in enumerate(RING_VALUES[axis.part])},
        "quarter": quarter,
        "key": {names[sign]: int(found.key[sign]) for sign in np.flatnonzero(seen)},
    })  # fmt: skip


def read(
    text: spoj_text.Text,
    axis: Axis,
    views: dict[str, edit_digits.View],
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None = None,
    rings: rays.Rings | None = None,
) -> Read:
    if axis.family == "B":
        return read_grouped(text, axis, views[axis.view], model, rng, order)
    return read_ringed(text, axis, model, rng, order, rings)


def judged(found: Read) -> Judged:
    """A read text through the battery's solver and split (module, Battery); nan under three letters."""
    reading = anchor.reading_of(found.letters)
    count = reading.letters()
    if count < 3:
        return Judged(float("nan"), float("nan"), count, "")

    solution = decrypt.solve(reading, shifts=False)
    split = decrypt.segment(solution, reading)
    latin = " / ".join("".join(letter or "?" for letter in section) for section in solution.text(reading))
    return Judged(solution.per_letter, split.covered, count, latin)


def null_text(text: spoj_text.Text, kind: str, rng: np.random.Generator) -> spoj_text.Text:
    """
    A null that changes the text (module, Nulls: `line` or `adjust`).

    Raises:
        ValueError: Another kind.
    """
    if kind == "line":
        lines = [line.tolist() for page in text.segments("line") for line in page]
        source = np.array([at for line in line_nulls.inner_order(lines, rng) for at in line], dtype=np.int64)
        return text.with_words(text.name, source)
    if kind == "adjust":
        draw = dealt_values.dealt(adjust_groups(text), rng)
        return text.with_words(text.name, np.arange(len(text)), tuple(text.edits[at] for at in draw.source))
    raise ValueError(f"the null {kind!r} does not change the text")


def adjust_groups(text: spoj_text.Text) -> np.ndarray:
    """Per word the group the null `adjust` deals its edit in: the words of its stem on its page."""
    words = dealt_values.Words.of(list(text.stems), text.page.tolist(), text.line.tolist())
    return dealt_values.groups(words, within="page")


def dealt_wheel(rng: np.random.Generator) -> dict:
    """The rings 1, 3, 4 of the null `matched`."""
    return dealt_items.dealt_rings(rays.drawn_rings(), random.Random(int(rng.integers(2**62))), matched=True)


def null_read(
    text: spoj_text.Text,
    axis: Axis,
    kind: str,
    views: dict[str, edit_digits.View],
    model: folded17.Model,
    drawn: np.random.Generator,
    search: np.random.Generator,
) -> Read:
    """One draw of a null read (module, Nulls)."""
    if kind == "r2_order":
        return read(text, axis, views, model, search, order=drawn.permutation(PLACES))
    if kind == "matched":
        return read(text, axis, views, model, search, rings=dealt_wheel(drawn))
    return read(null_text(text, kind, drawn), axis, views, model, search)


def planted(
    shape: spoj_text.Text,
    axis: Axis,
    views: dict[str, edit_digits.View],
    language: str,
    errors: float,
    seed: int,
) -> Plant:
    """A text of a language written by the rule of the axis on a manuscript text (module, Plant)."""
    rng = streams.np_rng(SEED, "plant", shape.name, str(axis), language, seed)
    slips = streams.np_rng(SEED, "slips", shape.name, str(axis), language, errors, seed)
    model = folded17.trained(language, folded17.held_out_text(language))
    shares = np.exp2(model.uni)
    if axis.family == "B":
        rows, words = grouped_rows(shape, axis, views[axis.view])
        classes, of_unit, counts = np.unique(rows, axis=0, return_inverse=True, return_counts=True)
        of_unit = of_unit.reshape(-1)
        key, balance = anchor.balanced_key(classes, counts.astype(float), reach_of(views[axis.view].size), shares, rng)
        letter_of = key.letters(classes)
        stays = classes[:, 0].tolist()
        secret = {"theta": key.theta.tolist(), "sigma": key.sigma.tolist()}
    else:
        words = np.arange(len(shape)).reshape(-1, 1)
        signs, names = sign_table()
        table = TABLES[int(rng.integers(len(TABLES)))]
        quarter = int(rng.integers(rays.QUARTERS))
        symbols = signs[quarter, anchors_of(shape, axis.rule), np.array(table)[ring_values(shape, axis.part)]]
        labels = dealt_values.numbered(list(zip(shape.stems, shape.edits)))
        _, first, of_unit, counts = np.unique(labels, return_index=True, return_inverse=True, return_counts=True)
        sign_counts = np.bincount(symbols, minlength=len(names)).astype(float)
        of_sign = letters_given(sign_counts, shares)
        letter_of = of_sign[symbols[first]]
        balance = float(
            np.abs(np.bincount(of_sign, weights=sign_counts, minlength=len(shares)) - shares * len(shape)).sum()
        ) / len(shape)
        stays = [shape.stems[at] for at in first]
        secret = {
            "table": {str(value): rays.RINGS[table[at]] for at, value in enumerate(RING_VALUES[axis.part])},
            "quarter": quarter,
        }

    weights = counts.astype(float)
    plain = anchor.plain_stock(language, max(len(words), anchor.DRY_WORDS), 500 + (seed * 1511) % 6000)
    writer = anchor.Writer([(stay, number) for number, stay in enumerate(stays)], weights, letter_of, plain)

    def dry(*parts: object) -> np.random.Generator:
        return streams.np_rng(SEED, "plant dry", shape.name, str(axis), language, seed, *parts)

    knobs = fitted_knobs(writer, *neighbours(of_unit, writer.stem_of[of_unit], shape.page[words[:, 0]]), dry)
    written, truth = writer.write(knobs, len(words), rng)
    for at in np.flatnonzero(slips.random(len(written)) < errors / 2):
        written[at] = int(slips.choice(len(weights), p=weights / weights.sum()))

    members = collections.defaultdict(list)
    for unit, number in enumerate(of_unit):
        members[int(number)].append(unit)
    source = np.arange(len(shape))
    for unit, number in enumerate(written):
        donor = members[number][int(rng.integers(len(members[number])))]
        source[words[unit]] = words[donor]
    for line in (line for page in shape.segments("line") for line in page):
        for at in range(len(line) - 1):
            if slips.random() < errors / 2:
                source[[line[at], line[at + 1]]] = source[[line[at + 1], line[at]]]

    page = shape.page[words[:, 0]]
    letters = np.array(truth, dtype=np.int64)
    name = f"plant {language} errors {errors} on {shape.name}"
    return Plant(
        shape.with_words(name, source),
        tuple(letters[page == number] for number in range(len(shape.pages))),
        knobs,
        balance,
        secret,
    )


def letters_given(counts: np.ndarray, shares: np.ndarray) -> np.ndarray:
    """Per sign a letter: the signs by falling count, each to the letter whose share of the words lacks most."""
    lacking = shares / shares.sum() * counts.sum()
    out = np.zeros(len(counts), dtype=np.int64)
    for sign in np.argsort(-counts, kind="stable"):
        out[sign] = int(np.argmax(lacking))
        lacking[out[sign]] -= counts[sign]
    return out


def neighbours(classes: np.ndarray, stays: np.ndarray, page: np.ndarray) -> tuple[float, float]:
    """The shares of neighbouring units (within a page) of the same class and of the same anchor."""
    inside = page[1:] == page[:-1]
    pairs = max(1, int(inside.sum()))
    same_class = float(((classes[1:] == classes[:-1]) & inside).sum()) / pairs
    return same_class, float(((stays[1:] == stays[:-1]) & inside).sum()) / pairs


def fitted_knobs(writer: anchor.Writer, wanted_class: float, wanted_stay: float, dry) -> anchor.Knobs:
    """The scribe's knobs under which a dry run comes to the wanted shares (the rule of anchor_common.planted)."""
    never, _ = writer.shares(anchor.Knobs(0.0, 0.0, 0.0), dry("never"))
    always, _ = writer.shares(anchor.Knobs(0.0, 0.0, 1.0), dry("always"))
    if wanted_class >= always:
        same, twice = 1.0, min(1.0, (wanted_class - always) / max(1e-9, 1 - always))
    else:
        same, twice = max(0.0, (wanted_class - never) / max(1e-9, always - never)), 0.0

    low, high = 0.0, 1.0
    for step in range(anchor.STAY_STEPS):
        stay = (low + high) / 2
        _, own = writer.shares(anchor.Knobs(stay, twice, same), dry(step))
        low, high = (stay, high) if own < wanted_stay else (low, stay)
    _, at_none = writer.shares(anchor.Knobs(0.0, twice, same), dry("none"))
    return anchor.Knobs(0.0 if at_none >= wanted_stay else (low + high) / 2, twice, same)


def letters_back(found: Read, truth: tuple[np.ndarray, ...]) -> float:
    """Of the held-out units that were read, the share read as the letter the plant wrote there."""
    good = total = 0
    for letters, wrote in zip(found.letters, truth[1::2]):
        total += int((letters >= 0).sum())
        good += int(((letters == wrote) & (letters >= 0)).sum())
    return good / max(1, total)


def entropy(numbers: np.ndarray) -> float:
    counts = np.unique(numbers, return_counts=True)[1].astype(float)
    share = counts / counts.sum()
    return float(-(share * np.log2(share)).sum())


def profile(text: spoj_text.Text, axis: Axis, views: dict[str, edit_digits.View]) -> dict[str, float]:
    """
    What a plant is held against the manuscript by: the entropy (bits) of the word classes (stem, edit), of the edit
    given the stem and of the units the reader sees, and the shares of neighbouring words of a line with the same
    class and with the same anchor.
    """
    word_class = dealt_values.numbered(list(zip(text.stems, text.edits)))
    stem = dealt_values.numbered(list(text.stems))
    places = anchors_of(text, axis.rule)
    inside = text.line[1:] == text.line[:-1]
    pairs = max(1, int(inside.sum()))
    if axis.family == "B":
        units = dealt_values.numbered_rows(grouped_rows(text, axis, views[axis.view])[0])
    else:
        units = places * len(rays.RINGS) + ring_values(text, axis.part)
    return {
        "words": len(text),
        "classes": len(np.unique(word_class)),
        "class_bits": round(entropy(word_class), 3),
        "edit_given_stem_bits": round(entropy(word_class) - entropy(stem), 3),
        "unit_bits": round(entropy(units), 3),
        "same_class": round(float(((word_class[1:] == word_class[:-1]) & inside).sum()) / pairs, 4),
        "same_anchor": round(
            float(((places[1:] == places[:-1]) & (places[1:] != BARE_PARAM) & inside).sum()) / pairs, 4
        ),
    }
