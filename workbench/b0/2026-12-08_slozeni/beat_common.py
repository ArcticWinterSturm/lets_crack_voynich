"""
Two beats and two pointers (box.wheel.two_beats) against the text: how many words of a stretch does the procedure
write under the best setting of the stretch, and is it more than the same search finds on a wheel with dealt items,
with the borders of the stretches moved, or with the benches laid on other words? The text, the maps of what a wheel
writes, the search and the nulls. Shared by beat_measure.py, beat_describe.py, beat_show.py and the tests.

The composition is an outside reader's proposal of 8 Dec 2026 out of the pieces of 4 to 8 Dec that stood (the wheel
of two discs and the turn that lays oteeody under qokar, `ch` / `sh` as the first sign of an ending, the two kinds of
words that take turns, the switch -eody / -edy by paragraphs, the first line of a paragraph, the glued l-words, the
bench). None of it is RemoteFox's. What is not fixed is an axis (Axes).

Text      "tutorial": f57r and f88v by paragraphs, f66r by the fifteen blocks of its column; "hand 2" f75r .. f80v
          and "hand 3" f103r .. f108v by paragraphs. The first reading of every word of box.sources. A word with an
          `l` inside is cut where the pair of signs is in no item of the wheel (I374; cut_after_l, the rule of
          workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py, held to it by a test): every piece is a word.
Reading   of a word with a bench (cth ckh cph cfh): DROP the bench is left out (`shckheody` = `sheody`), SPLIT it is
          `e` + its tall sign + `e` (I385; `chckhy` = `chekey`). Either way the word carries the mark of its bench.
Class     of a word as read: C begins with `ch` or `sh`; T has a tall sign (k t p f) and is not C; A neither
          (`daiin`, `ol`, `dal`).
Stretch   a paragraph, on f66r a block of the column: one setting (two_beats.Setting: the turn of the inner disc
          and whether `o` is left out) at its start. The first line of a paragraph is counted or not (Axes.first).
Bench     a word with a bench sets the turn anew from that word on (two_beats.Bench): "step" one number for the
          book, "sign" a number per tall sign, "skip" flips the leaving out, "none".
Order     "free" a word is written when either beat writes it; "searched" the beats take turns along a line and
          the line takes the better of the two starts; "given" the start is said by the class of the first counted
          word of the line (T: the outer beat first, C or A: the window first). `flips`: a bench turns the order.
Whole     the outer beat writes the whole item of ring 1 on its spoke too, with nothing from the inner disc
          (`qokar`, `okal`, `saiin`); the same words on every wheel, so only with a stretch's other words.
Third     the words of class A: "window" they are bare tails of an item in the window and take a turn; "aside"
          they take no turn and are written when the outer beat writes them.
Book      what is one for the whole book and is LEARNED on the learning pages (the 1st, 3rd, .. page of hand 2 and
          of hand 3): the anchor of the window (the place of the row whose static procedure with a free order writes
          most words), then the steps of the bench (the step that writes most; per sign by ascent, a sign at a
          time, from that step). The count is REPORTED on the held-out pages (the 2nd, 4th, ..) and on the tutorial.
          Every wheel and every draw of a null learns its own book and takes its own best settings.
Nulls     DRAWS draws each, by the same code and search:
          matched, slip, ring                 two_discs.Discs.dealt (ring and slip move oteeody too)
          inner matched, inner slip           the same two with ring 1 left as drawn
          borders   the words of a page moved round the page by one offset: the stretches, lines and first lines
                    stay where they are and get other words
          benches   the marks of the benches of a line laid on random words of the line (the words stay)
          order     the inner words of a line in a new order (for the taking of turns)
Merged    nothing; a word and a piece compare as the EVA they spell.
"""

from __future__ import annotations

import functools
import itertools
import dataclasses
from dataclasses import dataclass

import numpy as np

from box import sources
from box.sources import f66r
from box.wheel import windows
from box.wheel import two_discs
from box.wheel import two_beats
from analysis.kolo import joints
from box.control import streams

