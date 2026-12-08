"""
The readers of 5 to 8 Dec 2026 whose key is a few tens of numbers, each as a FAMILY on a unit of stretch_units.py:
its plant cells, the row of a cell's text and the draws of a null under a seed of the search, and the score of the
planted key beside the found one where the reader lets it be counted. The readers, the plants (the way each probe
writes its plant, the same seeds), the nulls and the battery are the finished modules, unchanged.

Families  C    I428, spoj_run: a word is the sign on the ray of its stem's anchor on the ring its edit names
          R    I428, spoj_more_run: the same reader with the corrected plant
          A    I428, spoj_more_run: a run of words on one anchor is one letter
          B    I428, spoj_run: k neighbouring words are one letter, anchor + shift by the digits of their edits
          S    I428, spoj_more_run: the words i and i + 2 are one letter as in B
          pair I430, pair_run family A: two letters per word, two free maps; splits stem, head_p1, head_p2, mask
          section  I423, section_run: anchor + shift with a setting per section (paragraphs of f57r and f88v, blocks
               of f66r): a shift or one of two tables, searched, given by the share of `-eody` (o_regime: any,
               third, half) or read from the first word; the setting of a held-out block is found with the key
               frozen, by the reader itself
          grouped  I421, grouped_run: k digits of the edits of neighbouring words are one letter
Anchor    the families beside, added on the word of the outside reader's supervision before any registration: the
          inserted `o` of `-eody` moves the anchor of the stem on this stretch (stretch_units, Anchor), so the same
          readers are run with the anchor taken otherwise. The families above stay as they are.
          R-anchor, A-anchor, S-anchor   the axis `variant` of spoj_more (own, noe, own+noe) on the text as it
               is, and no variant and own+noe on the text with `-eody` merged into `-edy`; R on its nine axes, A and
               S on the axes spoj_more varies
          B-merge   B on the merged text (spoj_common has no variant of the anchor)
          section-anchor   the section reader on the texts merge, noe, own and merge+noe+own, anchors tall and
               first (`e` is the anchor of 0.3 % of the words under last), six settings
Search    C, R, A, B, S, section, grouped: the search exchanged as in the probe 2026-12-08_hledani (staged_common,
          kind `direct`: a many-to-one key by the staged search with a hot start, an additive key annealed from a
          hot start); seed n as there (the text and the draws of a null stay, only the search differs).
          pair: its own staged search (a hot start already); seed n is its `search n`, which is part of the name of
          its cell, so the draws of a null differ between the seeds as well.
Key score bits per letter of the learning part under the found key and under the planted one (staged_common,
          Planted): found UNDER planted = the search did not find a key the text holds; found above = a limit of the
          text. C, R, A, B, S: staged_common.best_planted. pair: the planted maps over the stream the reader
          searched (many_to_one_groups.Stream.score). grouped: the plant's code over the stream of its phase.
          section: none (the stream changes with the settings); the share of settings hit stands for it.
Merged    what each reader merges.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from collections.abc import Callable

import numpy as np

import spoj_run
import pair_run
import grouped_run
import section_run
import spoj_more_run
import spoj_more as more
import pair_common as pair
import spoj_common as spoj
import stretch_units as units
import staged_common as staged
import staged_readers as readers
import section_common as section
from box.control import streams
from box.battery import edit_digits
from box.battery import many_to_one_groups

SEARCH = "direct"
SEEDS = (1, 2)
DRAWS = 20
LATIN_SHOWN = 120
KEPT = (
    "c", "e", "back", "held_letters", "learned_letters", "unread", "parameters", "hit_learning", "hit_held",
    "undecomposed",
)  # fmt: skip
SECTION_RULES = ("tall", "first", "last")
SECTION_SETTINGS = (
    *section_run.PARAGRAPH[:4],
    section.Setting("o_regime", sign="any"),
    section.Setting("o_regime", sign="third"),
    section.Setting("o_regime", sign="half"),
    *section_run.PARAGRAPH[6:],
)
GROUPED_FORMS = ("words", "edits")
ANCHOR_VARIANTS = ("own", "noe", "own+noe")
MERGED_VARIANTS = ("", "own+noe")
SECTION_TEXTS = ("merge", "noe", "own", "merge+noe+own")
SECTION_VARIED_RULES = ("tall", "first")
SECTION_VARIED_SETTINGS = (
    section_run.SHIFT,
    section_run.REGIME2,
    section.Setting("o_regime", sign="any"),
    section.Setting("o_regime", sign="third"),
    section.Setting("o_regime", sign="half"),
    section.Setting("sign_place"),
)
Tick = Callable[[], None]


@dataclass(frozen=True)
class Family:
    name: str
    fact: str
    what: str
    cells: Callable[[str], list]
    text: Callable[[object, int], dict]
    null: Callable[[object, str, int, Tick | None], dict]
    nulls: Callable[[object], tuple[str, ...]]
    manuscript: Callable[[object], object]


def slim(row: dict) -> dict:
    out = {key: round(float(row[key]), 4) for key in KEPT if key in row}
    out |= {key: int(out[key]) for key in ("held_letters", "learned_letters", "parameters") if key in out}
    if "latin" in row:
        out["latin"] = row["latin"][:LATIN_SHOWN]
    return out


def drawn(row: dict) -> dict:
    return {key: [round(float(value), 4) for value in row[key]] for key in ("c", "e")}


def exchanged_text(reader: str) -> Callable[[object, int], dict]:
    """The text row of a reader of staged_readers under the exchanged search, with the key score of a plant."""

    def text(cell: object, seed: int) -> dict:
        known = readers.READERS[reader]
        with staged.searching(SEARCH, seed) as record:
            row = slim(known.text_row(cell))
            planted = staged.best_planted(record, known.truth(cell), known.model(cell)) if cell.plant else None
        if planted is not None:
            row["key"] = [round(planted.found, 4), round(planted.planted, 4)]
        return row

    return text


def exchanged_null(reader: str) -> Callable[[object, str, int, Tick | None], dict]:
    def null(cell: object, kind: str, seed: int, tick: Tick | None = None) -> dict:
        with staged.searching(SEARCH, seed):
            row = readers.READERS[reader].null_row(cell, kind, tick)
        return drawn(row)

    return null


def not_planted(cell: object) -> object:
    return dataclasses.replace(cell, plant=False)


def spoj_cells(axes: Callable[[], list], family: str) -> Callable[[str], list]:
    def cells(unit: str) -> list:
        return [spoj_run.Cell(unit, units.pages_of(unit), axis, True) for axis in axes() if axis.family == family]

    return cells


def varied_axes(family: str) -> list[more.Axis]:
    """The axes of a family of spoj_more the anchor is varied on: R all nine, A and S those spoj_more varies."""
    if family == "R":
        return more.axes_r()
    if family == "A":
        return [
            more.Axis("A", "tall", "first", "line"),
            more.Axis("A", "tall", "digits_e", "line"),
            more.Axis("A", "first", "first", "line"),
            more.Axis("A", "tall", "first", "line", 2, "shared"),
        ]
    return [
        more.Axis("S", "tall", segment="line", streams=2, view="k2s4", anchors=anchors) for anchors in ("first", "sum")
    ]


def varied_cells(family: str) -> Callable[[str], list]:
    """The cells of a family beside (module, Anchor): the variants of the anchor, and the merged text."""

    def cells(unit: str) -> list:
        split, times, _ = units.parsed(unit)
        merged = units.unit_of(split, times, "merge")
        axes = varied_axes(family)
        out = [
            spoj_run.Cell(unit, units.pages_of(unit), dataclasses.replace(axis, variant=variant), True)
            for variant in ANCHOR_VARIANTS
            for axis in axes
        ]
        return out + [
            spoj_run.Cell(merged, units.pages_of(merged), dataclasses.replace(axis, variant=variant), True)
            for variant in MERGED_VARIANTS
            for axis in axes
        ]

    return cells


def merged_b_cells(unit: str) -> list[spoj_run.Cell]:
    split, times, _ = units.parsed(unit)
    merged = units.unit_of(split, times, "merge")
    return [
        spoj_run.Cell(merged, units.pages_of(merged), spoj.Axis("B", "tall", view, "line", anchors), True)
        for view in ("k2s4", "k3sum")
        for anchors in ("first", "sum")
    ]


def section_varied_cells(unit: str) -> list[section_run.Cell]:
    split, times, _ = units.parsed(unit)
    out = []
    for text in SECTION_TEXTS:
        varied = units.unit_of(split, times, text)
        out += [
            section_run.Cell(
                varied, units.pages_of(varied), section_run.anchor.Axis("sum", "near", False, rule), setting, plant=True
            )
            for rule in SECTION_VARIED_RULES
            for setting in SECTION_VARIED_SETTINGS
        ]
    return out


def spoj_nulls(cell: spoj_run.Cell) -> tuple[str, ...]:
    return spoj.NULLS[cell.axis.family]


def pair_cells(unit: str) -> list[pair_run.Cell]:
    return [pair_run.Cell(unit, units.pages_of(unit), axis, axis) for axis in pair_run.axes_a()]


def pair_text(cell: pair_run.Cell, seed: int) -> dict:
    cell = dataclasses.replace(cell, search=seed)
    record: list[tuple[many_to_one_groups.Stream, many_to_one_groups.Found]] = []
    own = many_to_one_groups.staged_search

    def recorded(chains, size, groups, model, budget, rng, stages):
        found = own(chains, size, groups, model, budget, rng, stages)
        record.append((many_to_one_groups.Stream(chains, size, groups), found))
        return found

    many_to_one_groups.staged_search = recorded
    try:
        row = slim(pair_run.text_row(cell))
    finally:
        many_to_one_groups.staged_search = own
    if cell.writer is not None and record:
        stream, found = record[-1]
        planted = pair_planted_key(cell, found.key)
        model = pair_run.model_of(cell)
        row["key"] = [
            round(float(found.score) / stream.letters, 4),
            round(float(stream.score(planted, model)) / stream.letters, 4),
        ]
    return row


def pair_planted_key(cell: pair_run.Cell, found: np.ndarray) -> np.ndarray:
    """
    Per class of the stream pair_common.read_free searches the letter most of its learning words were written as;
    a class the plant wrote nowhere keeps the found letter.
    """
    text, plant = pair_run.text_of(cell)
    seen = text.learning() & text.decomposed()
    first, firsts = pair.numbered_seen(text.first, seen)
    second, _ = pair.numbered_seen(text.second, seen)
    symbols = np.column_stack([first, np.where(second >= 0, firsts + second, -1)])
    symbols = symbols[:, ::-1] if cell.axis.order == "21" else symbols
    wrote = np.concatenate([plant.truth[number] for number in range(text.pages)]).reshape(-1, 2)
    known = seen[:, None] & (symbols >= 0) & (wrote >= 0)
    votes = np.zeros((len(found), pair.LETTERS))
    np.add.at(votes, (symbols[known], wrote[known]), 1)
    return np.where(votes.sum(1) > 0, votes.argmax(1), found)


def pair_null(cell: pair_run.Cell, kind: str, seed: int, tick: Tick | None = None) -> dict:
    row = pair_run.null_row(dataclasses.replace(cell, search=seed), kind, tick)
    return drawn(row)


def pair_nulls(cell: pair_run.Cell) -> tuple[str, ...]:
    return pair.NULLS[cell.axis.family]


def pair_manuscript(cell: pair_run.Cell) -> pair_run.Cell:
    return dataclasses.replace(cell, writer=None)


def section_cells(unit: str) -> list[section_run.Cell]:
    return [
        section_run.Cell(
            unit, units.pages_of(unit), section_run.anchor.Axis("sum", "near", False, rule), setting, plant=True
        )
        for rule in SECTION_RULES
        for setting in SECTION_SETTINGS
    ]


def grouped_cells(unit: str) -> list[grouped_run.Cell]:
    return [
        grouped_run.Cell("gate", unit, units.pages_of(unit), view, reset, 0.0, form)
        for form in GROUPED_FORMS
        for view in edit_digits.VIEWS
        for reset in grouped_run.RESETS
    ]


def grouped_text_of(cell: grouped_run.Cell) -> tuple[grouped_run.Text, grouped_run.Plant | None, edit_digits.View]:
    view = grouped_run.hand_views(cell.hand)[cell.view]
    shape = grouped_run.manuscript(cell.hand, cell.pages)
    if not cell.planted:
        return shape, None, view

    plant = grouped_run.planted(shape, view, cell.reset, cell.errors, cell.seed, cell.form, cell.language, cell.carrier)
    return plant.text, plant, view


def grouped_text(cell: grouped_run.Cell, seed: int) -> dict:
    """The text of a cell of grouped_run read as its `measured` reads it, a plant with the score of its code."""
    text, plant, view = grouped_text_of(cell)
    model = readers.homofon_model(cell)
    with staged.searching(SEARCH, seed) as record:
        rng = streams.np_rng(grouped_run.SEED, cell.name, "text")
        found = grouped_run.read(text, view, cell.reset, model, rng, carrier=cell.carrier)
        scores = [staged.score_of(one.stream, staged.letters_of(one), model) for one in record]
        first = record[0].stream if record else None
    c, e, latin = grouped_run.judged(found)
    row = {
        "c": c,
        "e": e,
        "held_letters": int(sum(len(page) for page in found.letters)),
        "learned_letters": found.learned_letters,
        "unread": found.unseen,
        "latin": latin,
    }
    if plant is not None:
        row["back"] = grouped_run.letters_back(found, plant, text, view, cell.reset, cell.carrier)
    row = slim(row)
    if plant is not None and first is not None:
        code = np.where(plant.code >= 0, plant.code, 0)
        row["key"] = [round(max(scores), 4), round(staged.score_of(first, code, model), 4)]
    return row


def grouped_null(cell: grouped_run.Cell, kind: str, seed: int, tick: Tick | None = None) -> dict:
    """DRAWS draws of one null of grouped_run, each searched anew, as the loop of its `measured`."""
    text, _, view = grouped_text_of(cell)
    model = readers.homofon_model(cell)
    values: dict[str, list[float]] = {"c": [], "e": []}
    with staged.searching(SEARCH, seed):
        for draw in range(DRAWS):
            null = grouped_run.null_text(text, kind, streams.np_rng(grouped_run.SEED, cell.name, kind, draw))
            search = streams.np_rng(grouped_run.SEED, cell.name, kind, draw, "search")
            c, e, _ = grouped_run.judged(grouped_run.read(null, view, cell.reset, model, search, carrier=cell.carrier))
            values["c"].append(c)
            values["e"].append(e)
            if tick is not None:
                tick()
    return drawn(values)


def grouped_manuscript(cell: grouped_run.Cell) -> grouped_run.Cell:
    return dataclasses.replace(cell, errors=-1.0, form="edits")


FAMILIES = {
    "C": Family(
        "C", "I428", "which ring: the edit names the ring on the ray of the stem's anchor",
        spoj_cells(spoj.axes_c, "C"), exchanged_text("I428"), exchanged_null("I428"), spoj_nulls, not_planted,
    ),
    "R": Family(
        "R", "I428", "which ring, the corrected plant",
        spoj_cells(more.axes_r, "R"), exchanged_text("I428+"), exchanged_null("I428+"), spoj_nulls, not_planted,
    ),
    "A": Family(
        "A", "I428", "a run of words on one anchor is one letter",
        spoj_cells(more.axes_a, "A"), exchanged_text("I428+"), exchanged_null("I428+"), spoj_nulls, not_planted,
    ),
    "B": Family(
        "B", "I428", "k neighbouring words are one letter: anchor + shift by the digits of their edits",
        spoj_cells(spoj.axes_b, "B"), exchanged_text("I428"), exchanged_null("I428"), spoj_nulls, not_planted,
    ),
    "S": Family(
        "S", "I428", "the words i and i + 2 are one letter as in B",
        spoj_cells(more.axes_s, "S"), exchanged_text("I428+"), exchanged_null("I428+"), spoj_nulls, not_planted,
    ),
    "pair": Family(
        "pair", "I430", "two letters per word, two free maps (family A of pair_common)",
        pair_cells, pair_text, pair_null, pair_nulls, pair_manuscript,
    ),
    "section": Family(
        "section", "I423", "anchor + shift with a setting per section",
        section_cells, exchanged_text("I423"), exchanged_null("I423"), section_run.nulls_of, not_planted,
    ),
    "R-anchor": Family(
        "R-anchor", "I428", "which ring, the anchor taken otherwise (own, noe) and the text with `-eody` merged",
        varied_cells("R"), exchanged_text("I428+"), exchanged_null("I428+"), spoj_nulls, not_planted,
    ),
    "A-anchor": Family(
        "A-anchor", "I428", "a run of words on one anchor, the anchor taken otherwise and the merged text",
        varied_cells("A"), exchanged_text("I428+"), exchanged_null("I428+"), spoj_nulls, not_planted,
    ),
    "S-anchor": Family(
        "S-anchor", "I428", "the words i and i + 2 are one letter, the anchor taken otherwise and the merged text",
        varied_cells("S"), exchanged_text("I428+"), exchanged_null("I428+"), spoj_nulls, not_planted,
    ),
    "B-merge": Family(
        "B-merge", "I428", "k neighbouring words are one letter, the text with `-eody` merged",
        merged_b_cells, exchanged_text("I428"), exchanged_null("I428"), spoj_nulls, not_planted,
    ),
    "section-anchor": Family(
        "section-anchor", "I423", "anchor + shift with a setting per section, the anchor taken otherwise and the merged text",
        section_varied_cells, exchanged_text("I423"), exchanged_null("I423"), section_run.nulls_of, not_planted,
    ),
    "grouped": Family(
        "grouped", "I421", "k digits of the edits of neighbouring words are one letter",
        grouped_cells, grouped_text, grouped_null, lambda cell: grouped_run.NULLS, grouped_manuscript,
    ),
}  # fmt: skip
