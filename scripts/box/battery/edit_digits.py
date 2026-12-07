"""
A word of the manuscript as a small DIGIT given by its adjustment, and k digits of neighbouring words as one symbol:
the reading of "the stem is a carrier from the wheel, the message sits in the adjustment, a plain letter is spread
over k words". The symbols go to box.battery.many_to_one (symbol -> one of seventeen letters).

Stem      level N4 of workbench/b0/2026-12-04_kmen/stem_common.py, written again here so that a pool job can import
          it (the workbench keeps its own code, it carries the registrations of finished runs): a prefix is cut once
          (`q o` before a tall sign or `ch` / `sh`, else `o` or `y` before one), every run of `e` is one `e`, `f` is
          `p`, a last `aiin` is `ain`, an ending `e d y` / `d y` / `e y` is `y` when a unit is left before it.
Edit      what the word adds to its stem, three parts: the prefix ("", `o`, `qo`, `y`), the number of `e` after the
          prefix (all runs together, 3 and more is 3) and the ending without its `e` ("", `y`, `dy`, `ain`, `aiin`).
          `qokeedy` is the stem `k y` with the edit qo / 2 / dy.
Bins      the values of a part put into b bins as evenly as the counts of a text allow: of all ways to cut the
          values into exactly b bins (for the number of `e` only cuts that keep the order 0 < 1 < 2 < 3) the one
          with the highest entropy; ties go to the first in a fixed order (values by falling count, then by name;
          bins numbered by their first value in that order). The rule is fixed before any text is read.
Views     VIEWS: per word a digit with `states` values, k digits make a symbol of states ** k.
            k2s4 k2s6 k2s8   two words; the states are a product of bins of the three parts; of all ways to write
                             the number of states as a product bp x be x bt the one whose digit has the highest
                             entropy in the text (ties: the first in the order of itertools.product)
            k3prefix k3e k3ending   three words, three bins of one part
            k3sum            three words, the sum of the three parts' three-bin digits mod 3
            k4ending k4e k4prefix   four words, two bins of one part
          views(edits) builds them from the edits of ONE text (a hand); the same views then read that text, its
          planted texts and its nulls: the view is a fixed function of the word, not of the text read.
Groups    grouped(): the digits of a segment (a line, a paragraph or a page: where the phase is set anew) from the
          word `phase` on, k at a time, first word the highest digit; the words before `phase` and an unfinished
          group at the end carry nothing and are counted.
Merged    what the stem level and the edit say; nothing else.
"""

from __future__ import annotations

import math
import itertools
import collections
from dataclasses import dataclass
from collections.abc import Hashable
from collections.abc import Sequence

import numpy as np

Units = tuple[str, ...]
TALL = ("t", "k", "p", "f")
OPENERS = (*TALL, "ch", "sh")
PARTS = ("prefix", "e", "ending")
ORDERED = ("e",)
E_CAP = 3
PRODUCTS = {"k2s4": (2, 4), "k2s6": (2, 6), "k2s8": (2, 8)}
SINGLES = {
    "k3prefix": (3, 3, "prefix"),
    "k3e": (3, 3, "e"),
    "k3ending": (3, 3, "ending"),
    "k4ending": (4, 2, "ending"),
    "k4e": (4, 2, "e"),
    "k4prefix": (4, 2, "prefix"),
}
SUMS = {"k3sum": (3, 3)}
VIEWS = ("k2s4", "k2s6", "k2s8", "k3prefix", "k3e", "k3ending", "k3sum", "k4ending", "k4e", "k4prefix")


@dataclass(frozen=True)
class Edit:
    prefix: str
    e: int
    ending: str

    def __str__(self) -> str:
        return f"{self.prefix or '-'}/{self.e}/{self.ending or '-'}"


@dataclass(frozen=True)
class View:
    """
    A digit per word (module, Views): `parts` are (part, number of bins, bin of every value); `how` is "product"
    (the bins as a mixed-radix number, first part highest) or "sum" (their sum mod `states`).
    """

    name: str
    k: int
    states: int
    how: str
    parts: tuple[tuple[str, int, tuple[tuple[Hashable, int], ...]], ...]

    @property
    def size(self) -> int:
        return self.states**self.k

    def digit(self, edit: Edit) -> int:
        """
        The digit of a word.

        Raises:
            KeyError: A value of a part the view's text did not have.
        """
        found = 0
        for part, bins, of_value in self.parts:
            mine = dict(of_value)[getattr(edit, part)]
            found = found + mine if self.how == "sum" else found * bins + mine
        return found % self.states

    def digits(self, edits: Sequence[Edit]) -> np.ndarray:
        table = {edit: self.digit(edit) for edit in set(edits)}
        return np.array([table[edit] for edit in edits], dtype=np.int64)

    def rule(self) -> str:
        """The view in words: per part which values make which bin."""
        parts = []
        for part, bins, of_value in self.parts:
            groups = [" ".join(str(value) or "-" for value, at in of_value if at == number) for number in range(bins)]
            parts.append(f"{part}: " + " | ".join(groups))
        return f"{self.name} ({self.how} of {' x '.join(str(bins) for _, bins, _ in self.parts)}): " + "; ".join(parts)


