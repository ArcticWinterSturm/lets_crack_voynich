"""
The addition to spoj_common.py: four more readers of "the stem is an anchor on the wheel and the adjustments of the
words say where to go from it". spoj_common.py and spoj_run.py carry the first registration and stay as they are;
what is shared is imported from them.

Family A  THE RUN ON A STEM. The words of a segment are cut into runs of neighbours with the same anchor
          (box.battery.stem_runs; a bare stem is always a run of its own) and a run is ONE letter:
          letter = alphabet[(place of the anchor + shift(symbol)) mod 17]. The anchor is always in it; axis
          `symbol` is what of the run says the shift:
            first      the edit of its first word (prefix, number of `e`, ending: 80 values)
            last       the edit of its last word
            digits_e   the numbers of `e` (0..3) of all its words in order, of the first three of a longer run
            length     the length of the run (4 and more together) and the edit of its first word
          Axis `segment` with one stream: "line", or "page" (a run goes on over the end of a line). Axis `streams`
          = 2: the words of a segment (a line or a paragraph, the phase zero at its start) at even and at odd
          places are two interleaved streams and a run is cut inside a stream (the neighbour of a word is the word
          two on); axis `keys`: the two streams share one key, or each has its own. No word is left out. "A run of
          n words is n - 1 letters" is not built: runs of one word (three quarters of the words) would carry nothing.
Family S  ANCHOR AND GROUP IN TWO STREAMS: family B of spoj_common with k = 2, the group being the words i and
          i + 2 of the segment instead of i and i + 1 (two neighbours inside a stream); view, anchors (`first`: the
          first word's; `sum`: both) and `keys` as above. A word left at the end of a stream carries nothing.
Family Q  WHICH RING AND WHICH QUARTER. Family C of spoj_common, with the quarter of the wheel said by a second
          part of the edit instead of being one for the stretch. Two tables are searched, value -> ring and
          value -> quarter (24 x 24), by turns: with the quarters as numbered every table of rings by a quick
          search, with the best every table of quarters, and both once more; then the full search for the
          FULL_SEARCHES best seen. The score is counted over the classes (place, value, value) as in C.
Family R  family C itself (spoj_common.read_ringed, unchanged), with the corrected plant below.
Family P  family B of spoj_common itself (k neighbouring words a letter), with the PHASE searched: the first group of
          a segment starts at word 0 .. k - 1, one phase for the whole text, the one with the best score per letter
          of the learning pages; every draw of every null searches it the same way. Axis `phases` > 1 does the same
          for S (0 .. 3: the two streams and the pairing inside them). For family A a phase only renames the streams.
Variant   axis `variant`, what the anchor is taken from, any of these joined by `+`:
            own   `ch` and `sh` are signs of an anchor too, each with ONE searched place of its own (a stem that
                  starts `ch` / `sh` and has no tall sign otherwise falls on its last `y`); in Q they have no ray
            noe   `e` is not a sign of an anchor (it is counted in the edit)
            cut   the tall sign that opens the first word of a paragraph is cut off as a setting: stem and edit of
                  that word are those of the rest (`pdaiin` is read as `daiin`)
          Joining the inserted `o` of `-eody` (the axis `merge` of the readers of 5 and 7 Dec) is not an axis here:
          it moves the anchor of 0 % of the words of hand 2 and 0.6 % of hand 3 (anchor_places_run.txt).
Letters   the chains of letters are per page and stream: a stream is read on from segment to segment of its page.
Nulls     `line`, `adjust`, `r2_order` and for Q and R `matched`, as in spoj_common.
Plant     Latin written by the same rule with the manuscript's own words on its shape.
          A: the stock is the runs of the text; a key of the reader's kind is fitted (anchor_common.balanced_key);
          every stream writes its own stretch of the plain text; a letter is written by a run of the stock the key
          reads as it, drawn among those that fit the places left to the stream in the segment and do not stand on
          the anchor of the run before (two such runs would be read as one). A letter no such run can write is
          skipped (counted); after SKIPS skipped in a row any run that fits is taken and the letter it means is
          the truth there (counted as forced).
          S: the stock is the groups; a group that the key reads as the letter, drawn by count.
          Q, R: random tables (R: a table and a quarter) and a key sign -> letter; two corrections against the plant
          of family C of the first run: (1) the signs are given to the letters so that every letter has a sign
          when there are seventeen signs in use (spread_letters; the greedy rule left letters with none, and the
          writer dropped them from the Latin); (2) the scribe's knob "the finger stays" is set on the anchor, the
          thing the reader takes from the stem (it was set on the whole stem N4). No slips.
Merged    what spoj_common merges.
"""

