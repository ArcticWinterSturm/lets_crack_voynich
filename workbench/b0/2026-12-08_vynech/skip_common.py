"""
The wheel of two discs (box.wheel.two_discs) with a step of the copy that leaves a sign of the inner piece out: which
words of a stretch does one standing of the inner disc write with that step, and is it more than a wheel with its
items dealt writes with the same step? The text, the rules, the map of what is written and the sums over it. Shared
by skip_measure.py, skip_describe.py, skip_show.py and the tests.

The hypothesis is the builder's of the wheel of two discs (data/results/2026-12-07_two_disc_section_reader, `> ??`):
`-edy` is the copy that writes `-eody` with a step that leaves a sign out. RemoteFox's words are only those of
8 Nov 2026 on a step by the state of the wheel ("pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy
znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak"); that the sign is the `o` of oteeody is a
reading of them, so which sign is left out and when are axes.

Text      one text of three units: "tutorial" (f57r by paragraphs, f88v by paragraphs, f66r by the fifteen blocks of
          the column; disc_common.tutorial), "hand 2" (the paragraphs of f75r to f80v) and "hand 3" (the paragraphs
          of f103r to f108v). Words as disc_common reads them (every reading of box.sources as the EVA it spells).
Class     "edy": a word with a reading that ends in `edy`; "eody": one that ends in `eody`; "all": every word.
Mode      how wide a spoke is (two_discs: Nest, Slack), MODES: "bare" the spoke alone; "nest item" the item before
          and after it met too, counted as on 7 Dec 2026 (the far piece counts the signs of the row over the whole
          neighbour); "nest edge" the same with the neighbour counted as one sign of the row; "nest inner" and
          "nest outer" the nest of 7 Dec on one part only; "slack" the spoke true to half a place of the row each
          way, on both parts, "slack inner" and "slack outer" on one.
Rule      a shape of the copy (SHAPES, two of the named shapes of disc_common that copy an inner piece), what the
          step leaves out (two_discs.SKIPPED: under, first, o, beak, row; two_discs module, Skip) and when:
          never    the copy of 7 Dec, no step
          always   every word of the stretch
          on1 on3 on4 off1 off3 off4   by the state of the wheel: the spoke of the word lies on an item of that
                   ring (on) or in a gap of it (off)
          section  a setting of the stretch: the whole stretch leaves out, or the whole stretch does not; the
                   stretch takes the one that writes more of its words at the turn
Sum       for a rule, a dial and a mode, every stretch takes the turn that writes most of its words (the first
          such turn); the sum of those counts over the stretches of a unit. The words of a class among them are
          counted at that same turn.
Pair      two neighbouring stretches of a page with ONE turn for both: the most words of the two that one turn
          writes (under `section` each of the two still takes its own setting). Against the sum of their own best
          turns it says what the common turn costs.
Nulls     by the same code, DRAWS wheels each:
          matched  two_discs.Discs.dealt(seed): items dealt among places of items of as many signs. oteeody, the
                   one item of seven signs on ring 4, stays where it is drawn.
          ring     dealt(seed, matched=False): items dealt within their ring whatever their length (an item laid
                   over a longer or shorter arc). Moves oteeody; changes the widths of the signs.
          slip     dealt(seed, slip=True): matched, then ring 4 slipped as a whole by a random angle against ring
                   3. Moves oteeody against ring 3 and keeps every width.
          shift    the drawn wheel, the borders of the stretches of a page moved by one random offset round the
                   page (sizes and order of the words kept).
Merged    nothing.
"""

from __future__ import annotations

import functools
from dataclasses import dataclass

import numpy as np

import disc_reader
import disc_common as common
from box.wheel import two_discs

