"""
Is the `o` inserted before `dy` (`qokeody` against `qokedy`) a SETTING of a stretch of text that every word of the
stretch takes, or only a BATCH of one body written again? The sign, the body, the pairs of words of different and of
the same body, the nulls and the planted texts. Shared by inserted_held.py, inserted_show.py and
test_inserted_common.py.

Sign      a word that ends on a run of `e`, then `d y` (no `o`: 0) or on a run of `e`, `o`, `d y` (with `o`: 1), on
          the units of box.sources, the first reading of a word. Every other word has no sign (-1).
Body      the stem N4 (stem_common) of the word with that `o` taken out: `qokeody`, `qokeeody` and `qokedy` are the
          body `k y`, `cheody` and `chedy` are `ch y`. A body is free when the unit writes it both with and without
          the `o`.
Pairs     two words with the sign, of free bodies, on one page, 1 .. DISTANCES words apart in reading order, by what
          lies between them (one line / a line's break inside a paragraph / a paragraph's break): the table of
          workbench/b0/2026-11-24_meze/meze_line_unit.py as ending_common.py builds it. Two sets, never mixed:
          pairs of DIFFERENT bodies (the main one) and pairs of the SAME body. ending_common's gauge is used as it
          is, with one thing changed: a pair agrees when BOTH words have the `o` (the `o` is rare, "both without"
          would drown it), not when the two are the same.
Values    near            the share of pairs with the `o` in both words, neighbours in one line (distance 1)
          both            the same share at distances 1 .. DISTANCES, every kind of pair (the main value)
          line drop       meze_line_unit.pooled with own_page: one line minus across a line's break at the same
                          distances, of the share over what two words of those bodies drawn from the page would have
          paragraph drop  the same call on distances 1 .. WIDE in steps of STEP words: across a line's break minus
                          across a paragraph's break
          distance fall   the share at 1 .. DISTANCES minus the share at BEYOND .. FAR words on the same page
          either          pairs with the `o` in both words over pairs with the `o` in at least one
Nulls     by the same code (phrase_common.dealt, ending_common.shifted_breaks, ending_common.drops); the bodies stay
          where they are, the `o` is dealt among the words of the same body within the page:
            a   no more held
            n   only among words whose word after in the line has the same body (the main null)
            s   only among words of the same place in the line and the same first unit of the word after
            sn  only among words with the same body before and the same body after (both neighbours)
            b   nothing is dealt: the breaks of lines and paragraphs of every page are shifted along its words; the
                null of the two drops
            c   nothing is dealt: the words of every body of a page keep the order of their `o` and it is turned
                along them by a random number of words of that body (the last comes round to the first). It keeps
                every batch of a body as long as it is and takes away only where the batches of DIFFERENT bodies
                stand against each other. A dealing breaks the batches up, and words clustered in batches spread
                the agreement across bodies wider than a dealing shows.
          p = (1 + nulls >= value) / (1 + draws).
Plants    on the words, bodies and shape of a unit; a word keeps its body and only takes or loses the `o`:
            choice   the `o` of every word is that of a word of null n (a choice per word)
            batch    a choice text, then every (stretch, body) draws "with `o`" at the share of the unit, the bodies
                     of a stretch each on their own: a batch of one body with no tie across bodies
            setting  a choice text, then every stretch draws once for all its bodies
          A word of a batch or a setting takes the draw with `hold`; ERRORS of the words keep the `o` of the choice
          text instead (a local slip). Stretches: a line, two lines of a paragraph, a paragraph.
Merged    what the level N4 merges (stem_common); the first reading of a word.
"""

from __future__ import annotations

import math
import random
import dataclasses

import numpy as np

import edit_common as edit
import stem_common as stems
import ending_common as endings
import phrase_common as phrases
import meze_line_unit as line_unit

LEVEL = "N4"
KINDS = endings.KINDS
DISTANCES = endings.DISTANCES
STEP = endings.STEP
WIDE = endings.WIDE
BEYOND = endings.BEYOND
FAR = endings.FAR
BODIES = ("different", "same")
VALUES = ("near", "both", "line drop", "paragraph drop", "distance fall", "either")
TURNED = "c"
NULLS = (*endings.NULLS, TURNED)
STRETCHES = {"line": 1, "2 lines": 2, "paragraph": 0}
ERRORS = 0.05

Units = tuple[str, ...]


