"""
f66r read line by line, and the sign of its column beside every line (the note docs/pozorovani/kolo_pouziti_2026-11-04.md,
proposal A): does the setting a program's reading chooses for a line agree with the sign of the column at that line?

Sections  every line of the text of paragraphs is one section of VM2 (reading.page_of): a free setting per line, the key
          shared by the page (the straightener as for paragraphs). His reading through box.sources, unsure "defined".
Column    box.sources.f66r: a row of his paper reading (f66r.paper_rows) holds a sign and a line or not; its sign is the sign of that line.
          172 and 195 are one sign (RemoteFox; the note, part 1), so 195 stands on place 17. Signs off the row of
          seventeen (`sh` twice, `air`) and the two `o` beside rows without text have no line here; 29 lines keep a sign.
          The sign's place: its place in the row (place mod 17 on ring 2, so `p` is place 9 like `f`, 169 place 10).
Measure   a setting aims a beak at a place of ring 2 (steps.Setting.target, 0..67); the line's places are the places mod
          17 of every setting whose table is the table chosen (settings with one table cannot be told apart, the reading
          keeps the first of them). agreement(k) = the lines whose sign's place + k (mod 17) is among the line's places;
          the statistic is the best k. A line not read, or read as drawn (no beak), has no place.
Null      the same places, the column dealt among the 29 lines (a permutation): PERMUTATIONS of them seeded once and the
          same for every program, so a program's p and the family-wise null (the same permutation over every program)
          come from one table, nothing read again.
Pairs     beside it the statistics of the f66r agent's scripts/analysis/f66r/colops.py (4 Nov 2026, blind_v2 5364e91d):
          over pairs of lines with the same sign, `rel` the same step of the beak from the line before (none across an
          empty `o` row or between beaks; mod 68), `o` lines beside an `o` with the same setting, `abs` the same place
          of the row mod 17 (any sign -> place, not only a shift), `rel+o`. colops.statistic is the definition;
          pair_statistics computes it for every dealt column at once (equal to it, tests). Null as hers: all 32 signs
          (`sh`, `air`, `o` too) dealt among the 32 lines, the empty rows staying.
"""

from __future__ import annotations

import functools
from dataclasses import dataclass

import numpy as np

from box import sources
from vm2 import lattices
from box.sources import f66r
from box.control import streams
from bruteforcers.short_programs import steps as st

PAGE = "f66r"
PLACES = st.NP
PERMUTATIONS = 2000
SEED = 6617
ALIASES = {"@195;": "@172;", "@169;": "@169;v"}


@dataclass(frozen=True)
class Line:
    """A line of the text: its locus, its words as chains, the sign of the column beside it and the sign's place."""

    locus: str
    words: list[list[lattices.Chain]]
    sign: str | None
    place: int | None
    after_empty: bool = False


def lines(unsure: str = "defined") -> list[Line]:
    """The lines of f66r's text of paragraphs in order, each with the sign of the column beside it (module)."""
    text = sources.page(PAGE, unsure=unsure)[0]
    signs = signs_by_locus()
    empty = after_empty_rows()
    out = []
    for paragraph in text.paragraphs:
        for line in paragraph:
            locus = line[0].locus
            sign = signs.get(locus)
            words = [lattices.chains_of(w, bench_units=True) for w in line]
            out.append(Line(locus, words, sign, place_of(sign), locus in empty))
    return out


def sections(unsure: str = "defined") -> list[list[list[lattices.Chain]]]:
    """Per line its words: the sections of a reading by lines."""
    return [line.words for line in lines(unsure)]


def section_lines(unsure: str = "defined") -> list[list[int]]:
    """Every word of a section on the section's one line."""
    return [[0] * len(line.words) for line in lines(unsure)]