def split_prefix(units: Units) -> tuple[Units, Units]:
    if len(units) > 2 and units[:2] == ("q", "o") and units[2] in OPENERS:
        return units[:2], units[2:]
    if len(units) > 1 and units[0] in ("o", "y") and units[1] in OPENERS:
        return units[:1], units[1:]
    return (), units


def stem(units: Units) -> Units:
    """The stem of a word at level N4 (module, Stem)."""
    found = split_prefix(units)[1]
    found = tuple(unit for unit, before in zip(found, (None, *found)) if not (unit == "e" and before == "e"))
    found = tuple({"f": "p", "cfh": "cph"}.get(unit, unit) for unit in found)
    if found[-1] == "aiin":
        found = (*found[:-1], "ain")
    if len(found) > 3 and found[-3:] == ("e", "d", "y"):
        found = (*found[:-3], "y")
    elif len(found) > 2 and found[-2:] == ("d", "y"):
        found = (*found[:-2], "y")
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


def edit(units: Units) -> Edit:
    """The edit of a word (module, Edit)."""
    prefix, rest = split_prefix(units)
    ending = "".join(unit for unit in split_ending(rest)[1] if unit != "e")
    return Edit("".join(prefix), min(E_CAP, sum(unit == "e" for unit in rest)), ending)


def entropy(counts: Sequence[float]) -> float:
    total = sum(counts)
    return -sum(count / total * math.log2(count / total) for count in counts if count > 0)


def balanced_bins(counts: dict[Hashable, int], bins: int, ordered: bool) -> tuple[tuple[Hashable, int], ...]:
    """
    The bin of every value (module, Bins).

    Raises:
        ValueError: Fewer values than bins.
    """
    values = sorted(counts) if ordered else sorted(counts, key=lambda value: (-counts[value], repr(value)))
    if len(values) < bins:
        raise ValueError(f"{len(values)} values into {bins} bins")

    best: tuple[int, ...] = ()
    best_entropy = -1.0
    for cut in itertools.product(range(bins), repeat=len(values)):
        firsts = [cut.index(number) if number in cut else -1 for number in range(bins)]
        if -1 in firsts or firsts != sorted(firsts):
            continue
        if ordered and list(cut) != sorted(cut):
            continue
        sizes = [sum(counts[value] for value, at in zip(values, cut) if at == number) for number in range(bins)]
        found = entropy(sizes)
        if found > best_entropy + 1e-12:
            best, best_entropy = cut, found
    return tuple(zip(values, best))


def part_counts(edits: Sequence[Edit], part: str) -> dict[Hashable, int]:
    return dict(collections.Counter(getattr(found, part) for found in edits))


def binned(edits: Sequence[Edit], part: str, bins: int) -> tuple[str, int, tuple[tuple[Hashable, int], ...]]:
    return part, bins, balanced_bins(part_counts(edits, part), bins, part in ORDERED)


def digit_entropy(view: View, edits: Sequence[Edit]) -> float:
    return entropy(np.bincount(view.digits(edits), minlength=view.states).tolist())


def product_view(name: str, k: int, states: int, edits: Sequence[Edit]) -> View:
    """The product view of `states` states whose digit is the most even in the text (module, Views)."""
    values = [len(part_counts(edits, part)) for part in PARTS]
    best = None
    best_entropy = -1.0
    for shape in itertools.product(range(1, states + 1), repeat=len(PARTS)):
        if math.prod(shape) != states or any(bins > have for bins, have in zip(shape, values)):
            continue
        view = View(
            name, k, states, "product", tuple(binned(edits, part, bins) for part, bins in zip(PARTS, shape) if bins > 1)
        )
        found = digit_entropy(view, edits)
        if found > best_entropy + 1e-12:
            best, best_entropy = view, found
    if best is None:
        raise ValueError(f"{name}: no product of bins gives {states} states")
    return best


def views(edits: Sequence[Edit]) -> dict[str, View]:
    """All VIEWS built from the edits of one text (module, Views)."""
    out = {name: product_view(name, k, states, edits) for name, (k, states) in PRODUCTS.items()}
    for name, (k, states, part) in SINGLES.items():
        out[name] = View(name, k, states, "product", (binned(edits, part, states),))
    for name, (k, states) in SUMS.items():
        out[name] = View(name, k, states, "sum", tuple(binned(edits, part, states) for part in PARTS))
    return {name: out[name] for name in VIEWS}


def grouped(segments: Sequence[np.ndarray], k: int, states: int, phase: int) -> tuple[np.ndarray, int]:
    """
    The symbols of the segments' digits (module, Groups) and the number of words that carry nothing.

    Raises:
        ValueError: A phase outside 0 .. k - 1.
    """
    if not 0 <= phase < k:
        raise ValueError(f"phase {phase} of groups of {k}")

    weights = states ** np.arange(k - 1, -1, -1)
    found = []
    left = 0
    for digits in segments:
        digits = np.asarray(digits, dtype=np.int64)
        full = max(0, len(digits) - phase) // k
        left += len(digits) - full * k
        if full:
            found.append(digits[phase : phase + full * k].reshape(full, k) @ weights)
    return (np.concatenate(found) if found else np.zeros(0, dtype=np.int64)), left


def digits_of(symbol: int, k: int, states: int) -> tuple[int, ...]:
    """The k digits of a symbol, first word first."""
    return tuple(symbol // states ** (k - 1 - at) % states for at in range(k))
