"""
Is the ENDING of a word (`dy` against `y`) a choice made word by word, or a setting held along a stretch of text and
switched by a jump? The pairs of words of the same stem, their agreement by distance and by the break between them,
the nulls and the planted texts. Shared by ending_held.py, ending_show.py and test_ending_common.py.

Word      (stem, ending) by stem_common and edit_common (imported, not written again), the first reading of a word
          of box.sources. Two families of endings, never mixed: `y` (the stem ends on `y`: short `y`, long `dy`) and
          `ain` (short `ain`, long `aiin`). A stem is free when the unit writes it with both endings of its family.
Pairs     two words of the same free stem on one page, 1 .. DISTANCES words apart in reading order, by what lies
          between them: one line / a line's break inside a paragraph / a paragraph's break. This is the table of
          workbench/b0/2026-11-24_meze/meze_line_unit.py (the tool of I394) with the stem as a condition; its
          `pooled` is called as it is. What that tool lacks is added here: the condition of the stem, nulls by
          dealing, and the fall with distance inside one class of breaks.
Values    near            the share of pairs with the same ending, neighbours in one line (distance 1)
          hold            the same share at distances 2 .. DISTANCES, every kind of pair
          line drop       meze_line_unit.pooled with own_page: one line minus across a line's break, at the same
                          distances, of the agreement over what two words of that stem drawn from the page would
                          have (pairs in a line and pairs across a break are not of the same stems)
          paragraph drop  the same call on distances 1 .. WIDE in steps of STEP words (pairs across a paragraph's
                          break are few within DISTANCES): across a line's break minus across a paragraph's break
          distance fall   the share at distances 2 .. DISTANCES minus the share at BEYOND .. FAR words on the same
                          page: what is held is local. It does not tell a jump from a drift; the drops do (a jump
                          at a line's or a paragraph's start drops there at the same distance, a drift does not).
          drops           the two drops as one test: the larger of them in spreads of the null over its mean
          unanimous       of the groups of LEAST words or more of one free stem in a line / paragraph / page, the
                          share written with one ending only
Nulls     by the same code, the stems stay where they are, the endings are dealt among the words of the same stem
          within the page:
            a   no more held
            n   only among words whose word after in the line has the same stem (I414: the ending goes with the
                stem after); the verdict is read over this one
            s   only among words of the same place in the line (first / last / inside / only) and the same first
                unit of the word after (the seam)
            sn  only among words with the same stem before and the same stem after
            b   nothing is dealt: the breaks of lines and paragraphs of every page are shifted along its words by
                a random number of words (the words and their endings stay). It keeps whatever is held and takes
                away only where the breaks stand, so it is the null of the two drops: values clustered by a hold
                spread a drop wider than a dealing of endings shows.
          p = (1 + nulls >= value) / (1 + draws).
Plants    on the words, stems and shape of a unit; the stems stay, a word is rewritten as a word of the unit with
          its stem and the wanted ending:
            choice   every word takes a word of null n (a choice per word that goes with the stem after), then with
                     `repeat` the length of the ending of the word before in the line (I413)
            jump     every stretch (a line, three lines of a paragraph, a paragraph) draws long or short; a word
                     takes it with `hold`, else a random word of its stem
            hidden   as jump, but the stretches are runs of words of random length that do not see the lines
            drift    the share of the long ending walks along the words of the page (a stationary walk of the logit
                     with a memory of `length` words and spread `spread`) around the share of the stem
          ERRORS of the words of jump, hidden and drift are a random word of the stem instead (a local slip).
Merged    what the level merges (stem_common); the first reading of a word; `f` / `p` is in the stem.
"""

from __future__ import annotations

import math
import random
import itertools
import collections
import dataclasses
from dataclasses import dataclass

import numpy as np

import edit_common as edit
import stem_common as stems
import phrase_common as phrases
import meze_line_unit as line_unit