SEED = 20261208
DRAWS = 20
HAND2 = ("f75r", "f75v", "f76r", "f76v", "f77r", "f77v", "f78r", "f78v", "f79r", "f79v", "f80r", "f80v")
HAND3 = ("f103r", "f103v", "f104r", "f104v", "f105r", "f105v", "f106r", "f106v", "f107r", "f107v", "f108r", "f108v")
TUTORIAL = ("f57r", "f88v", "f66r")
UNITS = {"tutorial": TUTORIAL, "hand 2": HAND2, "hand 3": HAND3}
HANDS = ("hand 2", "hand 3")
DROP, SPLIT = 0, 1
CLASS_T, CLASS_C, CLASS_A = 0, 1, 2
MARKS = ("", *two_beats.TALL)
PLACES = two_discs.PLACES
SLOTS = tuple((ring, off) for ring in two_discs.INNER_RINGS for off in (-1, 0, 1))
PREFIXED, BARE = 0, 1
WHEEL_NULLS = ("matched", "slip", "ring", "inner matched", "inner slip")
TEXT_NULLS = ("borders", "benches", "order")
NULLS = (*WHEEL_NULLS, *TEXT_NULLS)
ORDERS = ("free", "searched", "given")
THIRDS = ("window", "aside")
ASCENT_ROUNDS = 2
Signs = tuple[str, ...]


@dataclass(frozen=True)
class Axes:
    """What is not fixed (module: Reading, Stretch, Bench, Order, Third); anchor None = learned."""

    width: int = 1
    first: bool = False
    bench: str = "none"
    split: bool = False
    order: str = "free"
    flips: bool = False
    third: str = "window"
    anchor: int | None = None
    whole: bool = False

    def __post_init__(self) -> None:
        if self.order not in ORDERS or self.third not in THIRDS or self.bench not in two_beats.BENCH_KINDS:
            raise ValueError(f"unknown order, third or bench in {self}")

    def __str__(self) -> str:
        order = self.order + (" flips" if self.flips else "")
        anchor = "learned" if self.anchor is None else str(self.anchor)
        return (
            f"width {self.width} | first line {'in' if self.first else 'out'} | bench {self.bench}"
            f"{' split' if self.split else ''} | order {order} | third {self.third} | anchor {anchor}"
            f"{' | whole' if self.whole else ''}"
        )

    def static(self) -> Axes:
        """The axes the anchor is learned under (module, Book)."""
        return dataclasses.replace(self, bench="none", order="free", flips=False)


@dataclass(frozen=True)
class Frame:
    """
    The words of the text in reading order. Of the place: unit, page, stretch, line, first line of a paragraph,
    held out. Of the word: its type under either reading, its mark (index of MARKS), what is written, its locus.
    """

    types: tuple[str, ...]
    unit: np.ndarray
    page: np.ndarray
    stretch: np.ndarray
    line: np.ndarray
    first: np.ndarray
    held: np.ndarray
    kind: np.ndarray
    mark: np.ndarray
    written: np.ndarray
    locus: np.ndarray
    stretch_names: tuple[str, ...]

    def reordered(self, order: np.ndarray) -> Frame:
        """The words taken in another order through the same places."""
        return dataclass_replace(self, kind=self.kind[:, order], mark=self.mark[order], written=self.written[order])

    def remarked(self, mark: np.ndarray) -> Frame:
        return dataclass_replace(self, mark=mark)

    @functools.cached_property
    def class_of_type(self) -> np.ndarray:
        return np.array([class_of(word) for word in self.types])

    def classes(self, split: bool) -> np.ndarray:
        return self.class_of_type[self.kind[SPLIT if split else DROP]]

    def select(self, unit: str | None = None, pages: tuple[str, ...] = (), held: bool | None = None) -> np.ndarray:
        """The words of a unit (or of pages of it), of its learning or held-out pages."""
        mask = np.ones(len(self.mark), dtype=bool)
        names = [name for names in UNITS.values() for name in names]
        if unit is not None:
            mask &= self.unit == list(UNITS).index(unit)
        if pages:
            mask &= np.isin(self.page, [names.index(name) for name in pages])
        if held is not None:
            mask &= self.held == held
        return mask


