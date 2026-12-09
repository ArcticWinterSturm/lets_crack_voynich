"""
The prefix of a word as the writing of the passage from the word before: a description of the seam with nulls, no
reader, no registration, no verdict on reading. The hypothesis is a builder's, from the break of the readers with a
state (2026-12-08_stav); it is not a thesis of RemoteFox. Shared by seam_run.py and the tests.

Question  is the prefix of word i (`qo`, `o`, `l`, `y`, a lone `q`) and a first unit of the family of `a` a part of
          word i, or the mark of the passage from word i - 1, so that the word as a carrier begins after it? How
          much of the seam of the book sits on the prefix and how much is left on the core?
Text      the texts of state_common.manuscript (first reading of box.sources, raw and `clean`: `l`-words cut, the
          first line of every paragraph out): "hand 2" f75r .. f80v, "hand 3" f103r .. f108v, "f57r+f88v+f66r",
          and "book hand 1 | 2 | 3": every page of a hand. For the lines shown: "page X" and "language B without X".
Cut       axis `cut` of the start of a word, the longest prefix that leaves a unit behind it:
            q            a first `q`
            qo           `q o`, else a lone `q`
            qo o         the same and a first `o`
            qo o l y     the same and `l`, `y`, `o l`, `q o l`
            qo o l y a   the same, and then a first unit of the family of `a` (any unit that begins with `a`) goes
                         to the prefix too; here the core may be empty (a word that is a passage only)
            edit         box.battery.edit_digits.split_prefix (`q o`, `o`, `y` before a tall sign or `ch` / `sh`)
          Axis `tail` of the end of a word, the mirror: `y`; `dy y`; `dy y n` (a last unit ending in `n`);
          `dy y n l r s`; `edit` (edit_digits.split_ending). The body may be empty.
Measure   plug-in mutual information in bits over the neighbours inside lines, E = the last unit of word i - 1,
          F = the first unit of word i, P = its prefix (as a whole, `-` for none), C = the first unit of its core:
            seam          I(E; F)
            both          I(E; (P, C))            the start of the word seen as prefix and core
            to_mark       I(E; P)                 the seam that sits on the prefix
            kernel_given  I(E; C | P) = both - to_mark   the seam left on the core when the prefix is known
            to_kernel     I(E; C)                 the seam of the text with the prefixes cut off
            deeper        I(E; C2 | P, C)         one unit further into the core
            within        I(P; C) over all words  the prefix and the core inside one word
          The tail side is the same on the text read backwards: E = the first unit of word i + 1, P = the tail.
Nulls     the same code on:
            lines    the words of every line in a random order: every number is given OVER the mean of this
            inner    the inner words of a line in a new order, the edges where they are
            prefix   the prefixes dealt among the words of a page with the same core: the counts of prefixes
                     and of whole words by core stay, gone is which end stands before which prefix
            stretch  the same among the words of the whole stretch with the same core (a page has few words of
                     one core, so the null `prefix` can move only a part of the words)
            control  the same cut on another first unit: a random set of first units that no prefix of the cut
                     begins with, with as many words (within a tenth) as the cut has prefixed words; a word that
                     begins with one of them has that unit as its "prefix". Says whether "cut the first unit
                     off" takes the seam away whatever the unit is.
            page     (for `within` only) the prefixes dealt among all the words of a page
Merged    nothing beyond the units of box.sources; a prefix is one label as a whole (`qo`, `ol`, `o+ar`).
"""

from __future__ import annotations

import functools
import dataclasses
import collections
from dataclasses import dataclass
from collections.abc import Callable
from collections.abc import Hashable
from collections.abc import Sequence

import numpy as np

import pair_common as pair
import state_common as st
from box import sources
from box.battery import edit_digits

