"""
Two beats and two pointers on the wheel of two discs (box.wheel.two_discs): a word is written either from the spoke of
a letter of the row (the outer beat: a piece of the item of ring 1 over the sign and a piece of what the inner disc
has under it) or by a second pointer that stands on the outer part and looks at the inner disc through a narrow
window (the window beat: `ch` or `sh` and a tail of an item in the window). The inner disc is set for a stretch of
text and a bench inside a line sets it anew. The cipher and its reader, both from the same tables.

The composition is an outside reader's proposal of 8 Dec 2026 out of the pieces of 4 to 8 Dec that stood; none of it
is RemoteFox's. Everything below that is not fixed by the wheel is an axis.

Setting   the state of a stretch: the turn of the inner disc (two_discs, Turn; the dial "drawn") and whether the `o`
          of an inner piece is left out (two_discs, Skip "o").
Outer     the outer beat: the table of two_discs at the turn, a shape (the row cut by default) and a slack of the
          spoke. The symbol a word carries is the letter of the row (place % 17).
Window    the second pointer: a place of the row (`anchor`) on the outer part; the window is what the inner disc has
          on that spoke, `width` items of a ring: 1 the item on the spoke (none in a gap), 2 that and the next,
          3 one before and one after it (in a gap the neighbours on either side). Rings 3 and 4 both.
          A word of the window beat is a prefix (`ch`, `sh`; with `bare` also nothing: the third class of words,
          `daiin`, `dal`, `aiin`) and a tail of an item of the window, cut anywhere, its `o` left out when the
          setting says so. The symbol is the Cut: prefix, ring, how far the item is from the spoke, where it is cut.
Bench     a bench with a tall sign (BENCHES) inside a line sets the disc anew from that word on, until the next
          bench or the end of the stretch: "step" by one number of places for the whole book, "sign" by a number
          per tall sign (four for the book), "skip" flips the leaving out, "none" nothing.
Beats     the order of the beats along a line: they take turns by words; a word that is not counted (None) takes
          no turn; with `flips` a bench turns the order from its word on.
Merged    nothing; a word and a piece compare as the EVA they spell.
"""

from __future__ import annotations

import collections
from typing import NamedTuple
from dataclasses import dataclass

import numpy as np

from box.wheel import cut
from box.wheel import two_discs

OUTER = 0
WINDOW = 1
BEATS = (OUTER, WINDOW)
BENCHES = {"cth": "t", "ckh": "k", "cph": "p", "cfh": "f"}
TALL = tuple(BENCHES.values())
PREFIXES = ("ch", "sh")
BARE = ""
WIDTHS = {1: (0,), 2: (0, 1), 3: (-1, 0, 1)}
BENCH_KINDS = ("none", "step", "sign", "skip")
ROW_CUT = two_discs.Shape("head.row", "tail.row")
SLACK = 0.5
DIAL = "drawn"
QOKAR_SPOKE = 54


class Setting(NamedTuple):
    """The state of a stretch (module, Setting)."""

    turn: int
    skip: bool = False


class Cut(NamedTuple):
    """The symbol of the window beat (module, Window)."""

    prefix: str
    ring: int
    off: int
    at: int


@dataclass(frozen=True)
class Window:
    """The second pointer (module, Window): its place on the row and how many items it shows."""

    anchor: int = QOKAR_SPOKE
    width: int = 1
    bare: bool = False

    def __post_init__(self) -> None:
        if not 0 <= self.anchor < two_discs.PLACES or self.width not in WIDTHS:
            raise ValueError(
                f"a window stands on a place 0..{two_discs.PLACES - 1} and shows one of {tuple(WIDTHS)} items, not {self.anchor!r} and {self.width!r}"
            )

    def prefixes(self) -> tuple[str, ...]:
        return (*PREFIXES, BARE) if self.bare else PREFIXES


@dataclass(frozen=True)
class Bench:
    """What a bench does to the setting (module, Bench): steps[0] for "step", one per sign of TALL for "sign"."""

    kind: str = "none"
    steps: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        wanted = {"none": 0, "skip": 0, "step": 1, "sign": len(TALL)}
        if self.kind not in BENCH_KINDS or len(self.steps) != wanted[self.kind]:
            raise ValueError(f"a bench is one of {BENCH_KINDS} with {wanted} steps, not {self.kind!r} {self.steps!r}")

    def after(self, setting: Setting, sign: str) -> Setting:
        """
        The setting from a word with a bench of a tall sign on.

        Raises:
            ValueError: A sign that no bench has.
        """
        if sign not in TALL:
            raise ValueError(f"a bench has one of {TALL}, not {sign!r}")
        if self.kind == "skip":
            return Setting(setting.turn, not setting.skip)
        if self.kind == "none":
            return setting

        by = self.steps[0] if self.kind == "step" else self.steps[TALL.index(sign)]
        return Setting((setting.turn + by) % two_discs.PLACES, setting.skip)


def bench_sign(written: str) -> str:
    """The tall sign of the first bench of a written word, "" when it has none."""
    found = [(written.find(bench), sign) for bench, sign in BENCHES.items() if bench in written]
    return min(found)[1] if found else ""


def settings_along(start: Setting, signs: list[str], bench: Bench) -> list[Setting]:
    """The setting of every word of a stretch: `signs` has per word the tall sign of its bench or "" (module, Bench)."""
    out, setting = [], start
    for sign in signs:
        if sign:
            setting = bench.after(setting, sign)
        out.append(setting)
    return out