def dataclass_replace(frame: Frame, **changes) -> Frame:
    return dataclasses.replace(frame, **changes)


def class_of(word: str) -> int:
    if word.startswith(two_beats.PREFIXES):
        return CLASS_C
    return CLASS_T if set(word) & set(two_beats.TALL) else CLASS_A


@functools.cache
def pairs_inside_items() -> frozenset[tuple[str, str]]:
    """The pairs of neighbouring signs inside the items of the wheel (rings 1 to 4)."""
    return frozenset(
        pair for ring in (1, 2, 3, 4) for item in windows.ring_items(ring) for pair in itertools.pairwise(item)
    )


def cut_after_l(word: Signs) -> list[Signs]:
    """
    A word in units cut after every unit that ends in `l` when the pair (`l`, the first sign of the next unit, a
    bench as its tall sign) lies inside no item of the wheel (I374: two words written without a space).
    """
    pieces, piece = [], []
    for unit, after in zip(word, [*word[1:], None]):
        piece.append(unit)
        if after is None or joints.signs_of(unit)[-1] != "l":
            continue

        first = joints.signs_of(after)[0]
        if ("l", joints.BENCHED.get(first, first)) not in pairs_inside_items():
            pieces.append(tuple(piece))
            piece = []
    return [*pieces, tuple(piece)]


def spelled(units: Signs, split: bool) -> str:
    """A word in units as the EVA it spells under a reading of its benches (module, Reading)."""
    return "".join(
        ("e" + two_beats.BENCHES[unit] + "e" if split else "") if unit in two_beats.BENCHES else unit for unit in units
    )


def stretches_of(page: str) -> list[tuple[str, list[tuple[list, bool]]]]:
    """Per stretch of a page its name and its lines, each with whether it is the first line of a paragraph."""
    paragraphs = sources.page(page)[0].paragraphs
    if page != f66r.PAGE:
        return [
            (
                f"{lines[0][0].locus}-{lines[-1][0].locus.split('.')[1]}",
                [(line, at == 0) for at, line in enumerate(lines)],
            )
            for lines in paragraphs
            if lines
        ]

    by_locus = {line[0].locus: (line, at == 0) for lines in paragraphs for at, line in enumerate(lines) if line}
    return [
        (
            f"{block.lines[0]}-{block.lines[-1].split('.')[1]} {block.word.word.written}",
            [by_locus[locus] for locus in block.lines],
        )
        for block in f66r.blocks()
    ]


@functools.cache
def frame() -> Frame:
    """The three units of the text (module, Text), the l-words cut."""
    index: dict[str, int] = {}
    rows, names = [], []
    line_number = 0
    page_number = 0
    for unit_number, pages in enumerate(UNITS.values()):
        for at, page in enumerate(pages):
            for name, lines in stretches_of(page):
                for line, first in lines:
                    for word in line:
                        for piece in cut_after_l(tuple(word.readings()[0])):
                            both = [index.setdefault(spelled(piece, split), len(index)) for split in (False, True)]
                            written = "".join(piece)
                            rows.append(
                                (
                                    unit_number,
                                    page_number,
                                    len(names),
                                    line_number,
                                    first,
                                    unit_number > 0 and at % 2 == 1 or unit_number == 0,
                                )
                                + (
                                    both[DROP],
                                    both[SPLIT],
                                    MARKS.index(two_beats.bench_sign(written)),
                                    written,
                                    word.locus,
                                )
                            )
                    line_number += 1
                names.append(name)
            page_number += 1
    columns = list(zip(*rows))
    return Frame(
        tuple(index), np.array(columns[0]), np.array(columns[1]), np.array(columns[2]), np.array(columns[3]),
        np.array(columns[4], dtype=bool), np.array(columns[5], dtype=bool), np.array([columns[6], columns[7]]),
        np.array(columns[8]), np.array(columns[9], dtype=object), np.array(columns[10], dtype=object), tuple(names),
    )  # fmt: skip


