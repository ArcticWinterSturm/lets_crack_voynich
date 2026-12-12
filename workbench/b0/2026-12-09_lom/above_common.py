"""
The start of a word as the state after the word before, said with places on the wheel of two discs
(box.wheel.two_discs): the pointer stands on the item of the inner disc (rings 3 and 4) whose end was just written,
and the item of ring 1 that lies above it at the turn of the stretch starts the next word. A description with nulls:
no reader, no registration, no verdict on reading. Shared by above_run.py and the tests.

The hypothesis is the builder's of the composed procedure (the `> ??` at the end of
data/results/2026-12-08_two_beats_two_pointers/README.md); it is not a thesis of RemoteFox.

Above     at a turn of the inner disc (two_discs, Turn; dial "drawn") a point of an inner item lies at its drawn
          angle plus the degrees of the turn; the items of ring 1 above it are those whose arc comes within
          `tolerance` of a place of the row (360 / 68 degrees) of that point. Axis `form`, the point of the inner
          item: its "start", its "middle", its "end". The hypothesis's own form is "end" (the pointer stands where
          the copying stopped); the other two are axes.
End       of a word: the longest run of its last signs that is a tail of an item of ring 3 or 4, cut at a sign of
          the item, with every `o` of the tail kept or left out (two_beats.tails; `-edy` = `oteeody` less its `o`).
          The key of the end is that run; its items are all the items with that tail. No such run: no end.
Start     of a word: the longest run of its first signs that is a head of an item of ring 1 (its stem); its
          items are all the items with that head. Ring 1 has no item that begins with `ch`, `e` or `t`: such a
          word has no start.
Seam      two neighbouring words of a line where word i - 1 has an end and word i a start. It is KEPT at a turn
          when an item of the start lies above an item of the end. `yq`: the end's last sign is `y` and the word
          begins with `q` (the pair the hypothesis was built on); `rest`: every other seam.
Measure   (a) hand     one turn for the whole text, learned on the learning pages (the 1st, 3rd, .. page; of the
                       tutorial f57r and f88v), the share of kept seams reported on the held-out pages
          (b) stretch  every paragraph at the turn that keeps most of its seams; the share over the text
          (c) rest     (a) and (b) with the turn found on all seams and the share counted on `rest` only; and
              bound    the turn found on `yq` ALONE (every turn that keeps most of them, at least one), the share
                       of `rest` kept at those turns (their mean), over the mean of all 68 turns of the same
                       wheel: what the other ends do at the turn that lays the `y` under the `q`. Per hand (turns
                       from the learning pages, share on the held-out) and per paragraph.
          (d) seam     the excess of the book's table last unit -> first unit over the mean of shuffled lines
                       (the sum of the positive excess counts) and the share of it that lies on kept seams at the
                       turn of (a), next to the share of all neighbours that are kept seams
Nulls     the same code and the same search of the turn on, DRAWS draws each:
            matched, slip, inner matched, inner slip   the wheels of beat_common.wheel (two_discs.Discs.dealt;
                       `inner`: ring 1 as drawn, the inner disc dealt)
            order      the inner words of every line in a new order, the edges where they are
            table      the book's seams as they are, the keys of the ends dealt among each other: every end is
                       given the items of another end (whether some table fits whatever lies under what)
Merged    nothing; a word and a piece compare as the EVA they spell, in the signs of the wheel (joints.signs_of).
          Axis `merged` (the addendum, above_more.py): a word that begins with `ch` and so has no start takes the
          start of the same word with `sh` for its `ch` (`che-` = `sher`, `cho-` = `sh`, `sher`, `shkeal`).
"""

from __future__ import annotations

import functools
import collections
import dataclasses
from dataclasses import dataclass
from collections.abc import Callable

import numpy as np

import pair_common as pair
import seam_common as seam
import beat_common as beat
import unit_common as unit
from box import sources
from box.wheel import two_discs
from box.wheel import two_beats
from analysis.kolo import joints
from box.control import streams