FAMILIES = {"y": ("y", "dy"), "ain": ("ain", "aiin")}
KINDS = line_unit.KINDS
DISTANCES = line_unit.DISTANCES
STEP = 3
WIDE = STEP * DISTANCES
BEYOND = 21
FAR = 60
LEAST = 5
SKIPS = ("nothing", "edge words", "first lines")
SEGMENTS = ("line", "paragraph", "page")
VALUES = ("near", "hold", "line drop", "paragraph drop", "distance fall", *(f"unanimous {s}" for s in SEGMENTS))
NULLS = ("a", "n", "s", "sn")
STRETCHES = ("line", "3 lines", "paragraph")
ERRORS = 0.05


@dataclass(frozen=True)
class Field:
    """
    The words of a unit as arrays, one row per word in the order of the text.

    family = the number of the family of the ending in FAMILIES (-1: none); long = 1 the long ending, 0 the short
    one (-1: none); free = the stem has both endings of the family in the unit; groups = per null the number of
    the group the word is dealt in.
    """

    name: str
    tokens: tuple[edit.Token, ...]
    stem: np.ndarray
    family: np.ndarray
    long: np.ndarray
    free: np.ndarray
    page: np.ndarray
    paragraph: np.ndarray
    line: np.ndarray
    edge: np.ndarray
    first_line: np.ndarray
    groups: dict[str, np.ndarray]


@dataclass(frozen=True)
class Pairs:
    """
    Pairs of words of the same free stem on a page: the two words, the words between them plus one, the kind
    (index in KINDS), the line breaks between them, whether a paragraph's break is among those, and the agreement
    two words of that stem drawn from the page would have.
    """

    first: np.ndarray
    second: np.ndarray
    distance: np.ndarray
    kind: np.ndarray
    breaks: np.ndarray
    crossed: np.ndarray
    own: np.ndarray


@dataclass(frozen=True)
class Gauge:
    """Everything of a field and a family that does not change when the endings are dealt."""

    field: Field
    pairs: Pairs
    cell: np.ndarray
    wide_cell: np.ndarray
    band: np.ndarray
    members: dict[str, np.ndarray]
    owner: dict[str, np.ndarray]

    def counts(self, long: np.ndarray, wide: bool = False) -> np.ndarray:
        """
        meze_line_unit's table: [kind][distance] = (pairs with the same ending, pairs, agreement over the page's own).

        Args:
            long: Per word the length of its ending (the text as written, or a dealing).
            wide: Distances 1 .. WIDE in steps of STEP words instead of 1 .. DISTANCES.
        """
        cell = self.wide_cell if wide else self.cell
        kept = cell >= 0
        same = (long[self.pairs.first[kept]] == long[self.pairs.second[kept]]).astype(float)
        size = len(KINDS) * (DISTANCES + 1)
        columns = [
            np.bincount(cell[kept], weights=same, minlength=size),
            np.bincount(cell[kept], minlength=size),
            np.bincount(cell[kept], weights=same - self.pairs.own[kept], minlength=size),
        ]
        return np.stack(columns, axis=1).reshape(len(KINDS), DISTANCES + 1, 3)

    def values(self, long: np.ndarray) -> np.ndarray:
        """The values of the module docstring in the order of VALUES; nan where there is nothing to count."""
        table = self.counts(long)
        wide = self.counts(long, wide=True)
        neighbours = table[0, 1]
        beyond = table[:, 2:, :2].sum(axis=(0, 1))
        out = [
            neighbours[0] / neighbours[1] if neighbours[1] else math.nan,
            beyond[0] / beyond[1] if beyond[1] else math.nan,
            line_unit.pooled(table[0], table[1], own_page=True)[0],
            line_unit.pooled(wide[1], wide[2], own_page=True)[0],
            self.distance_fall(long),
        ]
        return np.array([*out, *(self.unanimous(segment, long) for segment in SEGMENTS)])

    def distance_fall(self, long: np.ndarray) -> float:
        kept = self.band >= 0
        same = (long[self.pairs.first[kept]] == long[self.pairs.second[kept]]).astype(float)
        agreed = np.bincount(self.band[kept], weights=same, minlength=2)
        pairs = np.bincount(self.band[kept], minlength=2)
        if not pairs.all():
            return math.nan
        return float(agreed[0] / pairs[0] - agreed[1] / pairs[1])

    def with_breaks(self, line: np.ndarray, paragraph: np.ndarray) -> Gauge:
        """The gauge with the lines and paragraphs of the words numbered anew (the pairs stay)."""
        pairs = self.pairs
        breaks = line[pairs.second] - line[pairs.first]
        crossed = paragraph[pairs.second] != paragraph[pairs.first]
        kind = np.where(breaks == 0, 0, np.where(crossed, 2, 1))
        return dataclasses.replace(
            self,
            pairs=dataclasses.replace(pairs, kind=kind, breaks=breaks, crossed=crossed),
            cell=cells(kind, pairs.distance, 1),
            wide_cell=cells(kind, pairs.distance, STEP),
        )

    def drop_values(self, long: np.ndarray) -> np.ndarray:
        """The line drop and the paragraph drop alone, at the places of VALUES (nan elsewhere)."""
        out = np.full(len(VALUES), math.nan)
        table, wide = self.counts(long), self.counts(long, wide=True)
        out[VALUES.index("line drop")] = line_unit.pooled(table[0], table[1], own_page=True)[0]
        out[VALUES.index("paragraph drop")] = line_unit.pooled(wide[1], wide[2], own_page=True)[0]
        return out

    def unanimous(self, segment: str, long: np.ndarray) -> float:
        members, owner = self.members[segment], self.owner[segment]
        if not len(members):
            return math.nan

        size = np.bincount(owner)
        longs = np.bincount(owner, weights=long[members])
        return float(((longs == 0) | (longs == size)).mean())