SEED = 20261209
DRAWS = 50
CONTROL_SETS = 20
CONTROL_DRAWS = 10
CONTROL_TRIES = 200
TOLERANCE = 0.1
EMPTY = "-"
START = "^"
JOIN = "\x1f"
Units = edit_digits.Units
Cutter = Callable[[Units], tuple[Units, Units]]
PREFIX_SETS = {
    "q": (("q",),),
    "qo": (("q", "o"), ("q",)),
    "qo o": (("q", "o"), ("q",), ("o",)),
    "qo o l y": (("q", "o", "l"), ("q", "o"), ("o", "l"), ("q",), ("o",), ("l",), ("y",)),
}
CUTS = ("q", "qo", "qo o", "qo o l y", "qo o l y a", "edit")
TAILS = ("y", "dy y", "dy y n", "dy y n l r s", "edit")
CLEAN = ("raw", "clean")
STRETCHES = ("hand 2", "hand 3", "f57r+f88v+f66r", "book hand 1", "book hand 2", "book hand 3")
SPECIAL = "f57r+f88v>f66r"
PARTS = ("seam", "both", "to_mark", "kernel_given", "to_kernel", "deeper")
CLASSES = ("tall", "chsh", "d", "a", "other")


def page_names(stretch: str) -> tuple[str, ...]:
    """
    The pages of a stretch (module, Text).

    Raises:
        ValueError: An unknown stretch.
    """
    if stretch.startswith("page "):
        return (stretch.removeprefix("page "),)
    if stretch not in STRETCHES and not stretch.startswith("language "):
        raise ValueError(f"unknown stretch {stretch!r}: one of {', '.join(STRETCHES)}")
    if stretch == "f57r+f88v+f66r":
        return st.UNITS[SPECIAL]
    if stretch.startswith("book hand "):
        return tuple(page.name for page in sources.pages(hands=stretch[-1]))
    if stretch.startswith("language "):
        language, _, left_out = stretch.removeprefix("language ").partition(" without ")
        return tuple(page.name for page in sources.pages(language=language) if page.name != left_out)
    return st.UNITS[stretch]


@functools.cache
def manuscript(stretch: str, clean: str = "raw") -> pair.Text:
    """
    A stretch as state_common.manuscript reads it. The pages of a stretch that probe does not know are entered in
    its table of units under the stretch's name, so that the very same code cuts and cleans them.
    """
    st.UNITS.setdefault(stretch, page_names(stretch))
    return st.manuscript(stretch, None, clean)


def source_line(stretch: str) -> str:
    return sources.banner(sources.pages(only=frozenset(page_names(stretch))))


def is_a(unit: str) -> bool:
    return unit.startswith("a")


@functools.cache
def cut_prefix(units: Units, how: str) -> tuple[Units, Units]:
    """
    A word as its prefix and its core (module, Cut).

    Raises:
        ValueError: An unknown cut.
    """
    if how == "edit":
        return edit_digits.split_prefix(units)
    if how not in CUTS:
        raise ValueError(f"unknown cut {how!r}: one of {', '.join(CUTS)}")

    known = PREFIX_SETS[how.removesuffix(" a")]
    prefix = next((one for one in known if units[: len(one)] == one and len(units) > len(one)), ())
    core = units[len(prefix) :]
    if how.endswith(" a") and is_a(core[0]):
        return (*prefix, core[0]), core[1:]
    return prefix, core


@functools.cache
def cut_tail(units: Units, how: str) -> tuple[Units, Units]:
    """
    A word as its body and its tail (module, Cut, axis `tail`).

    Raises:
        ValueError: An unknown tail.
    """
    if how == "edit":
        return edit_digits.split_ending(units)
    if how not in TAILS:
        raise ValueError(f"unknown tail {how!r}: one of {', '.join(TAILS)}")

    last = units[-1]
    if last == "y":
        long = how != "y" and len(units) > 1 and units[-2] == "d"
        return (units[:-2], units[-2:]) if long else (units[:-1], units[-1:])
    if last[-1] in how.split()[2:]:
        return units[:-1], units[-1:]
    return units, ()


def prefix_cutter(how: str) -> Cutter:
    return functools.partial(cut_prefix, how=how)