@dataclass(frozen=True)
class Maps:
    """
    What a wheel writes of the types of a frame: `outer` [turn][skip][type] the outer beat; `shown`
    [anchor][turn][slot of SLOTS] the item of the inner disc in the window (the last row of `pieces` for none);
    `pieces` [item][skip][PREFIXED, BARE][type] the words a tail of an item makes; `whole` [type] the items of
    ring 1.
    """

    outer: np.ndarray
    shown: np.ndarray
    pieces: np.ndarray
    whole: np.ndarray

    def beats(self, anchor: int, axes: Axes) -> tuple[np.ndarray, np.ndarray]:
        """[turn][skip][type] of the outer beat and of the window beat under axes."""
        outer = self.outer | self.whole[None, None, :] if axes.whole else self.outer
        return outer, self.window(anchor, axes.width, axes.third == "window")

    def window(self, anchor: int, width: int, bare: bool) -> np.ndarray:
        """[turn][skip][type] the window beat of a window (two_beats.Window)."""
        slots = [at for at, (_, off) in enumerate(SLOTS) if off in two_beats.WIDTHS[width]]
        made = self.pieces[:, :, PREFIXED] | self.pieces[:, :, BARE] if bare else self.pieces[:, :, PREFIXED]
        return made[self.shown[anchor][:, slots]].any(axis=1)


def maps_of(discs: two_discs.Discs, types: tuple[str, ...]) -> Maps:
    index = {word: number for number, word in enumerate(types)}
    cipher = two_beats.Cipher(discs)
    outer = np.zeros((PLACES, 2, len(types)), dtype=bool)
    for turn in range(PLACES):
        for skip in (False, True):
            found = [index[word] for word in cipher.outer(two_beats.Setting(turn, skip)) if word in index]
            outer[turn, int(skip), found] = True

    base = {
        ring: sum(len(discs.atoms[inner]) for inner in two_discs.INNER_RINGS if inner < ring)
        for ring in two_discs.INNER_RINGS
    }
    count = sum(len(discs.atoms[ring]) for ring in two_discs.INNER_RINGS)
    pieces = np.zeros((count + 1, 2, 2, len(types)), dtype=bool)
    for ring in two_discs.INNER_RINGS:
        for number, item in enumerate(discs.items(ring)):
            for skip in (False, True):
                for piece in two_beats.tails(item, skip):
                    for prefix in (*two_beats.PREFIXES, two_beats.BARE):
                        if prefix + piece in index:
                            pieces[
                                base[ring] + number, int(skip), int(prefix == two_beats.BARE), index[prefix + piece]
                            ] = True

    shown = np.full((PLACES, PLACES, len(SLOTS)), count, dtype=np.int16)
    for anchor in range(PLACES):
        for turn in range(PLACES):
            for ring, off, item in two_beats.shown(discs, turn, anchor, 3):
                shown[anchor, turn, SLOTS.index((ring, off))] = base[ring] + item
    whole = np.zeros(len(types), dtype=bool)
    whole[[index[word] for item in discs.items(two_discs.OUTER_RING) if (word := "".join(item)) in index]] = True
    return Maps(outer, shown, pieces, whole)