def field_of(corpus: edit.Corpus, level: str) -> Field:
    """
    A corpus of edit_common as arrays.

    Args:
        corpus: The text.
        level: The level of the stem (stem_common.LEVELS).
    """
    tokens = corpus.tokens
    stem = phrases.numbered([stems.stem(token.units, level) for token in tokens])
    family = np.array([family_of(token) for token in tokens])
    long = np.array([length_of(token) for token in tokens])
    line = phrases.numbered([token.line for token in tokens])
    page = phrases.numbered([token.page for token in tokens])
    first = np.array([token.place == 0 for token in tokens])
    last = np.array([token.place == token.length - 1 for token in tokens])
    before = np.where(first, -1, np.concatenate([[-1], stem[:-1]]))
    after = np.where(last, -1, np.concatenate([stem[1:], [-1]]))
    seam = phrases.numbered(
        ["" if end else following.units[0] for end, following in zip(last, (*tokens[1:], tokens[0]))]
    )
    place = phrases.numbered([edit.place_class(token) for token in tokens])
    held = {"a": [], "n": [after + 1], "s": [place, seam], "sn": [before + 1, after + 1]}
    return Field(
        name=corpus.name,
        tokens=tokens,
        stem=stem,
        family=family,
        long=long,
        free=free_words(stem, family, long),
        page=page,
        paragraph=phrases.numbered([token.paragraph for token in tokens]),
        line=line,
        edge=first | last,
        first_line=np.array([token.first_line for token in tokens]),
        groups={
            null: phrases.compact_columns(np.stack([page, stem, family + 1, *columns], axis=1))
            for null, columns in held.items()
        },
    )


def family_of(token: edit.Token) -> int:
    return next((k for k, endings in enumerate(FAMILIES.values()) if token.parts[2] in endings), -1)


def length_of(token: edit.Token) -> int:
    return next((endings.index(token.parts[2]) for endings in FAMILIES.values() if token.parts[2] in endings), -1)


