"""
Tests of grouped_run.py. Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_skupiny timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-07_skupiny/test_grouped_run.py -q
"""

import collections

import numpy as np
import pytest

import grouped_run as grouped
from box.battery import many_to_one
from box.plaintext import folded17

SMALL = many_to_one.Budget(restarts=3, heats=40, moves=20, kicks=2)


@pytest.fixture(scope="module")
def shape() -> grouped.Text:
    return grouped.manuscript("hand 2", 6)


def test_text_columns_and_segments_cover_every_word(shape):
    assert len(shape.pages) == 6 and shape.learning().sum() + (~shape.learning()).sum() == len(shape)
    for reset in grouped.RESETS:
        segments = shape.segments(reset)
        assert sum(len(found) for page in segments for found in page) == len(shape)
    assert len(shape.segments("page")[0]) == 1
    assert len(shape.segments("line")[0]) > len(shape.segments("paragraph")[0]) > 1


@pytest.mark.parametrize("form", grouped.FORMS)
def test_plant_is_read_back_at_phase_zero(shape, form):
    view = grouped.hand_views("hand 2")["k2s4"]
    model = folded17.trained(grouped.LANGUAGE, folded17.held_out_text(grouped.LANGUAGE))
    plant = grouped.planted(shape, view, "line", 0.0, 1, form)
    found = grouped.read(plant.text, view, "line", model, np.random.default_rng(1), SMALL)
    assert found.phase == 0
    assert grouped.letters_back(found, plant, plant.text, view, "line") > 0.8
    null = grouped.read(
        grouped.null_text(plant.text, "stem", np.random.default_rng(2)),
        view,
        "line",
        model,
        np.random.default_rng(3),
        SMALL,
    )
    assert found.order > null.order + 0.5


def test_plant_words_keeps_the_words_and_plant_edits_keeps_the_stems(shape):
    view = grouped.hand_views("hand 2")["k3ending"]
    words = grouped.planted(shape, view, "paragraph", 0.0, 1, "words")
    had = collections.Counter(zip(shape.stems, shape.edits))
    has = collections.Counter(zip(words.text.stems, words.text.edits))
    assert sum((has - had).values()) <= words.foreign * len(shape) + 1
    assert (
        abs(
            grouped.profile(words.text, view)["edit_entropy_after_stem"]
            - grouped.profile(shape, view)["edit_entropy_after_stem"]
        )
        < 0.2
    )
    edits = grouped.planted(shape, view, "paragraph", 0.0, 1, "edits")
    assert edits.text.stems == shape.stems and edits.text.edits != shape.edits


def test_nulls_keep_what_they_say(shape):
    rng = np.random.default_rng(4)
    stem = grouped.null_text(shape, "stem", rng)
    assert stem.stems == shape.stems and stem.edits != shape.edits
    for page in range(len(shape.pages)):
        at = np.flatnonzero(shape.page == page)
        assert collections.Counter((shape.stems[k], shape.edits[k]) for k in at) == collections.Counter(
            (stem.stems[k], stem.edits[k]) for k in at
        )
    line = grouped.null_text(shape, "line", rng)
    firsts = np.flatnonzero(np.diff(shape.line, prepend=-1) != 0)
    assert all(line.written[k] == shape.written[k] for k in firsts)
    for number in np.unique(shape.line)[:40]:
        at = np.flatnonzero(shape.line == number)
        assert sorted(line.written[k] for k in at) == sorted(shape.written[k] for k in at)
    assert line.written != shape.written


def test_slips_change_about_their_share(shape):
    view = grouped.hand_views("hand 2")["k2s4"]
    clean = grouped.planted(shape, view, "page", 0.0, 1, "edits")
    slipped = grouped.planted(shape, view, "page", 0.05, 1, "edits")
    changed = sum(a != b for a, b in zip(clean.text.edits, slipped.text.edits)) / len(shape)
    assert 0.01 < changed < 0.09


def test_piece_and_cells():
    cells = grouped.probe_cells()
    assert len(cells) == len({cell.name for cell in cells}) == 3 * 2 * 2 * 10 * 3
    assert grouped.pieced(cells, "1/4") == cells[1::4]


def test_carriers_skip_words_and_the_plant_writes_only_into_them(shape):
    view = grouped.hand_views("hand 2")["k2s4"]
    mask = grouped.carriers(shape)
    assert 0.3 < mask.mean() < 0.9
    chains, left = grouped.page_symbols(shape, view, "line", 0, carrier=True)
    assert sum(len(chain) for chain in chains) * view.k + left == len(shape) and left > (~mask).sum()
    plant = grouped.planted(shape, view, "line", 0.0, 1, "words", carrier=True)
    assert all(plant.text.stems[at] == shape.stems[at] for at in np.flatnonzero(~mask))
    model = folded17.trained(grouped.LANGUAGE, folded17.held_out_text(grouped.LANGUAGE))
    found = grouped.read(plant.text, view, "line", model, np.random.default_rng(1), SMALL, carrier=True)
    assert grouped.letters_back(found, plant, plant.text, view, "line", True) > 0.7


def test_added_cells_have_names_that_read_back():
    cells = grouped.addition_gate_cells()
    assert len(cells) == (3 * 3 * 3 + 9 * 3) * 2
    assert all(grouped.Cell.named(cell.name) == cell for cell in cells)
    assert (
        grouped.Cell("manuscript", "hand 2", 12, "k3e", "line").name
        == "manuscript | hand 2 12 pages | k3e line | manuscript"
    )