def tail_cutter(how: str) -> Cutter:
    """The tail cut as a prefix cut of the word read backwards."""

    def cutter(units: Units) -> tuple[Units, Units]:
        body, tail = cut_tail(units[::-1], how)
        return tail[::-1], body[::-1]

    return cutter


def control_cutter(chosen: frozenset[str]) -> Cutter:
    """The control cut: a word that begins with a chosen unit has it as its prefix, when a unit is left behind."""

    def cutter(units: Units) -> tuple[Units, Units]:
        if units[0] in chosen and len(units) > 1:
            return units[:1], units[1:]
        return (), units

    return cutter


def label(units: Units, backwards: bool = False) -> str:
    """A prefix or a core as one label; the family of `a` set off by `+` (`o+ar`); `-` for none."""
    if not units:
        return EMPTY

    units = units[::-1] if backwards else units
    return "".join(f"+{unit}" if is_a(unit) and at else unit for at, unit in enumerate(units))


@dataclass(frozen=True)
class Cut:
    """
    The words of a text under a cut, an array per feature: the prefix and the core as labels, the first and the
    second unit of the core, the first and the last unit of the prefix, the last unit of the core.
    """

    prefix: np.ndarray
    core: np.ndarray
    core1: np.ndarray
    core2: np.ndarray
    opens: np.ndarray
    closes: np.ndarray
    last: np.ndarray

    def __len__(self) -> int:
        return len(self.prefix)

    @property
    def first(self) -> np.ndarray:
        """The first unit of the word."""
        return np.where(self.prefix != EMPTY, self.opens, self.core1)

    @property
    def end(self) -> np.ndarray:
        """The last unit of the word."""
        return np.where(self.core != EMPTY, self.last, self.closes)

    @property
    def prefixed(self) -> np.ndarray:
        return self.prefix != EMPTY

    def ordered(self, order: np.ndarray) -> Cut:
        """The words in another order."""
        return Cut(*(getattr(self, field.name)[order] for field in dataclasses.fields(self)))

    def prefixes_from(self, source: np.ndarray) -> Cut:
        """Every word with the prefix of the word at `source`, its core its own."""
        return dataclasses.replace(
            self, prefix=self.prefix[source], opens=self.opens[source], closes=self.closes[source]
        )


def cut_of(units: Sequence[Units], cutter: Cutter, backwards: bool = False) -> Cut:
    columns: list[list[str]] = [[] for _ in dataclasses.fields(Cut)]
    for word in units:
        prefix, core = cutter(word)
        found = (
            label(prefix, backwards),
            label(core, backwards),
            core[0] if core else EMPTY,
            core[1] if len(core) > 1 else EMPTY,
            prefix[0] if prefix else EMPTY,
            prefix[-1] if prefix else EMPTY,
            core[-1] if core else EMPTY,
        )
        for column, value in zip(columns, found):
            column.append(value)
    return Cut(*(np.array(column, dtype=str) for column in columns))


def joint(*labels: np.ndarray) -> np.ndarray:
    out = labels[0]
    for more in labels[1:]:
        out = np.char.add(np.char.add(out, JOIN), more)
    return out


def bits(one: np.ndarray, two: np.ndarray) -> float:
    """The plug-in mutual information of two arrays of labels, in bits (as state_common.edge_bits, a test holds it)."""
    if not len(one):
        return 0.0

    rows, columns = numbered(one), numbered(two)
    width = int(columns.max()) + 1
    joined = np.bincount(rows * width + columns, minlength=(int(rows.max()) + 1) * width).reshape(-1, width)
    joined = joined / joined.sum()
    outer = joined.sum(1, keepdims=True) * joined.sum(0, keepdims=True)
    seen = joined > 0
    return float((joined[seen] * np.log2(joined[seen] / outer[seen])).sum())


def entropy(labels: np.ndarray) -> float:
    counts = np.unique(labels, return_counts=True)[1]
    share = counts / counts.sum()
    return float(-(share * np.log2(share)).sum())


def inside_lines(line: np.ndarray) -> np.ndarray:
    """The places of the words that have a word after them in their line."""
    return np.flatnonzero(line[1:] == line[:-1])