@dataclasses.dataclass(frozen=True)
class BothGauge(endings.Gauge):
    """ending_common's gauge with the agreement of a pair = both words have the `o` (module, Pairs)."""

    def counts(self, long: np.ndarray, wide: bool = False) -> np.ndarray:
        cell = self.wide_cell if wide else self.cell
        kept = cell >= 0
        both = self.both(long)[kept]
        size = len(KINDS) * (DISTANCES + 1)
        columns = [
            np.bincount(cell[kept], weights=both, minlength=size),
            np.bincount(cell[kept], minlength=size),
            np.bincount(cell[kept], weights=both - self.pairs.own[kept], minlength=size),
        ]
        return np.stack(columns, axis=1).reshape(len(KINDS), DISTANCES + 1, 3)

    def both(self, long: np.ndarray) -> np.ndarray:
        return ((long[self.pairs.first] == 1) & (long[self.pairs.second] == 1)).astype(float)

    def values(self, long: np.ndarray) -> np.ndarray:
        """The values of the module docstring in the order of VALUES; nan where there is nothing to count."""
        table = self.counts(long)
        wide = self.counts(long, wide=True)
        neighbours = table[0, 1]
        within = table[:, 1:, :2].sum(axis=(0, 1))
        near = self.cell >= 0
        either = ((long[self.pairs.first[near]] == 1) | (long[self.pairs.second[near]] == 1)).sum()
        return np.array(
            [
                neighbours[0] / neighbours[1] if neighbours[1] else math.nan,
                within[0] / within[1] if within[1] else math.nan,
                line_unit.pooled(table[0], table[1], own_page=True)[0],
                line_unit.pooled(wide[1], wide[2], own_page=True)[0],
                self.distance_fall(long),
                within[0] / either if either else math.nan,
            ]
        )

    def distance_fall(self, long: np.ndarray) -> float:
        kept = self.band >= 0
        agreed = np.bincount(self.band[kept], weights=self.both(long)[kept], minlength=2)
        pairs = np.bincount(self.band[kept], minlength=2)
        if not pairs.all():
            return math.nan
        return float(agreed[0] / pairs[0] - agreed[1] / pairs[1])

    def drop_values(self, long: np.ndarray) -> np.ndarray:
        out = np.full(len(VALUES), math.nan)
        table, wide = self.counts(long), self.counts(long, wide=True)
        out[VALUES.index("line drop")] = line_unit.pooled(table[0], table[1], own_page=True)[0]
        out[VALUES.index("paragraph drop")] = line_unit.pooled(wide[1], wide[2], own_page=True)[0]
        return out


def sign_of(units: Units) -> int:
    """1: the word ends on `e` `o` `d` `y`; 0: on `e` `d` `y`; -1: neither (module, Sign)."""
    if units[-2:] != ("d", "y"):
        return -1
    if units[-3:-2] == ("e",):
        return 0
    return 1 if units[-4:-2] == ("e", "o") else -1


def with_sign(units: Units, inserted: bool) -> Units:
    """
    The word with the `o` before `d y` put in or taken out.

    Raises:
        ValueError: A word without the sign.
    """
    sign = sign_of(units)
    if sign < 0:
        raise ValueError(f"{''.join(units)} does not end on e (o) d y")

    core = units[:-3] if sign else units[:-2]
    return (*core, "o", "d", "y") if inserted else (*core, "d", "y")


def body_of(units: Units) -> Units:
    """The stem N4 of the word with the inserted `o` taken out; of a word without the sign its stem N4."""
    return stems.stem(units if sign_of(units) < 0 else with_sign(units, False), LEVEL)


def field_of(corpus: edit.Corpus) -> endings.Field:
    """
    A corpus as ending_common's Field with the body in the place of the stem, the sign in the place of the ending
    (family 0: the word has the sign; long = the sign) and the groups of the nulls of the module docstring.
    """
    tokens = corpus.tokens
    body = phrases.numbered([body_of(token.units) for token in tokens])
    sign = np.array([sign_of(token.units) for token in tokens])
    family = np.where(sign >= 0, 0, -1)
    line = phrases.numbered([token.line for token in tokens])
    page = phrases.numbered([token.page for token in tokens])
    first = np.array([token.place == 0 for token in tokens])
    last = np.array([token.place == token.length - 1 for token in tokens])
    before = np.where(first, -1, np.concatenate([[-1], body[:-1]]))
    after = np.where(last, -1, np.concatenate([body[1:], [-1]]))
    seam = phrases.numbered(
        ["" if end else following.units[0] for end, following in zip(last, (*tokens[1:], tokens[0]))]
    )
    place = phrases.numbered([edit.place_class(token) for token in tokens])
    held = {"a": [], "n": [after + 1], "s": [place, seam], "sn": [before + 1, after + 1]}
    return endings.Field(
        name=corpus.name,
        tokens=tokens,
        stem=body,
        family=family,
        long=sign,
        free=endings.free_words(body, family, sign),
        page=page,
        paragraph=phrases.numbered([token.paragraph for token in tokens]),
        line=line,
        edge=first | last,
        first_line=np.array([token.first_line for token in tokens]),
        groups={
            null: phrases.compact_columns(np.stack([page, body, family + 1, *columns], axis=1))
            for null, columns in held.items()
        },
    )