def signs_by_locus() -> dict[str, str]:
    """
    The sign of the column per locus of a line, from the rows of his paper reading (f66r.paper_rows): a row with a sign takes the next
    sign of the column (his reading of it), a row with text the next line.

    Raises:
        ValueError: The rows hold another number of signs or lines than the column and the text.
    """
    marks = [s.word.variants[0] for s in f66r.column() if s.kind == "sign"]
    loci = [line[0].locus for line in f66r.lines("remotefox")]
    out = {}
    sign_at = locus_at = 0
    for row in f66r.paper_rows():
        sign = None
        if row.sign:
            sign = marks[sign_at]
            sign_at += 1
        if row.text:
            if sign is not None:
                out[loci[locus_at]] = sign
            locus_at += 1
    if sign_at != len(marks) or locus_at != len(loci):
        raise ValueError(
            f"the paper rows: {sign_at} signs and {locus_at} lines, the leaf has {len(marks)} and {len(loci)}"
        )
    return out


def after_empty_rows() -> frozenset[str]:
    """The loci of the lines that follow a paper row with a sign and no text (the two `o`)."""
    loci = [line[0].locus for line in f66r.lines("remotefox")]
    out = set()
    locus_at = 0
    empty_before = False
    for row in f66r.paper_rows():
        if row.text:
            if empty_before:
                out.add(loci[locus_at])
            empty_before = False
            locus_at += 1
        elif row.sign:
            empty_before = True
    return frozenset(out)


@functools.cache
def row_places() -> dict[str, int]:
    """The place (0..16) of every sign of the row of seventeen as the wheel names it, the quarters' `p` included."""
    return {item.text: item.place % PLACES for item in sources.wheel.row()}


def place_of(sign: str | None) -> int | None:
    if sign is None:
        return None
    return row_places().get(ALIASES.get(sign, sign))


@functools.cache
def targets() -> np.ndarray:
    """Per setting the place of ring 2 its beak aims at (0..67), -1 for the wheel as drawn."""
    return np.array([-1 if s.target is None else s.target for s in st.settings()], dtype=np.int64)


def places_of_choice(book: np.ndarray, chosen: list[int]) -> list[list[int] | None]:
    """
    Per section the places mod 17 of every setting whose table is the chosen one; None where the section read nothing.
    Settings beyond st.settings() (none in wave 1) have no place.
    """
    rows = book.reshape(book.shape[0], -1)
    aims = targets()
    out: list[list[int] | None] = []
    for setting in chosen:
        if setting < 0:
            out.append(None)
            continue
        same = np.flatnonzero((rows == rows[setting]).all(1))
        same = same[same < len(aims)]
        out.append(sorted({int(aims[s]) % PLACES for s in same if aims[s] >= 0}))
    return out


def hits(places: list[list[int] | None], signed: list[int]) -> np.ndarray:
    """[lines with a sign, 17]: the line's places as a mask over the 17 places of the row."""
    mask = np.zeros((len(signed), PLACES), dtype=bool)
    for row, at in enumerate(signed):
        if places[at]:
            mask[row, places[at]] = True
    return mask


def agreement(mask: np.ndarray, column: np.ndarray) -> np.ndarray:
    """[..., 17]: per offset k the lines whose sign's place + k is among their places; column [..., lines]."""
    shifted = (column[..., :, None] + np.arange(PLACES)) % PLACES
    lines_index = np.arange(mask.shape[0])[:, None]
    return mask[lines_index, shifted].sum(-2)


@functools.cache
def permutations(n: int, count: int = PERMUTATIONS) -> np.ndarray:
    """[count, n] permutations of the column's lines, seeded once: the same for every program."""
    rng = streams.np_rng(SEED, "column permutations", str(n))
    return np.stack([rng.permutation(n) for _ in range(count)])


@dataclass(frozen=True)
class Agreement:
    """
    A program's agreement with the column: the best count and its offset k, the lines it counts over, the p of the
    column against its permutations, and the best count under every permutation (the family-wise null's material).
    """

    best: int
    k: int
    lines: int
    read: int
    p: float
    null_best: np.ndarray

    @property
    def null_mean(self) -> float:
        return float(self.null_best.mean())