SEED = 20261209
DRAWS = 20
PLACES = two_discs.PLACES
PLACE_DEGREES = 360.0 / PLACES
TOLERANCE = 0.5
FORMS = ("start", "middle", "end")
OWN_FORM = "end"
WHEEL_NULLS = ("matched", "slip", "inner matched", "inner slip")
TEXT_NULLS = ("order", "table")
NULLS = (*WHEEL_NULLS, *TEXT_NULLS)
CLEAN = {"raw": "", "clean": "ljoint nofirst"}
TUTORIAL = "f57r+f88v>f66r"
STRETCHES = ("hand 2", "hand 3", TUTORIAL, "book hand 1", "book hand 2", "book hand 3")
UNDER_QOKAR = (63, 64, 65)
MEASURES = ("hand", "stretch", "hand rest", "stretch rest", "bound hand", "bound stretch", "seam")
SEAM_SHARES = ("excess on kept", "neighbours kept")
NO_KEY = -1
Signs = tuple[str, ...]


@functools.cache
def manuscript(stretch: str, clean: str = "raw") -> pair.Text:
    """
    A stretch as unit_common.manuscript reads it (its axis `clean`); the pages of a whole hand are entered in its
    table of units under the stretch's name.

    Raises:
        ValueError: An unknown stretch.
    """
    if stretch not in STRETCHES:
        raise ValueError(f"unknown stretch {stretch!r}: one of {', '.join(STRETCHES)}")
    if stretch.startswith("book hand "):
        unit.UNITS.setdefault(stretch, tuple(page.name for page in sources.pages(hands=stretch[-1])))
    return unit.manuscript(stretch, None, CLEAN[clean])


def source_line(stretch: str) -> str:
    return sources.banner(sources.pages(only=frozenset(manuscript(stretch).pages)))


def inner_items(discs: two_discs.Discs) -> list[tuple[int, int, Signs]]:
    """The items of the inner disc in one list: (ring, the place of the item on its ring, its signs)."""
    return [(ring, at, signs) for ring in two_discs.INNER_RINGS for at, signs in enumerate(discs.items(ring))]


def turn_degrees(discs: two_discs.Discs, turn: int) -> float:
    """By how many degrees the inner disc is turned when its dial lies on the place `turn` (two_discs, Turn)."""
    return float((discs.place_angles[turn] - discs.dial_angle(two_beats.DIAL)) % 360)