def free_words(stem: np.ndarray, family: np.ndarray, long: np.ndarray) -> np.ndarray:
    """Per word: its stem is written with both endings of the family of the word."""
    seen = collections.defaultdict(set)
    for s, f, length in zip(stem.tolist(), family.tolist(), long.tolist()):
        seen[s, f].add(length)
    return np.array([f >= 0 and len(seen[s, f]) == 2 for s, f in zip(stem.tolist(), family.tolist())], dtype=bool)


def usable_words(field: Field, family: str, skip: str = "nothing") -> np.ndarray:
    """
    The words the pairs are made of: free stems of the family, without what `skip` leaves out.

    Raises:
        ValueError: A skip that is none of SKIPS.
    """
    if skip not in SKIPS:
        raise ValueError(f"unknown skip {skip!r}: one of {', '.join(SKIPS)}")

    usable = field.free & (field.family == list(FAMILIES).index(family))
    left_out = {"nothing": np.zeros(len(usable), dtype=bool), "edge words": field.edge, "first lines": field.first_line}
    return usable & ~left_out[skip]


def pairs_of(field: Field, family: str, distances: int, skip: str = "nothing") -> Pairs:
    """
    The pairs of words of one free stem of a family on a page, 1 .. `distances` words apart (module, Pairs).

    Args:
        field: The unit.
        family: A key of FAMILIES.
        distances: The largest distance.
        skip: "edge words": the first and the last word of every line are left out of the pairs; "first lines":
            the first lines of paragraphs are. The distances are counted with them.
    """
    usable = usable_words(field, family, skip)
    found = []
    for distance in range(1, distances + 1):
        first = np.flatnonzero(
            usable[:-distance]
            & usable[distance:]
            & (field.stem[:-distance] == field.stem[distance:])
            & (field.page[:-distance] == field.page[distance:])
        )
        found.append((first, first + distance, np.full(len(first), distance)))
    first, second, distance = (np.concatenate(column) for column in zip(*found))
    breaks = field.line[second] - field.line[first]
    crossed = field.paragraph[second] != field.paragraph[first]
    kind = np.where(breaks == 0, 0, np.where(crossed, 2, 1))
    return Pairs(first, second, distance, kind, breaks, crossed, own_agreement(field, usable)[first])


def own_agreement(field: Field, usable: np.ndarray) -> np.ndarray:
    """Per word the agreement of two usable words of its stem drawn from its page (0 when it is alone)."""
    key = phrases.compact_columns(np.stack([field.page, field.stem], axis=1))
    size = np.bincount(key[usable], minlength=key.max() + 1).astype(float)
    longs = np.bincount(key[usable], weights=field.long[usable], minlength=key.max() + 1)
    shorts = size - longs
    drawn = np.divide(
        longs * (longs - 1) + shorts * (shorts - 1), size * (size - 1), out=np.zeros_like(size), where=size > 1
    )
    return drawn[key]


def gauge_of(field: Field, family: str, skip: str = "nothing") -> Gauge:
    pairs = pairs_of(field, family, FAR, skip)
    distance = pairs.distance
    members, owner = {}, {}
    for segment in SEGMENTS:
        members[segment], owner[segment] = segment_groups(field, family, segment)
    return Gauge(
        field=field,
        pairs=pairs,
        cell=cells(pairs.kind, distance, 1),
        wide_cell=cells(pairs.kind, distance, STEP),
        band=np.where((distance >= 2) & (distance <= DISTANCES), 0, np.where(distance >= BEYOND, 1, -1)),
        members=members,
        owner=owner,
    )