def seam_parts(cut: Cut, inside: np.ndarray) -> dict[str, float]:
    """The seam of a text under a cut, part by part (module, Measure); `inside` from inside_lines."""
    end = cut.end[inside]
    prefix, core, core2 = cut.prefix[inside + 1], cut.core1[inside + 1], cut.core2[inside + 1]
    both = bits(end, joint(prefix, core))
    to_mark = bits(end, prefix)
    return {
        "seam": bits(end, cut.first[inside + 1]),
        "both": both,
        "to_mark": to_mark,
        "kernel_given": both - to_mark,
        "to_kernel": bits(end, core),
        "deeper": bits(end, joint(prefix, core, core2)) - both,
    }


def pair_rows(one: np.ndarray, two: np.ndarray) -> list[tuple[str, str, int, float, float]]:
    """
    Per pair of labels seen together: the count, how many times over chance it stands, and its term of the plug-in
    mutual information in bits; the largest terms first.
    """
    total = len(one)
    first, second = collections.Counter(one.tolist()), collections.Counter(two.tolist())
    rows = []
    for (left, right), count in collections.Counter(zip(one.tolist(), two.tolist())).items():
        lift = count * total / (first[left] * second[right])
        rows.append((left, right, count, lift, count / total * float(np.log2(lift))))
    return sorted(rows, key=lambda row: -row[4])