from __future__ import annotations

import functools
import collections
import dataclasses
from dataclasses import dataclass

import numpy as np

import spoj_text
import spoj_common as spoj
import anchor_common as anchor
from box import sources
from box.wheel import rays
from box.battery import stem_runs
from box.battery import edit_digits
from box.battery import many_to_one
from box.battery import additive_key
from box.control import streams
from box.control import dealt_values
from box.plaintext import folded17

SYMBOLS = ("first", "last", "digits_e", "length")
PREFIXES = ("", "o", "qo", "y")
ENDINGS = ("", "y", "dy", "ain", "aiin")
EDITS = len(PREFIXES) * (edit_digits.E_CAP + 1) * len(ENDINGS)
DIGIT_STATES = 4
DIGITS_KEPT = 3
LENGTH_CAP = 4
NULLS = {
    "A": ("line", "adjust", "r2_order"),
    "S": ("line", "adjust", "r2_order"),
    "P": ("line", "adjust", "r2_order"),
    "Q": ("line", "adjust", "r2_order", "matched"),
    "R": ("line", "adjust", "r2_order", "matched"),
}
QUARTER_RULES = ("tall", "first")
FULL_SEARCHES = 4
SWEEPS = 2
SKIPS = 30
STREAM_PLAIN = 7000
OWN_PARAMS = {"ch": spoj.ZERO_PARAM + 1, "sh": spoj.ZERO_PARAM + 2}
VARIANTS = ("own", "noe", "cut", "own+noe+cut")


@dataclass(frozen=True)
class Axis:
    """An axis of the addition (module): which fields a family uses is in its line of __str__."""

    family: str
    rule: str
    symbol: str = ""
    segment: str = ""
    streams: int = 1
    keys: str = "shared"
    view: str = ""
    anchors: str = ""
    part: str = ""
    quarter: str = ""
    phases: int = 1
    variant: str = ""

    def __str__(self) -> str:
        more = (f" phases {self.phases}" if self.phases > 1 else "") + (
            f" variant {self.variant}" if self.variant else ""
        )
        if self.family == "A":
            return f"A {self.symbol} {self.segment} streams {self.streams} keys {self.keys} rule {self.rule}{more}"
        if self.family == "S":
            return f"S {self.view} {self.segment} anchors {self.anchors} keys {self.keys} rule {self.rule}{more}"
        if self.family == "P":
            return f"P {self.view} {self.segment} anchors {self.anchors} rule {self.rule}{more}"
        if self.family == "Q":
            return f"Q ring by {self.part} quarter by {self.quarter} rule {self.rule}{more}"
        return f"R ring by {self.part} rule {self.rule}{more}"

    def has(self, what: str) -> bool:
        return what in self.variant.split("+")

    @property
    def group(self) -> int:
        """The words of a group of families S and P: the k of the view."""
        return int(self.view[1])


@dataclass(frozen=True)
class Units:
    """The units of families A and S in the order page, stream, segment: their words, stream and page."""

    members: list[np.ndarray]
    stream: np.ndarray
    page: np.ndarray


def axes_a() -> list[Axis]:
    """Family A: one stream on every rule, symbol and segment; two streams on two symbols, both phases and keys."""
    one = [
        Axis("A", rule, symbol, segment)
        for rule in stem_runs.RULES
        for symbol in SYMBOLS
        for segment in ("line", "page")
    ]
    two = [
        Axis("A", rule, symbol, segment, 2, keys)
        for rule in stem_runs.RULES
        for symbol in ("first", "digits_e")
        for segment in spoj_text.RESETS
        for keys in ("shared", "own")
    ]
    return one + two


def axes_s() -> list[Axis]:
    out = [
        Axis("S", "tall", segment=segment, streams=2, keys=keys, view=view, anchors=anchors)
        for view in ("k2s4", "k2s6")
        for segment in spoj_text.RESETS
        for anchors in ("first", "sum")
        for keys in ("shared", "own")
    ]
    return out + [
        Axis("S", rule, segment="line", streams=2, view="k2s4", anchors="first") for rule in ("first", "last")
    ]


def axes_q() -> list[Axis]:
    """Family Q under the rules whose signs can carry a language in both hands (ring_entropy_quarter_run.txt)."""
    parts = list(spoj.RING_VALUES)
    return [
        Axis("Q", rule, part=part, quarter=quarter)
        for rule in QUARTER_RULES
        for part in parts
        for quarter in parts
        if part != quarter
    ]


def axes_r() -> list[Axis]:
    return [Axis("R", rule, part=part) for part in spoj.RING_VALUES for rule in stem_runs.RULES]