def cells(kind: np.ndarray, distance: np.ndarray, step: int) -> np.ndarray:
    """Per pair its cell of meze_line_unit's table with distances in steps of `step` (-1: beyond the table)."""
    return np.where(distance <= step * DISTANCES, kind * (DISTANCES + 1) + (distance + step - 1) // step, -1)


def shifted_breaks(field: Field, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """
    The lines and paragraphs of the words with the breaks of every page shifted along its words (module, null b).

    Returns:
        Per word the number of its line and of its paragraph after the shift; a line cut by the end of the page is
        two lines.
    """
    edges = np.flatnonzero(np.concatenate([[True], field.page[1:] != field.page[:-1], [True]]))
    line, paragraph = field.line.copy(), field.paragraph.copy()
    for start, end in itertools.pairwise(edges.tolist()):
        if end - start < 2:
            continue
        by = int(rng.integers(1, end - start))
        line[start:end] = np.roll(field.line[start:end], by)
        paragraph[start:end] = np.roll(field.paragraph[start:end], by)
    opens = np.concatenate([[True], (line[1:] != line[:-1]) | (field.page[1:] != field.page[:-1])])
    turns = np.concatenate([[True], (paragraph[1:] != paragraph[:-1]) | (field.page[1:] != field.page[:-1])])
    return np.cumsum(opens), np.cumsum(turns)


def segment_groups(field: Field, family: str, segment: str, least: int = LEAST) -> tuple[np.ndarray, np.ndarray]:
    """
    The groups of `least` words or more of one free stem of a family in one segment (module, unanimous).

    Returns:
        The words in such groups and per word the number of its group.
    """
    usable = np.flatnonzero(field.free & (field.family == list(FAMILIES).index(family)))
    where = {"line": field.line, "paragraph": field.paragraph, "page": field.page}[segment]
    if not len(usable):
        return usable, usable

    key = phrases.compact_columns(np.stack([where[usable], field.stem[usable]], axis=1))
    kept = np.bincount(key)[key] >= least
    return usable[kept], phrases.compact(key[kept]) if kept.any() else key[kept]


def stem_group_count(field: Field, segment: str, least: int = LEAST) -> tuple[int, int]:
    """
    How many segments have `least` words or more of one stem, and how many (segment, stem) groups that is. Stems
    only: no ending is looked at.
    """
    where = {"line": field.line, "paragraph": field.paragraph, "page": field.page}[segment]
    key = phrases.compact_columns(np.stack([where, field.stem], axis=1))
    big = np.bincount(key)[key] >= least
    return len(set(where[big].tolist())), len(set(key[big].tolist()))


def measured(gauge: Gauge, nulls: tuple[str, ...], draws: int, rng: np.random.Generator) -> dict[str, float]:
    """
    Every value of the gauge, per null of dealing its mean, spread and p over `draws` dealings, and the two drops
    over `draws` shifts of the breaks (null b).
    """
    field = gauge.field
    value = gauge.values(field.long)
    out = dict(zip(VALUES, value.tolist()))
    for null in nulls:
        group = field.groups[null]
        found = np.array([gauge.values(field.long[phrases.dealt(group, rng)]) for _ in range(draws)])
        for k, name in enumerate(VALUES):
            out[f"{name} mean {null}"] = float(found[:, k].mean())
            out[f"{name} sd {null}"] = float(found[:, k].std(ddof=1))
            out[f"{name} p {null}"] = math.nan if math.isnan(value[k]) else phrases.p_value(value[k], found[:, k])
        out[f"drops {null}"], out[f"drops p {null}"] = drops(value, found)
        out[f"movable {null}"] = movable(gauge, group)
    shifted = np.array([gauge.with_breaks(*shifted_breaks(field, rng)).drop_values(field.long) for _ in range(draws)])
    for name in ("line drop", "paragraph drop"):
        k = VALUES.index(name)
        out[f"{name} mean b"] = float(np.nanmean(shifted[:, k]))
        out[f"{name} sd b"] = float(np.nanstd(shifted[:, k], ddof=1))
        out[f"{name} p b"] = math.nan if math.isnan(value[k]) else phrases.p_value(value[k], shifted[:, k])
    out["drops b"], out["drops p b"] = drops(value, shifted)
    return out


def drops(value: np.ndarray, dealt: np.ndarray) -> tuple[float, float]:
    """
    The two drops as one test: the larger of the line drop and the paragraph drop, each in spreads of the null over
    its mean, and its p among the same number of the dealings (a drop that cannot be counted is left out).
    """
    columns = [VALUES.index("line drop"), VALUES.index("paragraph drop")]
    mean = np.nanmean(dealt[:, columns], axis=0)
    spread = np.nanstd(dealt[:, columns], axis=0, ddof=1)
    counted = ~np.isnan(value[columns]) & (spread > 0)
    if not counted.any():
        return math.nan, math.nan

    largest = lambda rows: np.nanmax(
        ((rows[..., columns] - mean) / np.where(spread > 0, spread, np.nan))[..., counted], axis=-1
    )
    return float(largest(value)), phrases.p_value(float(largest(value)), largest(dealt))


def movable(gauge: Gauge, group: np.ndarray) -> float:
    """The share of the words of the pairs that have another word of their group to change with."""
    near = gauge.cell >= 0
    words = np.concatenate([gauge.pairs.first[near], gauge.pairs.second[near]])
    return float((np.bincount(group)[group][words] > 1).mean()) if len(words) else math.nan


def sizes(gauge: Gauge) -> dict[str, int]:
    """How much the gauge has to count with: pairs by kind, groups of LEAST by segment."""
    near, wide = gauge.cell >= 0, gauge.wide_cell >= 0
    out = {f"pairs {kind}": int((near & (gauge.pairs.kind == k)).sum()) for k, kind in enumerate(KINDS)}
    out.update({f"pairs wide {kind}": int((wide & (gauge.pairs.kind == k)).sum()) for k, kind in enumerate(KINDS)})
    out["pairs"] = int(near.sum())
    out["pairs beyond"] = int((gauge.band == 1).sum())
    for segment in SEGMENTS:
        out[f"groups {segment}"] = len(set(gauge.owner[segment].tolist()))
    return out


def words_by(corpus: edit.Corpus) -> tuple[dict, dict]:
    """The words of a unit by stem N4, and by (stem N4, ending)."""
    of_stem, of_ending = collections.defaultdict(list), collections.defaultdict(list)
    for token in corpus.tokens:
        of_stem[token.stem].append(token.units)
        of_ending[token.stem, token.parts[2]].append(token.units)
    return of_stem, of_ending


def with_length(token: edit.Token, long: bool, of_ending: dict, rng: random.Random) -> edit.Units:
    """The word as a word of its stem with the long or the short ending of its family; itself when the unit has none."""
    family = family_of(token)
    if family < 0:
        return token.units

    found = of_ending.get((token.stem, list(FAMILIES.values())[family][long]))
    return rng.choice(found) if found else token.units


def long_share(corpus: edit.Corpus) -> float:
    lengths = [length_of(token) for token in corpus.tokens]
    return sum(found == 1 for found in lengths) / max(1, sum(found >= 0 for found in lengths))


def choice(name: str, shape: edit.Corpus, repeat: float, rng: random.Random) -> edit.Corpus:
    """A choice per word that goes with the stem after, and the ending of the word before repeated with `repeat`."""
    field = field_of(shape, edit.LEVEL)
    source = phrases.dealt(field.groups["n"], np.random.default_rng(rng.getrandbits(64)))
    words = [shape.tokens[at].units for at in source.tolist()]
    _, of_ending = words_by(shape)
    before = None
    for at, token in enumerate(shape.tokens):
        mine = edit.token_of(words[at], "", "", 0, 0, 0, 1, False, "")
        if token.place and family_of(mine) >= 0 and family_of(before) == family_of(mine) and rng.random() < repeat:
            words[at] = with_length(mine, bool(length_of(before)), of_ending, rng)
            mine = edit.token_of(words[at], "", "", 0, 0, 0, 1, False, "")
        before = mine
    return phrases.rewritten(name, shape, words)


def stretch_keys(corpus: edit.Corpus, stretch: str) -> list[tuple]:
    """
    Per word the stretch it stands in (module, Plants, jump).

    Raises:
        ValueError: A stretch that is none of STRETCHES.
    """
    if stretch not in STRETCHES:
        raise ValueError(f"unknown stretch {stretch!r}: one of {', '.join(STRETCHES)}")

    opened: dict[int, int] = {}
    out = []
    for token in corpus.tokens:
        number = token.line - opened.setdefault(token.paragraph, token.line)
        out.append(
            {"line": (token.line,), "3 lines": (token.paragraph, number // 3), "paragraph": (token.paragraph,)}[stretch]
        )
    return out


def hidden_keys(corpus: edit.Corpus, length: float, rng: random.Random) -> list[tuple]:
    """Per word a stretch that ends after every word with 1 / length and at the end of the page."""
    out, number, page = [], 0, None
    for token in corpus.tokens:
        if token.page != page or rng.random() < 1 / length:
            number, page = number + 1, token.page
        out.append((number,))
    return out


def jump(name: str, shape: edit.Corpus, keys: list[tuple], hold: float, rng: random.Random) -> edit.Corpus:
    """Every stretch of `keys` draws long or short; a word takes it with `hold` (module, Plants, jump)."""
    of_stem, of_ending = words_by(shape)
    share = long_share(shape)
    setting: dict[tuple, bool] = {}
    words = []
    for token, key in zip(shape.tokens, keys):
        wanted = setting.setdefault(key, rng.random() < share)
        if rng.random() < ERRORS or rng.random() >= hold:
            words.append(rng.choice(of_stem[token.stem]))
            continue

        words.append(with_length(token, wanted, of_ending, rng))
    return phrases.rewritten(name, shape, words)


def drift(name: str, shape: edit.Corpus, length: float, spread: float, rng: random.Random) -> edit.Corpus:
    """The share of the long ending walks along the words of the page (module, Plants, drift)."""
    of_stem, of_ending = words_by(shape)
    kept = math.exp(-1 / length)
    centre = {}
    for stem, found in of_stem.items():
        lengths = [length_of(edit.token_of(units, "", "", 0, 0, 0, 1, False, "")) for units in found]
        share = min(0.98, max(0.02, sum(k == 1 for k in lengths) / max(1, sum(k >= 0 for k in lengths))))
        centre[stem] = math.log(share / (1 - share))
    words, page, walk = [], None, 0.0
    for token in shape.tokens:
        if token.page != page:
            page, walk = token.page, rng.gauss(0, spread)
        else:
            walk = kept * walk + math.sqrt(1 - kept * kept) * rng.gauss(0, spread)
        if rng.random() < ERRORS:
            words.append(rng.choice(of_stem[token.stem]))
            continue

        long = rng.random() < 1 / (1 + math.exp(-(centre[token.stem] + walk)))
        words.append(with_length(token, long, of_ending, rng))
    return phrases.rewritten(name, shape, words)


def every_nth_page(corpus: edit.Corpus, step: int) -> edit.Corpus:
    """The text of every `step`-th page of the corpus."""
    pages = list(dict.fromkeys(token.page for token in corpus.tokens))[::step]
    return edit.Corpus(corpus.name, corpus.components, tuple(token for token in corpus.tokens if token.page in pages))


def runs_of_ending(field: Field, family: str) -> list[list[int]]:
    """
    Per page and free stem of the family its words in reading order, cut where the ending changes.

    Returns:
        The runs, each the words of one stem on one page that follow each other with the same ending.
    """
    usable = np.flatnonzero(field.free & (field.family == list(FAMILIES).index(family)))
    chains = collections.defaultdict(list)
    for at in usable.tolist():
        chains[int(field.page[at]), int(field.stem[at])].append(at)
    out = []
    for chain in chains.values():
        run = [chain[0]]
        for at in chain[1:]:
            if field.long[at] != field.long[run[-1]]:
                out.append(run)
                run = []
            run.append(at)
        out.append(run)
    return out
