"""
The four finished readers whose plants staged_sample.py and staged_gate.py read again, each behind the same few
functions: its plant cells by name, the row of a cell's text, the draws of a null, and the letters the plant wrote
for the words of the learning stream (for the score of the planted key, staged_common.planted_score).

Readers   I419  homofon_run.py           classes of words many to one (many_to_one.search)
          I421  grouped_run.py           the added axes of the grouped edits (many_to_one.search over at most 64
                                         symbols, once per phase); no planted score
          I422  anchor_run.py            anchor + shift (additive_key.search)
          I423  section_run.py           anchor + shift + a setting per section (additive_key.search inside the
                                         search of the settings); no planted score, the stream changes with the
                                         settings
          I428  spoj_run.py              B anchor and group (additive_key.search), C which ring (many_to_one.search
                                         over 96 tables)
          I428+ spoj_more_run.py         the addition: A, S, P (additive_key.search), Q, R (many_to_one.search)
Nothing of those modules is changed or copied: the cells, the plants (the same seeds), the nulls and the battery
are theirs.
"""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Callable

import numpy as np

import spoj_run
import anchor_run
import grouped_run
import homofon_run
import section_run
import spoj_more_run
import spoj_more as more
import spoj_common as spoj
import anchor_common as anchor
import homofon_common as homofon
import section_common as section
from box.control import streams
from box.plaintext import folded17

Tick = Callable[[], None]


@dataclass(frozen=True)
class Reader:
    fact: str
    cells: Callable[[], list]
    text_row: Callable[[object], dict]
    null_row: Callable[[object, str, Tick | None], dict]
    nulls: Callable[[object], tuple[str, ...]]
    truth: Callable[[object], np.ndarray | None]
    model: Callable[[object], folded17.Model]

    def cell(self, name: str) -> object:
        """
        The plant cell of that name.

        Raises:
            KeyError: The reader has no such plant.
        """
        return {cell.name: cell for cell in self.cells()}[name]


def homofon_cells() -> list:
    return homofon_run.probe_cells() + homofon_run.gate_cells((12,), True)


def homofon_text_row(cell: homofon_run.Cell) -> dict:
    return homofon_run.measured(cell, (), True)


def homofon_null_row(cell: homofon_run.Cell, kind: str, tick: Tick | None = None) -> dict:
    return homofon_run.measured(cell, (kind,), True)["nulls"][kind]


def homofon_truth(cell: homofon_run.Cell) -> np.ndarray:
    text, truth = homofon_run.text_of(cell)
    labels = [label for page in text.learning() for line in page for label in line]
    top = set(homofon.most_frequent(labels, cell.axis.k))
    kept = [label for label in labels if label in top or cell.axis.other == "class"]
    return np.array([truth.get(label, -1) if label in top else -1 for label in kept], dtype=np.int64)


def homofon_model(cell: homofon_run.Cell) -> folded17.Model:
    return folded17.trained(cell.language, folded17.held_out_text(cell.language))


def grouped_text_row(cell: grouped_run.Cell) -> dict:
    """The text of a plant cell as grouped_run.measured reads it (that function cannot be called without a null)."""
    view = grouped_run.hand_views(cell.hand)[cell.view]
    shape = grouped_run.manuscript(cell.hand, cell.pages)
    plant = grouped_run.planted(shape, view, cell.reset, cell.errors, cell.seed, cell.form, cell.language, cell.carrier)
    rng = streams.np_rng(grouped_run.SEED, cell.name, "text")
    found = grouped_run.read(plant.text, view, cell.reset, homofon_model(cell), rng, carrier=cell.carrier)
    c, e, _ = grouped_run.judged(found)
    return {
        "back": grouped_run.letters_back(found, plant, plant.text, view, cell.reset, cell.carrier),
        "c": c,
        "e": e,
        "learned_letters": found.learned_letters,
        "held_letters": int(sum(len(page) for page in found.letters)),
    }


def grouped_null_row(cell: grouped_run.Cell, kind: str, tick: Tick | None = None) -> dict:
    return grouped_run.measured(cell, (kind,), True)["nulls"][kind]


def anchor_truth(cell: anchor_run.Cell) -> np.ndarray:
    text, plant = anchor_run.text_of(cell)
    learned = [label for page in text.learning() for label in anchor.page_labels(page)]
    numbering = anchor.numbered(learned, cell.axis)
    out = []
    for page, wrote in zip(text.learning(), plant.truth[0::2]):
        whole = (numbering.rows(anchor.page_labels(page), cell.axis) >= 0).all(1)
        out.append(np.asarray(wrote)[whole])
    return np.concatenate(out)


def anchor_nulls(cell: anchor_run.Cell) -> tuple[str, ...]:
    return anchor_run.parts_of(cell, "gate")[1:]


def section_nulls(cell: section_run.Cell) -> tuple[str, ...]:
    return section_run.nulls_of(cell)


def section_model(cell: section_run.Cell) -> folded17.Model:
    return section.latin_model(cell.language)


def no_truth(cell: object) -> None:
    return None


def spoj_truth(cell: spoj_run.Cell) -> np.ndarray:
    _, plant = spoj_run.text_of(cell)
    return np.concatenate(plant.truth[0::2])


def spoj_nulls(cell: spoj_run.Cell) -> tuple[str, ...]:
    return spoj.NULLS[cell.axis.family]


def more_truth(cell: spoj_run.Cell) -> np.ndarray:
    _, plant = spoj_more_run.text_of(cell)
    page = more.units_of(plant.text, cell.axis).page if cell.axis.family in ("A", "S", "P") else plant.text.page
    return plant.truth[0][page % 2 == 0]


def more_nulls(cell: spoj_run.Cell) -> tuple[str, ...]:
    return spoj_run.parts_of(cell)[1:]


READERS = {
    "I419": Reader(
        "I419", homofon_cells, homofon_text_row, homofon_null_row, lambda cell: ("line", "deal"), homofon_truth,
        homofon_model,
    ),
    "I421": Reader(
        "I421", grouped_run.addition_gate_cells, grouped_text_row, grouped_null_row, lambda cell: grouped_run.NULLS,
        no_truth, homofon_model,
    ),
    "I422": Reader(
        "I422", lambda: anchor_run.plant_cells("gate"), anchor_run.text_row, anchor_run.null_row, anchor_nulls,
        anchor_truth, anchor_run.model_of,
    ),
    "I423": Reader(
        "I423", section_run.plant_cells, section_run.text_row, section_run.null_row, section_nulls, no_truth,
        section_model,
    ),
    "I428": Reader(
        "I428", spoj_run.plant_cells, spoj_run.text_row, spoj_run.null_row, spoj_nulls, spoj_truth,
        spoj_run.model_of,
    ),
    "I428+": Reader(
        "I428+", spoj_more_run.plant_cells, spoj_more_run.text_row, spoj_more_run.null_row, more_nulls, more_truth,
        spoj_run.model_of,
    ),
}  # fmt: skip