def beats_along(counted: list[bool], first: int, benched: list[bool] | None = None, flips: bool = False) -> list:
    """
    The beat of every word of a line (module, Beats): the counted words take turns from `first`; a word that is not
    counted has None. With `flips` a word with a bench takes the beat the word before it had, and the turns go on
    from there.
    """
    out, beat = [], first
    for at, counts in enumerate(counted):
        if not counts:
            out.append(None)
            continue

        if flips and benched is not None and benched[at]:
            beat = 1 - beat
        out.append(beat)
        beat = 1 - beat
    return out


def tails(signs: two_discs.Signs, skip: bool) -> dict[str, frozenset[int]]:
    """Every tail of an item as the EVA it spells, with the places it is cut at; with `skip` every `o` is left out."""
    found: dict[str, set[int]] = collections.defaultdict(set)
    for at in range(len(signs)):
        piece = "".join(sign for sign in signs[at:] if not (skip and sign == "o"))
        if piece:
            found[piece].add(at)
    return {piece: frozenset(places) for piece, places in found.items()}


class Cipher:
    """
    The two beats on one wheel (module): what each writes under a setting and what a word reads back as.
    write(beat, symbol, setting) and read(beat, word, setting) are the pair; a word read as one symbol is read, as
    several ambiguous, as none not a word of the beat.
    """

    def __init__(
        self,
        discs: two_discs.Discs,
        window: Window | None = None,
        shape: two_discs.Shape = ROW_CUT,
        slack: float = SLACK,
    ) -> None:
        self.discs = discs
        self.window = Window() if window is None else window
        self.shape = shape
        self.slack = slack
        self.standings: dict[int, two_discs.Standing] = {}
        self.tables: dict[tuple[int, Setting], dict[str, frozenset]] = {}

    def standing(self, turn: int) -> two_discs.Standing:
        if turn not in self.standings:
            self.standings[turn] = self.discs.standing(turn, DIAL, slack=self.slack)
        return self.standings[turn]

    def outer(self, setting: Setting) -> dict[str, frozenset[int]]:
        """The words of the outer beat with the letters of the row that write each."""
        if (OUTER, setting) not in self.tables:
            skip = two_discs.Skip("o") if setting.skip else None
            self.tables[(OUTER, setting)] = dict(self.standing(setting.turn).table(self.shape, skip).letters_of)
        return self.tables[(OUTER, setting)]

    def shown(self, turn: int) -> tuple[tuple[int, int, int], ...]:
        """The items in the window at a turn: (ring, how far from the spoke, the place of the item on its ring)."""
        return shown(self.discs, turn, self.window.anchor, self.window.width)

    def inner(self, setting: Setting) -> dict[str, frozenset[Cut]]:
        """The words of the window beat with the cuts that write each."""
        if (WINDOW, setting) not in self.tables:
            found: dict[str, set[Cut]] = collections.defaultdict(set)
            for ring, off, item in self.shown(setting.turn):
                for piece, places in tails(self.discs.items(ring)[item], setting.skip).items():
                    for prefix in self.window.prefixes():
                        found[prefix + piece] |= {Cut(prefix, ring, off, at) for at in places}
            self.tables[(WINDOW, setting)] = {word: frozenset(cuts) for word, cuts in found.items()}
        return self.tables[(WINDOW, setting)]

    def words(self, beat: int, setting: Setting) -> dict[str, frozenset]:
        """
        The table of a beat under a setting: word -> its symbols.

        Raises:
            ValueError: An unknown beat.
        """
        if beat not in BEATS:
            raise ValueError(f"a beat is one of {BEATS}, not {beat!r}")
        return self.outer(setting) if beat == OUTER else self.inner(setting)

    def read(self, beat: int, word: str, setting: Setting) -> frozenset:
        return self.words(beat, setting).get(word, frozenset())

    def write(self, beat: int, symbol, setting: Setting) -> frozenset[str]:
        return frozenset(word for word, symbols in self.words(beat, setting).items() if symbol in symbols)

    def ambiguous(self, beat: int, setting: Setting) -> float:
        """Of the words of a beat's table the share that reads back as more than one symbol."""
        table = self.words(beat, setting)
        return sum(len(symbols) > 1 for symbols in table.values()) / max(1, len(table))


def shown(discs: two_discs.Discs, turn: int, anchor: int, width: int) -> tuple[tuple[int, int, int], ...]:
    """
    The items of rings 3 and 4 that a window of `width` items on the spoke of the place `anchor` shows with the
    inner disc at `turn` (module, Window): (ring, how far from the spoke, the place of the item on its ring).
    """
    degrees = float((discs.place_angles[turn] - discs.dial_angle(DIAL)) % 360)
    spoke = np.array([(discs.place_angles[anchor] - degrees) % 360])
    out = []
    for ring in two_discs.INNER_RINGS:
        crossed = cut.cross_many(discs.layouts[ring], spoke)
        on, left, right = int(crossed.item[0]), int(crossed.left[0]), int(crossed.right[0])
        count = len(discs.atoms[ring])
        gap = on == cut.GAP
        for off in WIDTHS[width]:
            if off == 0 and gap:
                continue
            item = on if off == 0 else ((left - 1 + gap) % count if off < 0 else (right + 1 - gap) % count)
            out.append((ring, off, item))
    return tuple(out)