def usable_words(field: endings.Field, skip: str = "nothing") -> np.ndarray:
    """The words the pairs are made of: words with the sign, of free bodies, without what `skip` leaves out."""
    return endings.usable_words(field, "y", skip)


def pairs_of(field: endings.Field, bodies: str, distances: int, skip: str = "nothing") -> endings.Pairs:
    """
    The pairs of usable words on a page, 1 .. `distances` words apart, of different bodies or of the same body.

    Args:
        field: The unit (field_of).
        bodies: "different" or "same".
        distances: The largest distance.
        skip: As ending_common.pairs_of ("edge words", "first lines"); the distances are counted with them.

    Raises:
        ValueError: `bodies` that is none of BODIES.
    """
    if bodies not in BODIES:
        raise ValueError(f"unknown bodies {bodies!r}: one of {', '.join(BODIES)}")

    usable = usable_words(field, skip)
    found = []
    for distance in range(1, distances + 1):
        same = field.stem[:-distance] == field.stem[distance:]
        first = np.flatnonzero(
            usable[:-distance]
            & usable[distance:]
            & (same if bodies == "same" else ~same)
            & (field.page[:-distance] == field.page[distance:])
        )
        found.append((first, first + distance, np.full(len(first), distance)))
    first, second, distance = (np.concatenate(column) for column in zip(*found))
    breaks = field.line[second] - field.line[first]
    crossed = field.paragraph[second] != field.paragraph[first]
    kind = np.where(breaks == 0, 0, np.where(crossed, 2, 1))
    return endings.Pairs(first, second, distance, kind, breaks, crossed, own_both(field, usable, first, second))


def own_both(field: endings.Field, usable: np.ndarray, first: np.ndarray, second: np.ndarray) -> np.ndarray:
    """Per pair the chance that two usable words of its two bodies drawn from its page both have the `o`."""
    key = phrases.compact_columns(np.stack([field.page, field.stem], axis=1))
    size = np.bincount(key[usable], minlength=key.max() + 1).astype(float)
    with_o = np.bincount(key[usable], weights=field.long[usable], minlength=key.max() + 1)
    share = np.divide(with_o, size, out=np.zeros_like(size), where=size > 0)
    again = np.divide(with_o * (with_o - 1), size * (size - 1), out=np.zeros_like(size), where=size > 1)
    return np.where(key[first] == key[second], again[key[first]], share[key[first]] * share[key[second]])


def gauge_of(field: endings.Field, bodies: str, skip: str = "nothing") -> BothGauge:
    pairs = pairs_of(field, bodies, FAR, skip)
    distance = pairs.distance
    nothing = np.zeros(0, dtype=np.int64)
    return BothGauge(
        field=field,
        pairs=pairs,
        cell=endings.cells(pairs.kind, distance, 1),
        wide_cell=endings.cells(pairs.kind, distance, STEP),
        band=np.where(distance <= DISTANCES, 0, np.where(distance >= BEYOND, 1, -1)),
        members={segment: nothing for segment in endings.SEGMENTS},
        owner={segment: nothing for segment in endings.SEGMENTS},
    )


def measured(gauge: BothGauge, nulls: tuple[str, ...], draws: int, rng: np.random.Generator) -> dict[str, float]:
    """
    Every value of the gauge, per null of dealing (and null c of turning) its mean, spread and p over `draws`
    draws, and the two drops over `draws` shifts of the breaks (null b). ending_common.measured with the values of
    this module.
    """
    field = gauge.field
    value = gauge.values(field.long)
    out = dict(zip(VALUES, value.tolist()))
    for null in nulls:
        found = np.array([gauge.values(field.long[drawn(field, null, rng)]) for _ in range(draws)])
        for k, name in enumerate(VALUES):
            out[f"{name} mean {null}"] = float(found[:, k].mean())
            out[f"{name} sd {null}"] = float(found[:, k].std(ddof=1))
            out[f"{name} p {null}"] = math.nan if math.isnan(value[k]) else phrases.p_value(value[k], found[:, k])
        out[f"movable {null}"] = endings.movable(gauge, field.groups["a" if null == TURNED else null])
    shifted = np.array(
        [gauge.with_breaks(*endings.shifted_breaks(field, rng)).drop_values(field.long) for _ in range(draws)]
    )
    for name in ("line drop", "paragraph drop"):
        k = VALUES.index(name)
        out[f"{name} mean b"] = float(np.nanmean(shifted[:, k]))
        out[f"{name} sd b"] = float(np.nanstd(shifted[:, k], ddof=1))
        out[f"{name} p b"] = math.nan if math.isnan(value[k]) else phrases.p_value(value[k], shifted[:, k])
    out["drops b"], out["drops p b"] = endings.drops(value, shifted)
    return out