def axes_varied() -> list[Axis]:
    """
    The second batch: the variants of the anchor on a few axes of every family, and the searched phase with the
    anchor as it was and with all three variants. R takes only `cut` (its reader is that of the first run); Q does
    not take all three at once (its signs then stay under the letters of Latin, ring_entropy_quarter_run.txt).
    """
    stream = {"segment": "line", "streams": 2, "view": "k2s4", "anchors": "first"}
    base = [
        Axis("A", "tall", "first", "line"),
        Axis("A", "tall", "digits_e", "line"),
        Axis("A", "first", "first", "line"),
        Axis("A", "tall", "first", "line", 2),
        Axis("S", "tall", **stream),
        Axis("Q", "tall", part="prefix", quarter="e"),
    ]
    out = [
        dataclasses.replace(axis, variant=variant)
        for variant in VARIANTS
        for axis in base
        if not (axis.family == "Q" and variant == VARIANTS[-1])
    ]
    out.append(Axis("R", "tall", part="e", variant="cut"))
    phased = [
        Axis("P", "tall", segment="line", view="k2s4", anchors="first", phases=2),
        Axis("P", "tall", segment="line", view="k2s4", anchors="sum", phases=2),
        Axis("P", "tall", segment="line", view="k3e", anchors="first", phases=3),
        Axis("S", "tall", phases=4, **stream),
    ]
    return out + [dataclasses.replace(axis, variant=variant) for variant in ("", VARIANTS[-1]) for axis in phased]


def all_axes() -> list[Axis]:
    return axes_a() + axes_s() + axes_q() + axes_r() + axes_varied()


def anchor_ids(text: spoj_text.Text, axis: Axis) -> np.ndarray:
    """
    Per word the parameter of its anchor: a place of the row, BARE_PARAM, or under the variant `own` CH_PARAM /
    SH_PARAM (module, Variant). With no variant of the rule it is spoj_common.anchors_of.
    """
    own, noe = axis.has("own"), axis.has("noe")
    if not own and not noe:
        return spoj.anchors_of(text, axis.rule)

    table = {stem: varied_anchor(stem, axis.rule, own, noe) for stem in set(text.stems)}
    return np.array([table[stem] for stem in text.stems], dtype=np.int64)


def varied_anchor(stem: tuple[str, ...], rule: str, own: bool, noe: bool) -> int:
    """The anchor of a stem by a rule of box.battery.stem_runs over the signs the variant counts (module, Variant)."""
    places = stem_runs.row_places()
    signs = [unit for unit in stem if (unit in places and not (noe and unit == "e")) or (own and unit in OWN_PARAMS)]
    if not signs:
        return spoj.BARE_PARAM

    tall = [unit for unit in signs if unit in edit_digits.TALL]
    sign = signs[-1] if rule == "last" else tall[0] if rule == "tall" and tall else signs[0]
    return OWN_PARAMS[sign] if sign in OWN_PARAMS else places[sign]


def ray_places(text: spoj_text.Text, axis: Axis) -> np.ndarray:
    """Families Q and R: the place of the ray of every word, BARE_PARAM where its anchor has none."""
    return np.minimum(anchor_ids(text, axis), spoj.BARE_PARAM)


@functools.cache
def units_by_written() -> dict[str, tuple[str, ...]]:
    """The units (first reading) of every written word of the pages of spoj_text.UNITS."""
    out: dict[str, tuple[str, ...]] = {}
    for name in sorted({name for names in spoj_text.UNITS.values() for name in names}):
        for lines in sources.page(name)[0].paragraphs:
            for words in lines:
                for word in words:
                    if word.readings()[0]:
                        out.setdefault(word.written, tuple(word.readings()[0]))
    return out


def varied(text: spoj_text.Text, variant: str) -> spoj_text.Text:
    """The text under the variant `cut` (module, Variant): the other variants change the anchor, not the text."""
    if "cut" not in variant.split("+"):
        return text

    stems, edits = list(text.stems), list(text.edits)
    opens = np.flatnonzero(np.diff(text.paragraph, prepend=-1))
    for at in opens:
        units = units_by_written()[text.written[at]]
        if len(units) > 1 and units[0] in edit_digits.TALL:
            stems[at], edits[at] = edit_digits.stem(units[1:]), edit_digits.edit(units[1:])
    return dataclasses.replace(text, stems=tuple(stems), edits=tuple(edits))