def arcs(discs: two_discs.Discs, rings: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """The drawn start and the width in degrees of every item of the rings, in the order of the rings."""
    spans = [span for ring in rings for span in discs.atoms[ring]]
    starts = np.array([span[0].start for span in spans])
    return starts, (np.array([span[-1].end for span in spans]) - starts) % 360


def above(discs: two_discs.Discs, tolerance: float = TOLERANCE) -> np.ndarray:
    """[turn][form][inner item][item of ring 1] whether the item of ring 1 lies above that point of the inner item (module, Above)."""
    inner_starts, inner_widths = arcs(discs, two_discs.INNER_RINGS)
    outer_starts, outer_widths = arcs(discs, (two_discs.OUTER_RING,))
    share = np.array([0.0, 0.5, 1.0])
    drawn = inner_starts[None, :] + share[:, None] * inner_widths[None, :]
    turned = np.array([turn_degrees(discs, turn) for turn in range(PLACES)])
    points = (drawn[None, :, :] + turned[:, None, None]) % 360
    slack = tolerance * PLACE_DEGREES
    into = (points[..., None] - outer_starts + slack) % 360
    return into <= outer_widths + 2 * slack


def tails_of(discs: two_discs.Discs) -> dict[str, frozenset[int]]:
    """Every tail of an inner item, its `o` kept or left out, with the inner items that have it (module, End)."""
    found: dict[str, set[int]] = collections.defaultdict(set)
    for at, (_, _, signs) in enumerate(inner_items(discs)):
        for skip in (False, True):
            for tail in two_beats.tails(signs, skip):
                found[tail].add(at)
    return {tail: frozenset(items) for tail, items in found.items()}


def heads_of(discs: two_discs.Discs) -> dict[str, frozenset[int]]:
    """Every head of an item of ring 1 with the items that have it (module, Start)."""
    found: dict[str, set[int]] = collections.defaultdict(set)
    for at, signs in enumerate(discs.items(two_discs.OUTER_RING)):
        for length in range(1, len(signs) + 1):
            found["".join(signs[:length])].add(at)
    return {head: frozenset(items) for head, items in found.items()}


def word_signs(units: Signs) -> Signs:
    return joints.signs_of("".join(units))


def end_key(signs: Signs, tails: dict[str, frozenset[int]]) -> str:
    """The key of the end of a word (module, End); "" for none."""
    return next((run for at in range(len(signs)) if (run := "".join(signs[at:])) in tails), "")


def start_key(signs: Signs, heads: dict[str, frozenset[int]]) -> str:
    """The key of the start of a word (module, Start); "" for none."""
    return next((run for at in range(len(signs), 0, -1) if (run := "".join(signs[:at])) in heads), "")


@dataclass(frozen=True)
class Keys:
    """The keys of ends and starts that a text has, in a fixed order."""

    ends: tuple[str, ...]
    starts: tuple[str, ...]


@dataclass(frozen=True)
class Seams:
    """
    The neighbours of a text inside its lines (module, Seam): per neighbour the place of its second word, the key
    of the end of the first and of the start of the second (NO_KEY for none), whether it is `yq`, whether its page
    is held out, and its paragraph.
    """

    second: np.ndarray
    end: np.ndarray
    start: np.ndarray
    yq: np.ndarray
    held: np.ndarray
    paragraph: np.ndarray

    @property
    def keyed(self) -> np.ndarray:
        return (self.end != NO_KEY) & (self.start != NO_KEY)


def word_keys(text: pair.Text, discs: two_discs.Discs, merged: bool = False) -> tuple[list[str], list[str]]:
    """
    Per word of a text the key of its end and of its start on the drawn stock of items ("" for none); with
    `merged` a word on `ch` is given the start of the word on `sh` (module, Merged).
    """
    tails, heads = tails_of(discs), heads_of(discs)
    signs = [word_signs(units) for units in text.units]
    starts = [start_key(word, heads) for word in signs]
    if merged:
        starts = [
            start_key(("sh", *word[1:]), heads) if not key and word[0] == "ch" else key
            for word, key in zip(signs, starts)
        ]
    return [end_key(word, tails) for word in signs], starts


@dataclass(frozen=True)
class Worded:
    """Per word of a text the number of the key of its end and of its start (NO_KEY for none), and the keys."""

    keys: Keys
    end: np.ndarray
    start: np.ndarray
    last_y: np.ndarray
    first_q: np.ndarray


def worded(text: pair.Text, discs: two_discs.Discs, merged: bool = False) -> Worded:
    ends, starts = word_keys(text, discs, merged)
    keys = Keys(tuple(sorted(set(ends) - {""})), tuple(sorted(set(starts) - {""})))
    end_number = {key: at for at, key in enumerate(keys.ends)} | {"": NO_KEY}
    start_number = {key: at for at, key in enumerate(keys.starts)} | {"": NO_KEY}
    return Worded(
        keys,
        np.array([end_number[key] for key in ends]),
        np.array([start_number[key] for key in starts]),
        np.array([key.endswith("y") for key in ends]),
        np.array([units[0] == "q" for units in text.units]),
    )


def seams_of(text: pair.Text, words: Worded, order: np.ndarray | None = None) -> Seams:
    """The seams of a text; with `order` the word order[i] stands at the place of word i (the null `order`)."""
    order = np.arange(len(text)) if order is None else order
    first = seam.inside_lines(text.line)
    held = unit.held_pages(text)[text.page]
    return Seams(
        first + 1, words.end[order][first], words.start[order][first + 1],
        words.last_y[order][first] & words.first_q[order][first + 1], held[first + 1], text.paragraph[first + 1],
    )  # fmt: skip


def without(seams: Seams, keys: Keys, end_suffix: str, start_prefix: str) -> Seams:
    """The seams with those of an end key on `end_suffix` before a start key on `start_prefix` left out of the keyed."""
    ends = np.array([key.endswith(end_suffix) for key in keys.ends])
    starts = np.array([key.startswith(start_prefix) for key in keys.starts])
    gone = seams.keyed & ends[seams.end] & starts[seams.start]
    return dataclasses.replace(seams, start=np.where(gone, NO_KEY, seams.start))


def kept_table(discs: two_discs.Discs, keys: Keys, tolerance: float = TOLERANCE) -> np.ndarray:
    """[turn][form][end key][start key] whether a wheel keeps a seam of those keys at that turn (module, Seam)."""
    tails, heads = tails_of(discs), heads_of(discs)
    inner = len(inner_items(discs))
    outer = len(discs.items(two_discs.OUTER_RING))
    ends = np.zeros((len(keys.ends), inner), dtype=np.float32)
    starts = np.zeros((len(keys.starts), outer), dtype=np.float32)
    for at, key in enumerate(keys.ends):
        ends[at, sorted(tails[key])] = 1
    for at, key in enumerate(keys.starts):
        starts[at, sorted(heads[key])] = 1
    return ends @ above(discs, tolerance).astype(np.float32) @ starts.T > 0


def kept(table: np.ndarray, form: str, seams: Seams) -> np.ndarray:
    """[turn][seam] of the keyed seams of a text: kept at that turn under a form."""
    keyed = seams.keyed
    return table[:, FORMS.index(form)][:, seams.end[keyed], seams.start[keyed]]


def share(found: np.ndarray) -> float:
    return float(found.mean()) if found.size else float("nan")


def best_turns(found: np.ndarray) -> np.ndarray:
    """The turns that keep most of the seams of [turn][seam], none when the most is none."""
    sums = found.sum(axis=1)
    return np.flatnonzero(sums == sums.max()) if sums.max() > 0 else np.array([], dtype=np.int64)


def by_stretch(found: np.ndarray, paragraph: np.ndarray) -> np.ndarray:
    """Per seam whether it is kept at the turn that keeps most seams of its paragraph (the lowest such turn)."""
    out = np.zeros(found.shape[1], dtype=bool)
    for number in np.unique(paragraph):
        mine = np.flatnonzero(paragraph == number)
        out[mine] = found[found[:, mine].sum(axis=1).argmax(), mine]
    return out


def bound_hand(found: np.ndarray, yq: np.ndarray, held: np.ndarray) -> tuple[float, np.ndarray]:
    """
    Measure `bound` per hand (module, Measure): the share of the held-out `rest` kept at the turns that keep most
    `yq` of the learning pages, over the mean of all turns; and those turns.
    """
    turns = best_turns(found[:, yq & ~held])
    rest = found[:, ~yq & held]
    if not len(turns) or not rest.shape[1]:
        return float("nan"), turns
    return float(rest[turns].mean() - rest.mean()), turns


def bound_stretch(found: np.ndarray, yq: np.ndarray, paragraph: np.ndarray) -> tuple[float, int]:
    """
    Measure `bound` per paragraph: over the paragraphs with a `yq` some turn keeps and with a `rest`, the share of
    their `rest` kept at the turns that keep most of their `yq`, over the mean of all turns; and how many seams of
    `rest` that is.
    """
    at_turns = everywhere = count = 0.0
    for number in np.unique(paragraph[yq]):
        mine = paragraph == number
        turns = best_turns(found[:, mine & yq])
        rest = found[:, mine & ~yq]
        if not len(turns) or not rest.shape[1]:
            continue

        at_turns += float(rest[turns].mean(axis=0).sum())
        everywhere += float(rest.mean(axis=0).sum())
        count += rest.shape[1]
    if not count:
        return float("nan"), 0
    return (at_turns - everywhere) / count, int(count)


def bound_by_turn(found: np.ndarray, yq: np.ndarray, paragraph: np.ndarray) -> tuple[np.ndarray, np.ndarray, int]:
    """
    Measure `bound` per paragraph laid out by turn: per turn the seams of `rest` kept at it over the mean of all
    turns, summed over the paragraphs that take it (a paragraph with several best turns gives each its share), and
    how many paragraphs take it; and the count of `rest` the sum is over. The lifts add up to bound_stretch.
    """
    lift, taken, count = np.zeros(found.shape[0]), np.zeros(found.shape[0]), 0
    for number in np.unique(paragraph[yq]):
        mine = paragraph == number
        turns = best_turns(found[:, mine & yq])
        rest = found[:, mine & ~yq]
        if not len(turns) or not rest.shape[1]:
            continue

        lift[turns] += (rest[turns].sum(axis=1) - rest.mean(axis=0).sum()) / len(turns)
        taken[turns] += 1 / len(turns)
        count += rest.shape[1]
    return lift / max(count, 1), taken, count


@dataclass(frozen=True)
class Excess:
    """
    The book's table last unit -> first unit against shuffled lines (module, Measure (d)): per neighbour of the
    text its share of the positive excess of its pair of units (0 when the pair is not over the null).
    """

    weight: np.ndarray

    @property
    def total(self) -> float:
        return float(self.weight.sum())


def excess_of(text: pair.Text, rng: np.random.Generator, draws: int = DRAWS) -> Excess:
    last = np.array([units[-1] for units in text.units], dtype=str)
    first = np.array([units[0] for units in text.units], dtype=str)
    inside = seam.inside_lines(text.line)

    def counted(order: np.ndarray) -> collections.Counter:
        return collections.Counter(zip(last[order][inside].tolist(), first[order][inside + 1].tolist()))

    book = counted(np.arange(len(text)))
    null: collections.Counter = collections.Counter()
    for _ in range(draws):
        null.update(counted(seam.lines_order(text.line, rng)))

    over = {units: max(0.0, count - null[units] / draws) / count for units, count in book.items()}
    return Excess(np.array([over[units] for units in zip(last[inside].tolist(), first[inside + 1].tolist())]))


def measured(table: np.ndarray, form: str, seams: Seams, excess: Excess | None = None) -> dict[str, float]:
    """Every measure of the module for a wheel's table and a text's seams; `seam` only with the text's excess."""
    found = kept(table, form, seams)
    keyed = seams.keyed
    yq, held, paragraph = seams.yq[keyed], seams.held[keyed], seams.paragraph[keyed]
    if not found.shape[1]:
        return dict.fromkeys((*MEASURES, *SEAM_SHARES), float("nan"))

    turn = int(found[:, ~held].sum(axis=1).argmax())
    stretch = by_stretch(found, paragraph)
    out = {
        "hand": share(found[turn, held]),
        "stretch": share(stretch),
        "hand rest": share(found[turn, held & ~yq]),
        "stretch rest": share(stretch[~yq]),
        "bound hand": bound_hand(found, yq, held)[0],
        "bound stretch": bound_stretch(found, yq, paragraph)[0],
        "seam": float("nan"),
    } | dict.fromkeys(SEAM_SHARES, float("nan"))
    if excess is not None and excess.total:
        on_kept = np.zeros(len(seams.end), dtype=bool)
        on_kept[np.flatnonzero(keyed)] = found[turn]
        out["excess on kept"] = float(excess.weight[on_kept].sum() / excess.total)
        out["neighbours kept"] = float(on_kept.mean())
        out["seam"] = out["excess on kept"] - out["neighbours kept"]
    return out


def hand_turn(table: np.ndarray, form: str, seams: Seams) -> int:
    """The turn of measure (a): the one that keeps most seams of the learning pages."""
    found = kept(table, form, seams)
    return int(found[:, ~seams.held[seams.keyed]].sum(axis=1).argmax())


def null_rng(kind: str, draw: int, *more: object) -> np.random.Generator:
    return streams.np_rng(SEED, "end sets next start", kind, draw, *more)


def dealt_ends(table: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Null `table`: the table of a wheel with the keys of the ends dealt among each other."""
    return table[:, :, rng.permutation(table.shape[2])]


@functools.lru_cache(maxsize=1024)
def wheel_table(kind: str, draw: int, keys: Keys) -> np.ndarray:
    """The table of the wheel of a draw of a null of wheels (beat_common.wheel)."""
    return kept_table(beat.wheel(kind, draw), keys)


def null_measured(
    kind: str,
    draw: int,
    text: pair.Text,
    words: Worded,
    form: str,
    drawn: np.ndarray,
    excess: Excess | None,
    change: Callable[[Seams], Seams] | None = None,
) -> dict[str, float]:
    """
    The measures of one draw of a null (module, Nulls), the turn searched anew; `drawn` is the table of the drawn
    wheel, `change` is done to the seams before they are measured (without()).

    Raises:
        ValueError: An unknown null.
    """
    if kind not in NULLS:
        raise ValueError(f"a null is one of {NULLS}, not {kind!r}")

    order = seam.inner_order(text.line, null_rng(kind, draw, text.name)) if kind == "order" else None
    seams = seams_of(text, words, order)
    seams = seams if change is None else change(seams)
    if kind in WHEEL_NULLS:
        return measured(wheel_table(kind, draw, words.keys), form, seams, excess)
    if kind == "order":
        return measured(drawn, form, seams)
    return measured(dealt_ends(drawn, null_rng(kind, draw, text.name)), form, seams, excess)


def item_numbers(discs: two_discs.Discs, spelled: str, inner: bool) -> list[int]:
    """The numbers of the items that spell a word: among the inner items or on ring 1."""
    items = [signs for _, _, signs in inner_items(discs)] if inner else list(discs.items(two_discs.OUTER_RING))
    return [at for at, signs in enumerate(items) if "".join(signs) == spelled]


def under_turns(discs: two_discs.Discs, form: str, below: str = "oteeody", over: str = "qokar") -> np.ndarray:
    """The turns at which a point (form) of the inner item `below` lies under the item `over` of ring 1."""
    lies = above(discs)[:, FORMS.index(form)]
    return np.flatnonzero(lies[:, item_numbers(discs, below, True)][:, :, item_numbers(discs, over, False)].any((1, 2)))


def rest_shares(table: np.ndarray, form: str, seams: Seams, turns: np.ndarray) -> tuple[float, float]:
    """Of the seams `rest` of a text the share kept at `turns` (their mean) and over all turns."""
    rest = kept(table, form, seams)[:, ~seams.yq[seams.keyed]]
    return (float(rest[turns].mean()) if len(turns) else float("nan")), float(rest.mean())


def kept_by_keys(table: np.ndarray, form: str, seams: Seams, turn: int, mask: np.ndarray) -> collections.Counter:
    """The kept seams of `mask` (over the keyed seams) at a turn, counted by (end key number, start key number)."""
    keyed = np.flatnonzero(seams.keyed)[mask]
    hit = table[turn, FORMS.index(form), seams.end[keyed], seams.start[keyed]]
    return collections.Counter(zip(seams.end[keyed][hit].tolist(), seams.start[keyed][hit].tolist()))