def drawn(field: endings.Field, null: str, rng: np.random.Generator) -> np.ndarray:
    """Per word the word whose `o` it takes in one draw of a null of NULLS."""
    if null == TURNED:
        return turned(field.groups["a"], rng)
    return phrases.dealt(field.groups[null], rng)


def turned(group: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """
    Per word the word of its group whose `o` it takes when the words of every group, in the order of the text, are
    turned by a random number of places (module, null c). The counterpart of phrase_common.dealt.
    """
    order = np.argsort(group, kind="stable")
    sizes = np.bincount(group)
    starts = np.concatenate([[0], np.cumsum(sizes)[:-1]])
    of_group = group[order]
    by = rng.integers(0, sizes)[of_group]
    out = np.empty(len(group), dtype=np.int64)
    out[order] = order[starts[of_group] + (np.arange(len(group)) - starts[of_group] + by) % sizes[of_group]]
    return out


def sizes(gauge: BothGauge) -> dict[str, int]:
    """How much the gauge has to count with: pairs by kind, and the pairs with the `o` in one word at least."""
    near = gauge.cell >= 0
    long, pairs = gauge.field.long, gauge.pairs
    out = {f"pairs {kind}": int((near & (pairs.kind == k)).sum()) for k, kind in enumerate(KINDS)}
    out["pairs"] = int(near.sum())
    out["pairs beyond"] = int((gauge.band == 1).sum())
    out["pairs with o"] = int((near & ((long[pairs.first] == 1) | (long[pairs.second] == 1))).sum())
    out["pairs both o"] = int((near & (long[pairs.first] == 1) & (long[pairs.second] == 1)).sum())
    return out


def share_of_sign(corpus: edit.Corpus) -> float:
    signs = [sign_of(token.units) for token in corpus.tokens]
    return sum(sign == 1 for sign in signs) / max(1, sum(sign >= 0 for sign in signs))


def choice(name: str, shape: edit.Corpus, rng: random.Random) -> edit.Corpus:
    """The `o` of every word with the sign is that of a word of null n (module, Plants, choice)."""
    field = field_of(shape)
    source = phrases.dealt(field.groups["n"], np.random.default_rng(rng.getrandbits(64)))
    words = [
        token.units if sign < 0 else with_sign(token.units, bool(sign))
        for token, sign in zip(shape.tokens, field.long[source].tolist())
    ]
    return phrases.rewritten(name, shape, words)


def stretch_keys(corpus: edit.Corpus, stretch: str) -> list[tuple]:
    """
    Per word the stretch it stands in: its line, a run of two lines of its paragraph, or its paragraph.

    Raises:
        ValueError: A stretch that is none of STRETCHES.
    """
    if stretch not in STRETCHES:
        raise ValueError(f"unknown stretch {stretch!r}: one of {', '.join(STRETCHES)}")

    lines = STRETCHES[stretch]
    opened: dict[int, int] = {}
    out = []
    for token in corpus.tokens:
        number = token.line - opened.setdefault(token.paragraph, token.line)
        out.append((token.paragraph, number // lines) if lines else (token.paragraph,))
    return out


def held(name: str, shape: edit.Corpus, stretch: str, hold: float, across: bool, rng: random.Random) -> edit.Corpus:
    """
    A setting (`across`: one draw per stretch for all its bodies) or a batch (one draw per stretch and body) on a
    choice text (module, Plants).
    """
    base = choice(name, shape, rng)
    share = share_of_sign(shape)
    drawn: dict[tuple, bool] = {}
    words = []
    for token, key in zip(base.tokens, stretch_keys(base, stretch)):
        if sign_of(token.units) < 0:
            words.append(token.units)
            continue

        wanted = drawn.setdefault(key if across else (*key, body_of(token.units)), rng.random() < share)
        if rng.random() < ERRORS or rng.random() >= hold:
            words.append(token.units)
            continue

        words.append(with_sign(token.units, wanted))
    return phrases.rewritten(name, shape, words)