def lines_order(line: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Null `lines`: per place the word that stands there when every line is shuffled."""
    pieces = np.split(np.arange(len(line)), np.flatnonzero(np.diff(line)) + 1)
    return np.concatenate([rng.permutation(piece) for piece in pieces])


def inner_order(line: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Null `inner`: the same with the first and the last word of every line where they are."""
    pieces = np.split(np.arange(len(line)), np.flatnonzero(np.diff(line)) + 1)
    out = []
    for piece in pieces:
        if len(piece) > 3:
            piece = np.concatenate([piece[:1], rng.permutation(piece[1:-1]), piece[-1:]])
        out.append(piece)
    return np.concatenate(out)


def numbered(labels: np.ndarray) -> np.ndarray:
    return np.unique(labels, return_inverse=True)[1]


def prefix_source(cut: Cut, page: np.ndarray | None, rng: np.random.Generator) -> np.ndarray:
    """Null `prefix`: per word the word of its page (of the whole text with no pages) with the same core whose prefix it takes."""
    return st.dealt_within(numbered(same_core(cut, page)), rng)


def same_core(cut: Cut, page: np.ndarray | None) -> np.ndarray:
    return cut.core if page is None else joint(page.astype(str), cut.core)


def page_source(page: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Null `page`: per word the word of its page whose prefix it takes."""
    return st.dealt_within(page, rng)


def movable(cut: Cut, page: np.ndarray | None) -> float:
    """The share of words whose prefix the null `prefix` can change: another prefix stands on the same core."""
    group = same_core(cut, page)
    kinds = collections.defaultdict(set)
    for key, prefix in zip(group, cut.prefix):
        kinds[key].add(prefix)
    return float(np.mean([len(kinds[key]) > 1 for key in group]))


def control_sets(
    cut: Cut, how_many: int, rng: np.random.Generator, tolerance: float = TOLERANCE
) -> list[frozenset[str]]:
    """
    Sets of first units for the null `control` (module, Nulls): different sets, at most `how_many`; none when no
    set of unprefixed first units has the count of the prefixed words within the tolerance.
    """
    target = int(cut.prefixed.sum())
    free = ~cut.prefixed & (cut.core2 != EMPTY)
    units, counts = np.unique(cut.core1[free], return_counts=True)
    taken = set(cut.opens[cut.prefixed])
    stock = [(unit, int(count)) for unit, count in zip(units, counts) if unit not in taken]
    found: set[frozenset[str]] = set()
    for _ in range(CONTROL_TRIES):
        if len(found) == how_many:
            break

        chosen, total = [], 0
        for at in rng.permutation(len(stock)):
            unit, count = stock[at]
            if total + count <= target * (1 + tolerance):
                chosen.append(unit)
                total += count
        if total >= target * (1 - tolerance):
            found.add(frozenset(chosen))
    return sorted(found, key=sorted)


@dataclass(frozen=True)
class Decomposed:
    """
    The seam of a text under a cut: `text` the parts as measured; `lines`, `inner`, `prefix`, `stretch` the mean of
    the same under the nulls; `within` = I(prefix; core) and `within_page` its mean under the null `page`;
    `controls` per control set the parts over the set's own null `lines`; `prefixed` the share of words with a
    prefix, `movable` and `movable_stretch` the shares the nulls `prefix` and `stretch` can change.
    """

    words: int
    pairs: int
    prefixed: float
    movable: float
    movable_stretch: float
    text: dict[str, float]
    lines: dict[str, float]
    inner: dict[str, float]
    prefix: dict[str, float]
    stretch: dict[str, float]
    within: float
    within_page: float
    controls: tuple[dict[str, float], ...]
    control_sets: tuple[frozenset[str], ...]

    def over(self, part: str, null: str = "lines") -> float:
        return self.text[part] - getattr(self, null)[part]

    def kept(self, part: str, null: str = "prefix") -> float:
        """What the null `prefix` (or `stretch`) keeps of a part, over the null `lines`."""
        return getattr(self, null)[part] - self.lines[part]


def mean_parts(found: list[dict[str, float]]) -> dict[str, float]:
    return {part: float(np.mean([one[part] for one in found])) for part in PARTS}


def over_lines(cut: Cut, line: np.ndarray, rng: np.random.Generator, draws: int) -> dict[str, float]:
    inside = inside_lines(line)
    null = mean_parts([seam_parts(cut.ordered(lines_order(line, rng)), inside) for _ in range(draws)])
    text = seam_parts(cut, inside)
    return {part: text[part] - null[part] for part in PARTS}


def decomposed(
    units: Sequence[Units],
    line: np.ndarray,
    page: np.ndarray,
    cutter: Cutter,
    rng: np.random.Generator,
    draws: int = DRAWS,
    backwards: bool = False,
    controls: int = CONTROL_SETS,
) -> Decomposed:
    """
    The seam part by part with its nulls (module). With `backwards` the text is read from its last word to its
    first and every word from its last unit, so that `cutter` (a tail_cutter) cuts tails and E is the first unit
    of the word after.
    """
    if backwards:
        units, line, page = [word[::-1] for word in units][::-1], line[::-1], page[::-1]

    cut = cut_of(units, cutter, backwards)
    inside = inside_lines(line)
    nulls: dict[str, list[dict[str, float]]] = {"lines": [], "inner": [], "prefix": [], "stretch": []}
    within_page = []
    for _ in range(draws):
        nulls["lines"].append(seam_parts(cut.ordered(lines_order(line, rng)), inside))
        nulls["inner"].append(seam_parts(cut.ordered(inner_order(line, rng)), inside))
        nulls["prefix"].append(seam_parts(cut.prefixes_from(prefix_source(cut, page, rng)), inside))
        nulls["stretch"].append(seam_parts(cut.prefixes_from(prefix_source(cut, None, rng)), inside))
        within_page.append(bits(cut.prefix[page_source(page, rng)], cut.core1))

    sets = control_sets(cut, controls, rng)
    measured = [
        over_lines(cut_of(units, control_cutter(chosen), backwards), line, rng, CONTROL_DRAWS) for chosen in sets
    ]
    return Decomposed(
        len(cut), len(inside), float(cut.prefixed.mean()), movable(cut, page), movable(cut, None),
        seam_parts(cut, inside), mean_parts(nulls["lines"]), mean_parts(nulls["inner"]), mean_parts(nulls["prefix"]),
        mean_parts(nulls["stretch"]), bits(cut.prefix, cut.core1), float(np.mean(within_page)), tuple(measured), tuple(sets),
    )  # fmt: skip


def marks_across(
    units: Sequence[Units], line: np.ndarray, tail: str, cut: str, rng: np.random.Generator, draws: int = DRAWS
) -> dict[str, float]:
    """
    The seam between the tail of word i - 1 and the prefix of word i, over the null `lines`: unit to unit, tail
    to prefix, (body end, tail) to (prefix, core start), and what the last holds beyond the two marks.
    """
    front = cut_of(units, prefix_cutter(cut))
    back = cut_of([word[::-1] for word in units], tail_cutter(tail), backwards=True)
    inside = inside_lines(line)

    def measured(order: np.ndarray) -> dict[str, float]:
        one, two = back.ordered(order), front.ordered(order)
        tails, bodies = one.prefix[inside], one.core1[inside]
        prefixes, cores = two.prefix[inside + 1], two.core1[inside + 1]
        marks = bits(tails, prefixes)
        whole = bits(joint(bodies, tails), joint(prefixes, cores))
        return {
            "unit_to_unit": bits(two.end[inside], two.first[inside + 1]),
            "tail_to_prefix": marks,
            "whole": whole,
            "beyond_marks": whole - marks,
        }

    text = measured(np.arange(len(units)))
    null = [measured(lines_order(line, rng)) for _ in range(draws)]
    return {key: text[key] - float(np.mean([one[key] for one in null])) for key in text}


def core_class(core1: str) -> str:
    """The class of a core by its first unit: a tall sign, `ch` / `sh`, `d`, the family of `a`, other."""
    if core1 in edit_digits.TALL:
        return "tall"
    if core1 in ("ch", "sh"):
        return "chsh"
    if core1 == "d":
        return "d"
    return "a" if is_a(core1) else "other"


def three_classes(core1: np.ndarray) -> np.ndarray:
    """The three classes of fact I429: the core begins with a tall sign, with `ch` / `sh`, otherwise."""
    return np.array([{"tall": "tall", "chsh": "chsh"}.get(core_class(unit), "other") for unit in core1], dtype=str)


def end_kind(rest: Units) -> str:
    """
    What stands after the first unit of a core, as fact I427 sorts ends: `mask` (a subsequence of `e e o d y`
    that keeps the `y`), `a` (one unit of the family of `a`), `none`, `other`.
    """
    if not rest:
        return "none"
    if rest[-1] == "y" and rest in pair.mask_ends():
        return "mask"
    return "a" if len(rest) == 1 and is_a(rest[0]) else "other"


def lag_shares(labels: np.ndarray, line: np.ndarray, lags: Sequence[int]) -> dict[int, float]:
    """Per lag the share of pairs of words of one line, that far apart, with the same label."""
    out = {}
    for lag in lags:
        same_line = line[lag:] == line[:-lag]
        out[lag] = float((labels[lag:] == labels[:-lag])[same_line].mean()) if same_line.any() else float("nan")
    return out


def lagged(
    labels: np.ndarray, line: np.ndarray, rng: np.random.Generator, draws: int, lags: Sequence[int] = (1, 2, 3)
) -> dict[int, tuple[float, float, float]]:
    """Per lag: the share in the text, the mean of the null `inner`, and z in the null's standard deviations."""
    text = lag_shares(labels, line, lags)
    null = [lag_shares(labels[inner_order(line, rng)], line, lags) for _ in range(draws)]
    out = {}
    for lag in lags:
        drawn = np.array([one[lag] for one in null])
        spread = float(drawn.std())
        out[lag] = (
            text[lag],
            float(drawn.mean()),
            (text[lag] - float(drawn.mean())) / spread if spread else float("nan"),
        )
    return out


def shares_apart(one: Sequence[Hashable], two: Sequence[Hashable]) -> float:
    """Half the sum of the absolute differences of the shares of two samples (0 the same, 1 disjoint)."""
    return st.shares_off(list(one), list(two))


def covering(counts: Sequence[int], share: float) -> int:
    """How many of the most frequent types hold `share` of the tokens."""
    ordered = np.sort(np.asarray(counts))[::-1]
    return int(np.searchsorted(np.cumsum(ordered), share * ordered.sum()) + 1)