def measure(places: list[list[int] | None], all_lines: list[Line]) -> Agreement:
    """The agreement of one program's places per line with the column of f66r and its null (module)."""
    signed = [k for k, line in enumerate(all_lines) if line.place is not None]
    column = np.array([all_lines[k].place for k in signed], dtype=np.int64)
    mask = hits(places, signed)
    per_k = agreement(mask, column)
    null = agreement(mask, column[permutations(len(signed))]).max(-1)
    best = int(per_k.max())
    return Agreement(
        best=best,
        k=int(per_k.argmax()),
        lines=len(signed),
        read=int(mask.any(1).sum()),
        p=float((1 + (null >= best).sum()) / (1 + len(null))),
        null_best=null,
    )


def null_p_values(null_best: np.ndarray) -> np.ndarray:
    """Per permutation j the p of the column dealt by j against the other permutations (a column dealt is a column)."""
    order = np.sort(null_best)
    at_least = len(null_best) - np.searchsorted(order, null_best, side="left")
    return at_least / len(null_best)


PAIR_STATISTICS = ("rel", "o", "abs", "rel+o")


@dataclass(frozen=True)
class Statistic:
    """One statistic of a program: its value on the column, its p against the dealt columns, the dealt values."""

    value: int
    p: float
    null: np.ndarray


def pair_statistics(settings: list[int], all_lines: list[Line]) -> dict[str, Statistic]:
    """The colops.py statistics (module, Pairs) of the settings chosen per line, each with its p."""
    n = len(all_lines)
    target, beak = beak_coordinates(settings)
    step = np.full(n, -1)
    for k in range(1, n):
        same_beak = beak[k] >= 0 and beak[k] == beak[k - 1]
        if not all_lines[k].after_empty and same_beak and target[k] >= 0 and target[k - 1] >= 0:
            step[k] = (target[k] - target[k - 1]) % st.PLACES
    chosen = np.asarray(settings)
    upper = np.triu(np.ones((n, n), dtype=bool), 1)
    same_step = (step[:, None] == step[None, :]) & (step[:, None] >= 0) & upper
    same_place = (
        (target[:, None] % PLACES == target[None, :] % PLACES) & (target[:, None] >= 0) & (target[None, :] >= 0)
    )
    same_setting = (chosen[:, None] == chosen[None, :]) & (chosen[:, None] >= 0) & upper

    signs = [ALIASES.get(line.sign, line.sign) or "" for line in all_lines]
    names = sorted(set(signs))
    column = np.array([names.index(sign) for sign in signs])
    dealt = np.vstack([column[None, :], column[permutations(n)]])
    is_o = dealt == names.index("o")
    pair = (dealt[:, :, None] == dealt[:, None, :]) & upper
    plain = pair & ~is_o[:, :, None]
    counts = {
        "rel": (plain & same_step).sum((1, 2)),
        "o": (pair & is_o[:, :, None] & same_setting).sum((1, 2)),
        "abs": (plain & same_place & upper).sum((1, 2)),
    }
    counts["rel+o"] = counts["rel"] + counts["o"]
    out = {}
    for name, values in counts.items():
        value, null = int(values[0]), values[1:]
        out[name] = Statistic(value, float((1 + (null >= value).sum()) / (1 + len(null))), null)
    return out


def beak_coordinates(settings: list[int]) -> tuple[np.ndarray, np.ndarray]:
    """Per line the place of ring 2 its setting aims at (0..67) and which beak (an index), -1 where none."""
    known = st.settings()
    beaks = sorted({(s.layout, s.anchor.ring, s.anchor.place) for s in known if s.anchor is not None})
    target = np.full(len(settings), -1)
    beak = np.full(len(settings), -1)
    for k, setting in enumerate(settings):
        if 0 <= setting < len(known) and known[setting].anchor is not None:
            s = known[setting]
            target[k] = s.target
            beak[k] = beaks.index((s.layout, s.anchor.ring, s.anchor.place))
    return target, beak