def wheel(kind: str, draw: int) -> two_discs.Discs:
    """
    The drawn wheel ("drawn" and the nulls of the text) or the wheel of a draw of a null of wheels (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "drawn" or kind in TEXT_NULLS:
        return two_discs.Discs.drawn()
    if kind not in WHEEL_NULLS:
        raise ValueError(f"a wheel is drawn or of one of {WHEEL_NULLS}, not {kind!r}")

    bare = kind.removeprefix("inner ")
    dealt = two_discs.Discs.dealt(SEED + draw, matched=bare != "ring", slip=bare == "slip")
    if kind == bare:
        return dealt
    return two_discs.Discs(dealt.atoms | {two_discs.OUTER_RING: two_discs.Discs.drawn().atoms[two_discs.OUTER_RING]})


def within(groups: np.ndarray, keys: np.ndarray) -> np.ndarray:
    """An order of the words that sorts them by key inside every group and keeps the groups where they are."""
    return np.lexsort((keys, groups))


def null_frame(text: Frame, kind: str, draw: int) -> Frame:
    """
    The text of a draw of a null of the text (module, Nulls).

    Raises:
        ValueError: An unknown kind.
    """
    rng = streams.np_rng(SEED, "two beats", kind, draw)
    count = len(text.mark)
    if kind == "borders":
        order = np.arange(count)
        for page in np.unique(text.page):
            mine = np.flatnonzero(text.page == page)
            order[mine] = np.roll(mine, int(rng.integers(1, len(mine))))
        return text.reordered(order)
    if kind == "benches":
        return text.remarked(text.mark[within(text.line, rng.random(count))])
    if kind != "order":
        raise ValueError(f"a null of the text is one of {TEXT_NULLS}, not {kind!r}")

    keys = rng.random(count)
    starts = np.flatnonzero(np.diff(text.line, prepend=-1))
    keys[starts] = -1.0
    keys[np.append(starts[1:], count) - 1] = 2.0
    return text.reordered(within(text.line, keys))


def run_sums(values: np.ndarray, starts: np.ndarray) -> np.ndarray:
    """The running sum of values inside every run that begins at `starts`, the value itself counted."""
    total = np.cumsum(values)
    before = np.concatenate([[0], total])[starts]
    return total - np.repeat(before, np.diff(np.append(starts, len(values))))


@dataclass(frozen=True)
class Body:
    """
    The words a search counts (a part of a frame under Axes), with what the search needs: the type and mark of
    every word, where the stretches and lines begin, the beat of every word when its line begins with the outer
    beat (-1 not counted), and the start of its line under the order "given".
    """

    words: np.ndarray
    kind: np.ndarray
    mark: np.ndarray
    stretch_starts: np.ndarray
    stretch_of: np.ndarray
    line_starts: np.ndarray
    line_of: np.ndarray
    beat: np.ndarray
    given: np.ndarray

    def __len__(self) -> int:
        return len(self.words)

    def benched(self) -> np.ndarray:
        """The words of the stretches that have a bench (the only ones a step of the bench can change)."""
        has = np.add.reduceat(self.mark > 0, self.stretch_starts) > 0
        return has[self.stretch_of]


def body_of(text: Frame, mask: np.ndarray, axes: Axes) -> Body:
    if not axes.first:
        mask = mask & ~text.first
    words = np.flatnonzero(mask)
    kind = text.kind[SPLIT if axes.split else DROP][words]
    mark = text.mark[words]
    stretch_starts = np.flatnonzero(np.diff(text.stretch[words], prepend=-1))
    line_starts = np.flatnonzero(np.diff(text.line[words], prepend=-1))
    sizes = np.diff(np.append(line_starts, len(words)))
    line_of = np.repeat(np.arange(len(line_starts)), sizes)
    classes = text.class_of_type[kind]

    counted = np.ones(len(words), dtype=bool) if axes.third == "window" else classes != CLASS_A
    turns = run_sums(counted, line_starts) - counted
    if axes.flips:
        turns = turns + run_sums(counted & (mark > 0), line_starts)
    beat = np.where(counted, turns % 2, -1)

    at = np.where(counted, np.arange(len(words)), len(words))
    first = np.minimum.reduceat(at, line_starts) if len(words) else at
    window_first = (
        (first < len(words)) & (classes[np.minimum(first, max(0, len(words) - 1))] != CLASS_T) if len(words) else first
    )
    return Body(
        words, kind, mark, stretch_starts, np.repeat(np.arange(len(stretch_starts)), np.diff(np.append(stretch_starts, len(words)))),
        line_starts, line_of, beat, window_first[line_of].astype(np.int8),
    )  # fmt: skip


def offsets(body: Body, bench: two_beats.Bench) -> tuple[np.ndarray, np.ndarray]:
    """Per word by how many places its turn is off the start of its stretch, and whether its skip is flipped."""
    zeros = np.zeros(len(body), dtype=np.int64)
    if bench.kind == "none":
        return zeros, zeros
    if bench.kind == "skip":
        return zeros, run_sums(body.mark > 0, body.stretch_starts) % 2

    steps = np.array([0, *(bench.steps * len(two_beats.TALL) if bench.kind == "step" else bench.steps)])
    return run_sums(steps[body.mark], body.stretch_starts) % PLACES, zeros


def looked(body: Body, outer: np.ndarray, window: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """[turn][skip][word] of the body from the maps [turn][skip][type] of either beat."""
    return outer[:, :, body.kind], window[:, :, body.kind]


def written(body: Body, beats: tuple[np.ndarray, np.ndarray], bench: two_beats.Bench, axes: Axes) -> np.ndarray:
    """
    [turn][skip][word] whether a word of the body is written when its stretch starts at that setting; `beats` is
    looked(): what either beat writes of every word at every setting.
    """
    by, flipped = offsets(body, bench)
    from_outer, from_window = np.empty_like(beats[0]), np.empty_like(beats[1])
    for step, flip in {(int(step), int(flip)) for step, flip in zip(by, flipped)}:
        mine = np.flatnonzero((by == step) & (flipped == flip))
        for moved, beat in ((from_outer, beats[0]), (from_window, beats[1])):
            turned = np.roll(beat[:, :, mine], -step, axis=0)
            moved[:, :, mine] = turned[:, ::-1] if flip else turned
    return np.stack([in_order(body, from_outer[:, skip], from_window[:, skip], axes) for skip in (0, 1)], axis=1)


def in_order(body: Body, from_outer: np.ndarray, from_window: np.ndarray, axes: Axes) -> np.ndarray:
    """[turn][word] written under the order of the beats (module, Order)."""
    either = from_outer | from_window
    if axes.order == "free" or not len(body):
        return either

    outer_first = np.where(
        body.beat == two_beats.OUTER, from_outer, np.where(body.beat == two_beats.WINDOW, from_window, either)
    )
    window_first = np.where(
        body.beat == two_beats.WINDOW, from_outer, np.where(body.beat == two_beats.OUTER, from_window, either)
    )
    if axes.order == "given":
        return np.where(body.given[None, :] == 0, outer_first, window_first)

    better = np.add.reduceat(outer_first, body.line_starts, axis=1) >= np.add.reduceat(
        window_first, body.line_starts, axis=1
    )
    return np.where(better[:, body.line_of], outer_first, window_first)


@dataclass(frozen=True)
class Best:
    """Per stretch of a body its best setting and its words written under it; per word whether it is written."""

    turn: np.ndarray
    skip: np.ndarray
    counts: np.ndarray
    covered: np.ndarray

    @property
    def total(self) -> int:
        return int(self.counts.sum())


def best(body: Body, found: np.ndarray) -> Best:
    """Every stretch takes the setting that writes most of its words (the lowest turn, then the plain copy)."""
    if not len(body):
        empty = np.zeros(0, dtype=np.int64)
        return Best(empty, empty, empty, np.zeros(0, dtype=bool))

    sums = np.add.reduceat(found, body.stretch_starts, axis=2).reshape(PLACES * 2, -1)
    taken = sums.argmax(axis=0)
    covered = found.reshape(PLACES * 2, -1)[taken[body.stretch_of], np.arange(len(body))]
    return Best(taken // 2, taken % 2, sums.max(axis=0), covered)


def total(body: Body, beats: tuple[np.ndarray, np.ndarray], bench: two_beats.Bench, axes: Axes) -> int:
    if not len(body):
        return 0
    sums = np.add.reduceat(written(body, beats, bench, axes), body.stretch_starts, axis=2)
    return int(sums.reshape(PLACES * 2, -1).max(axis=0).sum())


def learned_anchor(text: Frame, maps: Maps, mask: np.ndarray, axes: Axes) -> int:
    """The anchor of the window (module, Book); a given anchor is returned as it is."""
    if axes.anchor is not None:
        return axes.anchor

    static = axes.static()
    body = body_of(text, mask, static)
    totals = [
        total(body, looked(body, *maps.beats(anchor, static)), two_beats.Bench(), static) for anchor in range(PLACES)
    ]
    return int(np.argmax(totals))


def learned_bench(text: Frame, maps: Maps, mask: np.ndarray, axes: Axes, anchor: int) -> two_beats.Bench:
    """The steps of the bench for the book (module, Book), searched on the stretches that have a bench."""
    if axes.bench in ("none", "skip"):
        return two_beats.Bench(axes.bench)

    whole = body_of(text, mask, axes)
    body = body_of(text, np.isin(np.arange(len(text.mark)), whole.words[whole.benched()]), dataclass_first(axes))
    beats = looked(body, *maps.beats(anchor, axes))

    @functools.cache
    def count(steps: tuple[int, ...]) -> int:
        kind = "step" if len(steps) == 1 else "sign"
        return total(body, beats, two_beats.Bench(kind, steps), axes)

    step = int(np.argmax([count((by,)) for by in range(PLACES)]))
    if axes.bench == "step":
        return two_beats.Bench("step", (step,))

    steps = [step] * len(two_beats.TALL)
    for _ in range(ASCENT_ROUNDS):
        for sign in range(len(steps)):
            tried = [count(tuple(steps[:sign] + [by] + steps[sign + 1 :])) for by in range(PLACES)]
            if max(tried) > count(tuple(steps)):
                steps[sign] = int(np.argmax(tried))
    return two_beats.Bench("sign", tuple(steps))


def dataclass_first(axes: Axes) -> Axes:
    """The same axes with the first lines counted: for a mask that has already left them out."""
    return dataclasses.replace(axes, first=True)


@dataclass(frozen=True)
class Book:
    anchor: int
    bench: two_beats.Bench


def learned(text: Frame, maps: Maps, axes: Axes, mask: np.ndarray | None = None) -> Book:
    """The book of a wheel and a text under axes, learned on the learning pages of the hands (or on `mask`)."""
    if mask is None:
        mask = ~text.held
    anchor = learned_anchor(text, maps, mask, axes)
    return Book(anchor, learned_bench(text, maps, mask, axes, anchor))


def read(text: Frame, maps: Maps, axes: Axes, book: Book, mask: np.ndarray) -> tuple[Body, Best]:
    """The words of `mask` under a book: every stretch at its best setting."""
    body = body_of(text, mask, axes)
    beats = looked(body, *maps.beats(book.anchor, axes))
    return body, best(body, written(body, beats, book.bench, axes))


def ambiguity(cipher: two_beats.Cipher, skip: bool = False) -> tuple[float, float, float]:
    """
    Over the 68 turns, of the words a table writes the share that reads back as more than one symbol: the outer
    beat (letters), the window beat (cuts), and of the words of either table the share that both beats write.
    """
    outer, window, both = [], [], []
    for turn in range(PLACES):
        setting = two_beats.Setting(turn, skip)
        outer.append(cipher.ambiguous(two_beats.OUTER, setting))
        window.append(cipher.ambiguous(two_beats.WINDOW, setting))
        first, second = set(cipher.outer(setting)), set(cipher.inner(setting))
        both.append(len(first & second) / max(1, len(first | second)))
    return float(np.mean(outer)), float(np.mean(window)), float(np.mean(both))