SEED = 20261208
DRAWS = 20
MODES = {
    "bare": {},
    "nest item": {"reach": 1},
    "nest edge": {"reach": 1, "count": two_discs.EDGE},
    "nest inner": {"reach": 1, "nest": two_discs.INNER},
    "nest outer": {"reach": 1, "nest": two_discs.OUTER},
    "slack": {"slack": 0.5},
    "slack inner": {"slack": 0.5, "nest": two_discs.INNER},
    "slack outer": {"slack": 0.5, "nest": two_discs.OUTER},
}
EVERY_MODE = (1 << len(MODES)) - 1
UNITS = (("tutorial", 3), ("hand 2", 12), ("hand 3", 12))
WHEEL_NULLS = ("matched", "ring", "slip")
SHIFT = "shift"
NEVER = "never"
SECTION = "section"
CLASSES = ("all", "edy", "eody")
ALL = 0
VARIANTS = (None, *two_discs.SKIPPED)
SHAPES = {name: common.NAMED[name] for name in ("b row cut", "b line cut (I290)")}
VIEWS_PER_SHAPE = 1 + len(two_discs.SKIPPED) * len(two_discs.WHENS)


@dataclass(frozen=True)
class Rule:
    shape: str
    what: str = ""
    when: str = NEVER

    def __str__(self) -> str:
        return f"{self.shape}: {NEVER if self.when == NEVER else self.what + ' ' + self.when}"


def rules() -> list[Rule]:
    """Every rule (module, Rule): per shape the copy without a step and every what by every when and by section."""
    return [
        rule
        for shape in SHAPES
        for rule in [Rule(shape)]
        + [Rule(shape, what, when) for what in two_discs.SKIPPED for when in (*two_discs.WHENS, SECTION)]
    ]


def view_of(rule: Rule) -> int:
    """
    The number of the view a rule reads; for `section` the view of `always` (the other one is the plain view).

    Raises:
        ValueError: An unknown shape, what or when.
    """
    base = list(SHAPES).index(rule.shape) * VIEWS_PER_SHAPE
    if rule.when == NEVER:
        return base
    when = two_discs.ALWAYS if rule.when == SECTION else rule.when
    return base + 1 + two_discs.SKIPPED.index(rule.what) * len(two_discs.WHENS) + two_discs.WHENS.index(when)


@dataclass(frozen=True)
class Layout:
    """The text with what the sums need: where the stretches start, the units, the classes, the pairs."""

    text: common.Text
    units: dict[str, range]

    @functools.cached_property
    def starts(self) -> np.ndarray:
        sizes = [len(stretch.tokens) for stretch in self.text.stretches]
        return np.concatenate([[0], np.cumsum(sizes)[:-1]])

    @functools.cached_property
    def masks(self) -> np.ndarray:
        """[class][word] whether the word is of the class (module, Class)."""
        tokens = self.text.tokens
        edy = [any(reading.endswith("edy") for reading in token.readings) for token in tokens]
        eody = [any(reading.endswith("eody") for reading in token.readings) for token in tokens]
        return np.array([[True] * len(tokens), edy, eody])

    @functools.cached_property
    def pairs(self) -> np.ndarray:
        """The pairs of neighbouring stretches of one page, as numbers of stretches."""
        stretches = self.text.stretches
        return np.array([(k, k + 1) for k in range(len(stretches) - 1) if stretches[k].page == stretches[k + 1].page])

    def unit_of_pair(self, unit: str) -> np.ndarray:
        return np.array([first in self.units[unit] for first, _ in self.pairs])

    def class_sizes(self) -> np.ndarray:
        """[class][stretch] the words of a class in a stretch."""
        return np.add.reduceat(self.masks, self.starts, axis=1, dtype=np.int32)


def layout(units: tuple[tuple[str, int], ...] = UNITS) -> Layout:
    stretches: list[common.Stretch] = []
    spans = {}
    for unit, pages in units:
        found = disc_reader.unit_text(unit, pages).stretches
        spans[unit] = range(len(stretches), len(stretches) + len(found))
        stretches += found
    return Layout(common.Text(tuple(stretches)), spans)