def reach_of(axis: Axis, size: int) -> spoj.Reach:
    """The reach of the parameters of a row: spoj_common's, with two more searched places under the variant `own`."""
    if not axis.has("own"):
        return spoj.reach_of(size)

    fixed = np.concatenate([np.arange(spoj.PLACES), [-1, 0, -1, -1], np.full(size, -1)]).astype(np.int64)
    return spoj.Reach(np.full(len(fixed), additive_key.FREE, dtype=np.int64), fixed)


def segments_of(text: spoj_text.Text, segment: str) -> list[list[np.ndarray]]:
    """Per page its segments: lines, paragraphs, or the page as one."""
    if segment == "page":
        return [[np.flatnonzero(text.page == number)] for number in range(len(text.pages))]
    return text.segments(segment)


def units_of(text: spoj_text.Text, axis: Axis, phase: int = 0) -> Units:
    """
    The units of families A, S and P (module): runs on one anchor, or groups, inside the streams of the segments;
    the first `phase` words of every segment are left out.
    """
    ids = anchor_ids(text, axis)
    places = np.where(ids == spoj.BARE_PARAM, stem_runs.BARE, ids)
    members, stream, page = [], [], []
    for number, segments in enumerate(segments_of(text, axis.segment)):
        for one in range(axis.streams):
            for segment in segments:
                mine = segment[phase:][one :: axis.streams]
                if axis.family == "A":
                    found = [mine[start:end] for start, end in stem_runs.runs(places[mine].tolist())]
                else:
                    found = list(mine[: len(mine) // axis.group * axis.group].reshape(-1, axis.group))
                members += found
                stream += [one] * len(found)
                page += [number] * len(found)
    return Units(members, np.array(stream, dtype=np.int64), np.array(page, dtype=np.int64))


def edit_numbers(text: spoj_text.Text) -> np.ndarray:
    """Per word the number 0 .. EDITS - 1 of its edit."""
    return np.array(
        [
            (PREFIXES.index(edit.prefix) * (edit_digits.E_CAP + 1) + edit.e) * len(ENDINGS) + ENDINGS.index(edit.ending)
            for edit in text.edits
        ],
        dtype=np.int64,
    )


def symbol_size(axis: Axis, views: dict[str, edit_digits.View]) -> int:
    if axis.family in ("S", "P"):
        return views[axis.view].size
    if axis.symbol in ("first", "last"):
        return EDITS
    if axis.symbol == "length":
        return EDITS * LENGTH_CAP
    return sum(DIGIT_STATES**length for length in range(1, DIGITS_KEPT + 1))


def unit_symbols(text: spoj_text.Text, axis: Axis, views: dict[str, edit_digits.View], units: Units) -> np.ndarray:
    """Per unit the number of its symbol (module: axis `symbol` of A, the two digits of the view of S)."""
    if axis.family in ("S", "P"):
        view = views[axis.view]
        words = np.array(units.members, dtype=np.int64).reshape(-1, view.k)
        return view.digits(text.edits)[words] @ (view.states ** np.arange(view.k - 1, -1, -1))

    edits = edit_numbers(text)
    if axis.symbol == "first":
        return np.array([edits[run[0]] for run in units.members], dtype=np.int64)
    if axis.symbol == "last":
        return np.array([edits[run[-1]] for run in units.members], dtype=np.int64)
    if axis.symbol == "length":
        return np.array([(min(len(run), LENGTH_CAP) - 1) * EDITS + edits[run[0]] for run in units.members])

    digits = np.array([edit.e for edit in text.edits], dtype=np.int64)
    out = np.zeros(len(units.members), dtype=np.int64)
    for at, run in enumerate(units.members):
        kept = digits[run[:DIGITS_KEPT]]
        offset = sum(DIGIT_STATES**length for length in range(1, len(kept)))
        out[at] = offset + int(kept @ (DIGIT_STATES ** np.arange(len(kept) - 1, -1, -1)))
    return out


def unit_rows(
    text: spoj_text.Text,
    axis: Axis,
    views: dict[str, edit_digits.View],
    order: np.ndarray | None = None,
    phase: int = 0,
) -> tuple[np.ndarray, Units]:
    """
    Per unit its row of parameters: the given place (of the run's anchor; of the first word's anchor; or the sum
    mod 17 of the places of all words of the group), per word counted in it the searched place of its anchor
    (BARE_PARAM, or under `own` CH_PARAM / SH_PARAM) or ZERO_PARAM, and the symbol. `order` is the place every place
    of the row is taken for (the null r2_order).
    """
    units = units_of(text, axis, phase)
    counted = axis.group if axis.family in ("S", "P") and axis.anchors == "sum" else 1
    words = np.array([unit[:counted] for unit in units.members], dtype=np.int64).reshape(-1, counted)
    ids = anchor_ids(text, axis)[words]
    searched = ids >= spoj.PLACES
    given = np.arange(spoj.PLACES) if order is None else np.asarray(order, dtype=np.int64)
    given = np.concatenate([given, np.zeros(1 + max(OWN_PARAMS.values()) - spoj.PLACES, dtype=np.int64)])
    total = np.where(searched, 0, given[ids]).sum(1) % spoj.PLACES
    first_symbol = 1 + max(OWN_PARAMS.values()) if axis.has("own") else spoj.FIRST_SYMBOL
    symbols = unit_symbols(text, axis, views, units)
    return np.column_stack([total, np.where(searched, ids, spoj.ZERO_PARAM), first_symbol + symbols]), units


def read_units(
    text: spoj_text.Text,
    axis: Axis,
    views: dict[str, edit_digits.View],
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None = None,
) -> spoj.Read:
    """
    Families A, S and P: the key (or a key per stream) searched on the units of the learning pages, the units of the
    held-out pages read with it; the chains are per page and stream. With `phases` > 1 every phase is searched and
    the one with the best score per letter of the learning pages is taken (module, Family P).
    """
    found = [read_units_at(text, axis, views, model, rng, order, phase) for phase in range(axis.phases)]
    return max(found, key=lambda one: one.learned)


def read_units_at(
    text: spoj_text.Text,
    axis: Axis,
    views: dict[str, edit_digits.View],
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None,
    phase: int,
) -> spoj.Read:
    """read_units at one phase."""
    rows, units = unit_rows(text, axis, views, order, phase)
    reach = reach_of(axis, symbol_size(axis, views))
    learned = units.page % 2 == 0
    groups = [units.stream == one for one in range(axis.streams)] if axis.keys == "own" else [np.ones(len(rows), bool)]
    read = np.full(len(rows), -1, dtype=np.int64)
    score = letters = 0.0
    keys = []
    for group in groups:
        chains = [
            rows[group & (units.page == number) & (units.stream == one)]
            for number in range(0, len(text.pages), 2)
            for one in range(axis.streams)
        ]
        found = additive_key.search(
            additive_key.Stream(chains, reach.spans, reach.fixed), model, anchor.BUDGET, rng, anchor.STAGES
        )
        seen = np.zeros(len(reach.fixed), dtype=bool)
        seen[np.unique(rows[group & learned])] = True
        read[group] = found.key.letters(np.where(seen[rows[group]], rows[group], -1))
        score += found.score
        letters += found.letters
        keys.append({"theta": found.key.theta.tolist(), "sigma": found.key.sigma.tolist()})

    sections = [
        read[(units.page == number) & (units.stream == one)]
        for number in range(1, len(text.pages), 2)
        for one in range(axis.streams)
    ]
    covered = sum(len(unit) for unit in units.members)
    return spoj.read_of(
        sections,
        1 - covered / max(1, len(text)),
        score / max(1.0, letters),
        int(letters),
        model,
        {"keys": keys, "phase": phase},
    )


def quartered_symbols(
    signs: np.ndarray,
    places: np.ndarray,
    rings: np.ndarray,
    quarters: np.ndarray,
    ring_table: tuple,
    quarter_table: tuple,
) -> np.ndarray:
    return signs[np.array(quarter_table)[quarters], places, np.array(ring_table)[rings]]


def read_quartered(
    text: spoj_text.Text,
    axis: Axis,
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None = None,
    rings: rays.Rings | None = None,
) -> spoj.Read:
    """Family Q: the two tables and the key searched on the learning pages (module), the held-out pages read."""
    places = ray_places(text, axis)
    if order is not None:
        places = np.append(np.asarray(order, dtype=np.int64), spoj.BARE_PARAM)[places]
    ring_values = spoj.ring_values(text, axis.part)
    quarter_values = spoj.ring_values(text, axis.quarter)
    signs, names = spoj.sign_table(rings)
    learned = text.learning()
    pages = range(0, len(text.pages), 2)
    seen_tables: dict[tuple, float] = {}

    def searched(ring_table: tuple, quarter_table: tuple, budget: many_to_one.Budget) -> tuple:
        symbols = quartered_symbols(signs, places, ring_values, quarter_values, ring_table, quarter_table)
        stream = many_to_one.Stream([symbols[text.page == number] for number in pages], len(names))
        found = many_to_one.search(stream, model, budget, rng)
        counts = np.bincount(symbols[learned], minlength=len(names)).astype(float)
        return found.score - float(many_to_one.xlog(counts).sum()), found, symbols

    def quick(ring_table: tuple, quarter_table: tuple) -> float:
        if (ring_table, quarter_table) not in seen_tables:
            seen_tables[ring_table, quarter_table] = searched(ring_table, quarter_table, spoj.QUICK_BUDGET)[0]
        return seen_tables[ring_table, quarter_table]

    ring_table, quarter_table = spoj.TABLES[0], spoj.TABLES[0]
    for _ in range(SWEEPS):
        ring_table = max(spoj.TABLES, key=lambda table: quick(table, quarter_table))
        quarter_table = max(spoj.TABLES, key=lambda table: quick(ring_table, table))

    best = sorted(seen_tables, key=lambda tables: -seen_tables[tables])[:FULL_SEARCHES]
    full = [(*searched(*tables, spoj.RING_BUDGET), tables) for tables in best]
    _, found, symbols, (ring_table, quarter_table) = max(full, key=lambda one: one[0])
    seen = np.bincount(symbols[learned], minlength=len(names)) > 0
    read = np.where(seen[symbols], found.key[symbols], -1)
    sections = [read[text.page == number] for number in range(1, len(text.pages), 2)]
    return spoj.read_of(
        sections,
        0.0,
        found.per_letter,
        found.letters,
        model,
        {
            "ring": table_in_words(axis.part, ring_table, list(rays.RINGS)),
            "quarter": table_in_words(axis.quarter, quarter_table, [1, 2, 3, 4]),
            "key": {names[sign]: int(found.key[sign]) for sign in np.flatnonzero(seen)},
        },
    )


def table_in_words(part: str, table: tuple, targets: list[int]) -> dict[str, int]:
    return {str(value): targets[table[at]] for at, value in enumerate(spoj.RING_VALUES[part])}


def ring_axis(axis: Axis) -> spoj.Axis:
    return spoj.Axis("C", axis.rule, part=axis.part)


def read(
    text: spoj_text.Text,
    axis: Axis,
    views: dict[str, edit_digits.View],
    model: folded17.Model,
    rng: np.random.Generator,
    order: np.ndarray | None = None,
    rings: rays.Rings | None = None,
) -> spoj.Read:
    if axis.family in ("A", "S", "P"):
        return read_units(text, axis, views, model, rng, order)
    if axis.family == "Q":
        return read_quartered(text, axis, model, rng, order, rings)
    return spoj.read_ringed(text, ring_axis(axis), model, rng, order, rings)


def null_read(
    text: spoj_text.Text,
    axis: Axis,
    kind: str,
    views: dict[str, edit_digits.View],
    model: folded17.Model,
    drawn: np.random.Generator,
    search: np.random.Generator,
) -> spoj.Read:
    """One draw of a null read (spoj_common, Nulls)."""
    if kind == "r2_order":
        return read(text, axis, views, model, search, order=drawn.permutation(spoj.PLACES))
    if kind == "matched":
        return read(text, axis, views, model, search, rings=spoj.dealt_wheel(drawn))
    return read(spoj.null_text(text, kind, drawn), axis, views, model, search)


def planted(
    shape: spoj_text.Text, axis: Axis, views: dict[str, edit_digits.View], language: str, seed: int
) -> spoj.Plant:
    """
    A text of a language written by the rule of the axis on a manuscript text (module, Plant). Its truth is ONE
    array: the letter of every unit of units_of (A, S) or of every word (Q, R), in the order of the text.
    """
    rng = streams.np_rng(spoj.SEED, "plant more", shape.name, str(axis), language, seed)
    model = folded17.trained(language, folded17.held_out_text(language))
    shares = np.exp2(model.uni)
    if axis.family in ("A", "S", "P"):
        return planted_units(shape, axis, views, language, seed, shares, rng)
    return planted_signs(shape, axis, language, seed, shares, rng)


def planted_units(
    shape: spoj_text.Text,
    axis: Axis,
    views: dict[str, edit_digits.View],
    language: str,
    seed: int,
    shares: np.ndarray,
    rng: np.random.Generator,
) -> spoj.Plant:
    """Families A and S: units of the stock laid on the places of every stream of every segment (module, Plant)."""
    rows, units = unit_rows(shape, axis, views)
    classes, of_unit, counts = np.unique(rows, axis=0, return_inverse=True, return_counts=True)
    key, balance = anchor.balanced_key(
        classes, counts.astype(float), reach_of(axis, symbol_size(axis, views)), shares, rng
    )
    letter = key.letters(classes)[of_unit.reshape(-1)]
    ids = anchor_ids(shape, axis)[[unit[0] for unit in units.members]]
    place = np.where(ids == spoj.BARE_PARAM, -1, ids)
    length = np.array([len(unit) for unit in units.members])
    stock = {int(one): np.flatnonzero(letter == one) for one in np.unique(letter)}
    plains = []
    for one in range(axis.streams):
        plain = anchor.plain_stock(
            language, max(len(rows), anchor.DRY_WORDS), 500 + (seed * 1511 + one * STREAM_PLAIN) % 6000
        )
        plains.append(iter(plain[np.isin(plain, list(stock))]))

    source = np.arange(len(shape))
    truth: list[int] = []
    skipped = forced = 0
    for segments in segments_of(shape, axis.segment):
        for one in range(axis.streams):
            for segment in segments:
                mine = segment[one :: axis.streams]
                room = len(mine) if axis.family == "A" else len(mine) // axis.group * axis.group
                at, before, missed = 0, -2, 0
                while at < room:
                    wanted = int(next(plains[one]))
                    fits = fitting(stock[wanted], length, place, room - at, before if axis.family == "A" else -2)
                    if not len(fits) and missed < SKIPS:
                        skipped += 1
                        missed += 1
                        continue
                    if not len(fits):
                        fits = fitting(
                            np.arange(len(rows)), length, place, room - at, before if axis.family == "A" else -2
                        )
                        forced += 1

                    unit = int(fits[rng.integers(len(fits))])
                    source[mine[at : at + length[unit]]] = units.members[unit]
                    truth.append(int(letter[unit]))
                    at += int(length[unit])
                    before, missed = int(place[unit]), 0

    return spoj.Plant(
        shape.with_words(f"plant {language} errors 0.0 on {shape.name}", source),
        (np.array(truth, dtype=np.int64),),
        anchor.Knobs(0.0, 0.0, 0.0),
        balance,
        {"skipped": skipped, "forced": forced, "theta": key.theta.tolist(), "sigma": key.sigma.tolist()},
    )


def fitting(among: np.ndarray, length: np.ndarray, place: np.ndarray, room: int, before: int) -> np.ndarray:
    """The units among those given that fit the room and do not stand on the anchor `before` (a bare one never does)."""
    return among[(length[among] <= room) & ((place[among] != before) | (place[among] < 0))]


def spread_letters(counts: np.ndarray, shares: np.ndarray) -> np.ndarray:
    """
    Per sign a letter: the signs in use by falling count; the first seventeen go one to each letter by falling share,
    the rest each to the letter whose share of the words lacks most. A sign not in use goes to letter 0.
    """
    lacking = shares / shares.sum() * counts.sum()
    out = np.zeros(len(counts), dtype=np.int64)
    by_count = [int(sign) for sign in np.argsort(-counts, kind="stable") if counts[sign] > 0]
    by_share = np.argsort(-shares, kind="stable")
    for rank, sign in enumerate(by_count):
        out[sign] = int(by_share[rank]) if rank < len(shares) else int(np.argmax(lacking))
        lacking[out[sign]] -= counts[sign]
    return out


def planted_signs(
    shape: spoj_text.Text, axis: Axis, language: str, seed: int, shares: np.ndarray, rng: np.random.Generator
) -> spoj.Plant:
    """Families Q and R: words of the stock whose sign carries the letter (module, Plant)."""
    signs, names = spoj.sign_table()
    ring_table = spoj.TABLES[int(rng.integers(len(spoj.TABLES)))]
    places = ray_places(shape, axis)
    ring_values = spoj.ring_values(shape, axis.part)
    if axis.family == "Q":
        quarter_table = spoj.TABLES[int(rng.integers(len(spoj.TABLES)))]
        quarter_values = spoj.ring_values(shape, axis.quarter)
        symbols = quartered_symbols(signs, places, ring_values, quarter_values, ring_table, quarter_table)
        secret = {
            "ring": table_in_words(axis.part, ring_table, list(rays.RINGS)),
            "quarter": table_in_words(axis.quarter, quarter_table, [1, 2, 3, 4]),
        }
    else:
        quarter = int(rng.integers(rays.QUARTERS))
        symbols = signs[quarter, places, np.array(ring_table)[ring_values]]
        secret = {"ring": table_in_words(axis.part, ring_table, list(rays.RINGS)), "quarter": quarter}

    labels = dealt_values.numbered(list(zip(shape.stems, shape.edits)))
    _, first, of_unit, counts = np.unique(labels, return_index=True, return_inverse=True, return_counts=True)
    sign_counts = np.bincount(symbols, minlength=len(names)).astype(float)
    of_sign = spread_letters(sign_counts, shares)
    letter_of = of_sign[symbols[first]]
    target = shares / shares.sum() * len(shape)
    balance = float(np.abs(np.bincount(of_sign, weights=sign_counts, minlength=len(shares)) - target).sum()) / len(
        shape
    )
    secret["letters_with_a_sign"] = len(np.unique(of_sign[sign_counts > 0]))
    weights = counts.astype(float)
    plain = anchor.plain_stock(language, max(len(shape), anchor.DRY_WORDS), 500 + (seed * 1511) % 6000)
    writer = anchor.Writer([(int(places[at]), number) for number, at in enumerate(first)], weights, letter_of, plain)

    def dry(*parts: object) -> np.random.Generator:
        return streams.np_rng(spoj.SEED, "plant more dry", shape.name, str(axis), language, seed, *parts)

    knobs = spoj.fitted_knobs(writer, *spoj.neighbours(of_unit, writer.stem_of[of_unit], shape.page), dry)
    written, truth = writer.write(knobs, len(shape), rng)
    members = collections.defaultdict(list)
    for word, number in enumerate(of_unit):
        members[int(number)].append(word)
    source = np.array([members[number][int(rng.integers(len(members[number])))] for number in written])
    return spoj.Plant(
        shape.with_words(f"plant {language} errors 0.0 on {shape.name}", source),
        (np.array(truth, dtype=np.int64),),
        knobs,
        balance,
        secret,
    )


def letters_back(found: spoj.Read, plant: spoj.Plant, axis: Axis, views: dict[str, edit_digits.View]) -> float:
    """Of the held-out units that were read, the share read as the letter the plant wrote there."""
    held = (units_of(plant.text, axis).page if axis.family in ("A", "S", "P") else plant.text.page) % 2 == 1
    wrote = plant.truth[0][held]
    read = np.concatenate(found.letters) if found.letters else np.zeros(0, dtype=np.int64)
    if len(read) != len(wrote):
        raise ValueError(f"{len(read)} units read, {len(wrote)} written: the plant is not cut as it was written")
    return float(((read == wrote) & (read >= 0)).sum()) / max(1, int((read >= 0).sum()))


def sign_bits(text: spoj_text.Text, axis: Axis) -> tuple[float, float]:
    """Family Q: the entropy of the classes (place, value, value) and the highest entropy of the signs over all tables."""
    signs, _ = spoj.sign_table()
    places = ray_places(text, axis)
    ring_values, quarter_values = spoj.ring_values(text, axis.part), spoj.ring_values(text, axis.quarter)
    classes = (places * len(rays.RINGS) + ring_values) * rays.QUARTERS + quarter_values
    highest = max(
        spoj.entropy(quartered_symbols(signs, places, ring_values, quarter_values, ring_table, quarter_table))
        for ring_table in spoj.TABLES
        for quarter_table in spoj.TABLES
    )
    return spoj.entropy(classes), highest


def profile(text: spoj_text.Text, axis: Axis, views: dict[str, edit_digits.View]) -> dict[str, float]:
    """
    What a plant is held against the manuscript by: entropies (bits) of the word classes, of the edit given the stem
    and of the units the reader sees, the shares of neighbouring words of a line with the same class and the same
    anchor, the same for words two apart, and for family A the share of words in runs of one word.
    """
    word_class = dealt_values.numbered(list(zip(text.stems, text.edits)))
    stem = dealt_values.numbered(list(text.stems))
    places = anchor_ids(text, axis)
    out = {
        "words": len(text),
        "classes": len(np.unique(word_class)),
        "class_bits": round(spoj.entropy(word_class), 3),
        "edit_given_stem_bits": round(spoj.entropy(word_class) - spoj.entropy(stem), 3),
    }
    for lag, name in ((1, ""), (2, "_two_apart")):
        inside = text.line[lag:] == text.line[:-lag]
        pairs = max(1, int(inside.sum()))
        same = (places[lag:] == places[:-lag]) & (places[lag:] != spoj.BARE_PARAM) & inside
        out[f"same_class{name}"] = round(float(((word_class[lag:] == word_class[:-lag]) & inside).sum()) / pairs, 4)
        out[f"same_anchor{name}"] = round(float(same.sum()) / pairs, 4)
    if axis.family in ("A", "S", "P"):
        rows, units = unit_rows(text, axis, views)
        out["unit_bits"] = round(spoj.entropy(dealt_values.numbered_rows(rows)), 3)
        out["units"] = len(rows)
        out["words_alone"] = round(sum(len(unit) == 1 for unit in units.members) / max(1, len(text)), 4)
    else:
        values = spoj.ring_values(text, axis.part) * rays.QUARTERS
        if axis.family == "Q":
            values = values + spoj.ring_values(text, axis.quarter)
        out["unit_bits"] = round(spoj.entropy(places * 16 + values), 3)
    return out