def wheel(kind: str, draw: int) -> two_discs.Discs:
    """
    The drawn wheel or the wheel of a draw of a null (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    if kind in ("drawn", SHIFT):
        return two_discs.Discs.drawn()
    if kind not in WHEEL_NULLS:
        raise ValueError(f"a wheel is drawn or one of {WHEEL_NULLS}, not {kind!r}")
    return two_discs.Discs.dealt(SEED + draw, matched=kind != "ring", slip=kind == "slip")


def modes_of(*names: str) -> int:
    return sum(1 << list(MODES).index(name) for name in names)


def met_by_mode(
    discs: two_discs.Discs, turn: int, dial: str
) -> tuple[two_discs.Standing, list[list[tuple[two_discs.Lying, int]]], list[list[tuple[two_discs.Lying, int]]]]:
    """
    The bare standing of a turn and, per place, what its spoke meets on the outer ring and on the inner disc in
    any mode, each with the modes that meet it (a bit per mode of MODES).
    """
    nest = discs.standing(turn, dial, reach=1)
    edge = discs.standing(turn, dial, reach=1, count=two_discs.EDGE)
    slack = discs.standing(turn, dial, slack=0.5)
    outer_bits = (modes_of("nest item", "nest outer"), modes_of("nest edge"), modes_of("slack", "slack outer"))
    inner_bits = (modes_of("nest item", "nest inner"), modes_of("nest edge"), modes_of("slack", "slack inner"))
    outer, inner = [], []
    for place in range(two_discs.PLACES):
        above = [(lying, EVERY_MODE) for lying in nest.outer[place] if lying.on_spoke]
        below = [
            (lying, EVERY_MODE) for ring in two_discs.INNER_RINGS for lying in nest.inner[ring][place] if lying.on_spoke
        ]
        for stood, over, under in zip((nest, edge, slack), outer_bits, inner_bits):
            above += [(lying, over) for lying in stood.outer[place] if not lying.on_spoke]
            below += [
                (lying, under)
                for ring in two_discs.INNER_RINGS
                for lying in stood.inner[ring][place]
                if not lying.on_spoke
            ]
        outer.append(above)
        inner.append(below)
    return discs.standing(turn, dial), outer, inner


def written_at(
    row_sign: str,
    above: list[tuple[two_discs.Lying, int]],
    below: list[tuple[two_discs.Lying, int]],
    shape: two_discs.Shape,
) -> list[list[tuple[str, int]]]:
    """
    Per variant (the plain copy, then each of two_discs.SKIPPED taken) the words a place writes, each with the
    modes that write it (met_by_mode).
    """
    if shape.outer in (two_discs.NONE, two_discs.SIGN):
        firsts = [("" if shape.outer == two_discs.NONE else row_sign, EVERY_MODE)]
    else:
        firsts = [(piece, modes) for lying, modes in above if (piece := lying.piece(shape.outer))]
    below = [(lying, modes) for lying, modes in below if lying.ring in shape.inner_rings()]
    if not firsts or not below:
        return [[] for _ in VARIANTS]

    out = []
    for what in VARIANTS:
        seconds = [(piece, modes) for lying, modes in below if (piece := lying.piece(shape.inner, what, row_sign))]
        out.append([(first + second, over & under) for first, over in firsts for second, under in seconds])
    return out


def written_by_turn(discs: two_discs.Discs, text: common.Text, dial: str, turn: int) -> np.ndarray:
    """
    [mode][view][word] whether the standing of a turn writes the word of the text: per shape the plain view, then
    the skips in the order of two_discs.skips() (module, Rule; view_of).
    """
    bare, outer, inner = met_by_mode(discs, turn, dial)
    out = np.zeros((len(MODES), len(SHAPES) * VIEWS_PER_SHAPE, len(text.tokens)), dtype=bool)
    wanted = text.by_reading
    states = [two_discs.Skip(two_discs.SKIPPED[0], when) for when in two_discs.WHENS]
    for place in range(two_discs.PLACES):
        on_spoke = bare.on_spoke(place)
        holds = [state.holds(on_spoke) for state in states]
        for s, shape in enumerate(SHAPES.values()):
            base = s * VIEWS_PER_SHAPE
            variants = [
                [(wanted[word], modes) for word, modes in words if modes and word in wanted]
                for words in written_at(bare.row[place], outer[place], inner[place], shape)
            ]
            if not any(variants):
                continue
            for m in range(len(MODES)):
                found = [[numbers for numbers, modes in words if modes >> m & 1] for words in variants]
                found = [np.concatenate(numbers) if numbers else None for numbers in found]
                if found[0] is not None:
                    out[m, base, found[0]] = True
                for w in range(len(two_discs.SKIPPED)):
                    for n, taken in enumerate(holds):
                        numbers = found[w + 1] if taken else found[0]
                        if numbers is not None:
                            out[m, base + 1 + w * len(holds) + n, numbers] = True
    return out


def written_map(discs: two_discs.Discs, text: common.Text, dial: str) -> np.ndarray:
    """[turn][mode][view][word] (written_by_turn of every turn)."""
    return np.array([written_by_turn(discs, text, dial, turn) for turn in range(two_discs.PLACES)])


def counted(written: np.ndarray, where: Layout, order: np.ndarray | None = None) -> np.ndarray:
    """
    [class][..., stretch] the words of every stretch a map [..., word] writes; with `order` the words are taken in
    that order first (a null of the borders: the stretches keep their sizes and get other words).
    """
    masks = where.masks
    if order is not None:
        written = written[..., order]
        masks = masks[:, order]
    return np.array(
        [np.add.reduceat(written & mask, where.starts, axis=-1, dtype=np.int16) for mask in masks], dtype=np.int16
    )


def counted_wheel(discs: two_discs.Discs, where: Layout, dial: str, tick=None) -> np.ndarray:
    """[class][turn][mode][view][stretch], one turn at a time so that the map of words is never held whole."""
    out = []
    for turn in range(two_discs.PLACES):
        out.append(counted(written_by_turn(discs, where.text, dial, turn), where))
        if tick is not None:
            tick()
    return np.stack(out, axis=1)


def by_rule(counts: np.ndarray) -> np.ndarray:
    """
    [class][turn][mode][rule][stretch] from the counts by view: a rule of `section` takes, per turn and stretch,
    the view of `always` where it writes more words of the stretch than the plain view, the classes with it.
    """
    out = []
    for rule in rules():
        taken = counts[:, :, :, view_of(rule), :]
        if rule.when == SECTION:
            plain = counts[:, :, :, view_of(Rule(rule.shape)), :]
            taken = np.where(taken[ALL] > plain[ALL], taken, plain)
        out.append(taken)
    return np.stack(out, axis=3)


def leaves_out(counts: np.ndarray, rule: Rule) -> np.ndarray:
    """[turn][mode][stretch] whether a stretch under a rule of `section` leaves out at the turn."""
    return counts[ALL, :, :, view_of(rule), :] > counts[ALL, :, :, view_of(Rule(rule.shape)), :]


@dataclass(frozen=True)
class Sums:
    """
    What the sums need of one wheel and dial (module, Sum and Pair): [mode][rule][stretch] the best turn of the
    stretch and [class][mode][rule][stretch] its words at it; [mode][rule][pair] the most words of a pair of
    neighbours at one turn.
    """

    turn: np.ndarray
    words: np.ndarray
    pair: np.ndarray

    def stored(self, prefix: str) -> dict[str, np.ndarray]:
        return {f"{prefix}/turn": self.turn, f"{prefix}/words": self.words, f"{prefix}/pair": self.pair}

    @classmethod
    def loaded(cls, store, prefix: str) -> Sums:
        return cls(store[f"{prefix}/turn"], store[f"{prefix}/words"], store[f"{prefix}/pair"])


def sums_of(counts: np.ndarray, where: Layout) -> Sums:
    ruled = by_rule(counts)
    turn = ruled[ALL].argmax(axis=0)
    words = np.take_along_axis(ruled, turn[None, None], axis=1)[:, 0]
    first, second = where.pairs[:, 0], where.pairs[:, 1]
    pair = (ruled[ALL][..., first] + ruled[ALL][..., second]).max(axis=0)
    return Sums(turn.astype(np.int16), words.astype(np.int16), pair.astype(np.int16))


def shifted_order(where: Layout, rng: np.random.Generator) -> np.ndarray:
    """The words of every page moved round the page by one random offset (module, Nulls, shift)."""
    page_of = np.array([stretch.page for stretch in where.text.stretches])[where.text.stretch_of]
    order = np.arange(len(page_of))
    for page in where.text.pages():
        mine = np.flatnonzero(page_of == page)
        order[mine] = np.roll(mine, int(rng.integers(1, len(mine))))
    return order


def above(value: float, nulls: np.ndarray) -> int:
    return common.above(value, nulls)
