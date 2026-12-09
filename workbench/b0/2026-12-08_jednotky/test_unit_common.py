"""
Tests of unit_common.py and unit_run.py. Run from data/ with the path of unit_pool.py's docstring:
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-08_jednotky/ -q
"""

from __future__ import annotations

import functools
import dataclasses

import numpy as np

import unit_run
import unit_common as unit
from box.wheel import windows
from box.battery import stem_runs
from box.plaintext import folded17


@functools.cache
def hand() -> unit.pair.Text:
    return unit.manuscript("hand 2", 3)


@functools.cache
def model() -> folded17.Model:
    return folded17.trained("latin", folded17.held_out_text("latin"))


def test_stretches_and_held_pages() -> None:
    special = unit.manuscript("f57r+f88v>f66r")
    assert unit.held_pages(special).tolist() == [False, False, True]
    assert unit.held_pages(unit.manuscript("f66r>f57r+f88v")).tolist() == [False, True, True]
    assert unit.held_pages(hand()).tolist() == [False, True, False]
    plant = unit.planted(special, unit.Axis("U", "fewest", "one", "text"), "latin", 1)
    assert unit.held_pages(plant.text).tolist() == [False, False, True]
    by_lines = unit.learning_words(hand(), True)
    assert by_lines[0] and not by_lines.all() and by_lines[hand().page == 1][0]


def test_splits_keep_every_sign_and_positions() -> None:
    word = ("q", "o", "k", "e", "e", "d", "y")
    assert [piece for _, piece in unit.pieces_of(word, "canon")] == list(word)
    assert [place for place, _ in unit.pieces_of(word, "canon")] == [0, 1, 1, 1, 1, 1, 2]
    assert unit.pieces_of(word, "slots") == ((0, ("q", "o")), (1, ("k",)), (2, ("e", "e", "d", "y")))
    assert unit.pieces_of(("ch",), "slots") == ((1, ("ch",)),)
    assert [piece for _, piece in unit.pieces_of(word, "pairs")] == [("q", "o"), ("k", "e"), ("e", "d"), ("y",)]
    for split in ("fewest", "greedy"):
        for found in set(hand().units):
            assert sum((piece for _, piece in unit.pieces_of(found, split)), ()) == found


def test_fewest_is_the_rule_of_the_wheel_component() -> None:
    for word in set(hand().units):
        assert unit.fewest(word, unit.wheel_runs()) == windows.fewest(word, unit.ITEM_RINGS)


def test_dealt_items_keep_the_lengths_and_change_the_runs() -> None:
    dealt = unit.dealt_items(np.random.default_rng(1))
    longest = max(len(item) for item in unit.item_signs())
    assert max(len(run) for run in dealt) == longest
    assert dealt != unit.wheel_runs()
    assert unit.runs_inside(unit.item_signs()) == unit.wheel_runs()


def test_steps_are_differences_of_places_and_a_bare_stem_is_one_number() -> None:
    text = hand()
    axis = unit.Axis("K", rule="tall", bare="own")
    steps = unit.steps_of(text, axis, np.ones(len(text), dtype=bool))
    theta = np.where(steps.fixed >= 0, steps.fixed, 5)
    read = np.flatnonzero((steps.rows >= 0).all(1))
    assert len(read) > len(text) * 0.9
    place = theta[steps.own]
    assert ((theta[steps.rows[read]].sum(1) - (place[read] - place[read - 1])) % unit.LETTERS == 0).all()
    assert (steps.rows[text.page != np.roll(text.page, 1)] == -1).all()
    broken = unit.steps_of(text, dataclasses.replace(axis, bare="break"), np.ones(len(text), dtype=bool))
    bare = np.flatnonzero(broken.own < 0)
    assert (
        len(bare) and (broken.rows[bare] == -1).all() and (broken.rows[np.minimum(bare + 1, len(text) - 1)] == -1).all()
    )
    within = unit.steps_of(text, dataclasses.replace(axis, lines=False), np.ones(len(text), dtype=bool))
    assert (within.rows[np.flatnonzero(np.diff(text.line)) + 1] == -1).all()
    turned = unit.steps_of(text, axis, np.ones(len(text), dtype=bool), np.arange(stem_runs.PLACES)[::-1])
    assert turned.fixed[: stem_runs.PLACES].tolist() == list(range(stem_runs.PLACES))[::-1]


def test_nulls_keep_what_they_say() -> None:
    text = hand()
    rng = np.random.default_rng(3)
    line = unit.null_source(text, "line", rng)
    assert (
        sorted(line) == list(range(len(text)))
        and (text.line[line] == text.line).all()
        and (line != np.arange(len(text))).any()
    )
    adjust = unit.null_source(text, "adjust", rng)
    stems = [unit.edit_digits.stem(word) for word in text.units]
    assert (
        all(stems[at] == stems[source] for at, source in enumerate(adjust)) and (text.page[adjust] == text.page).all()
    )
    sections = unit.null_source(text, "sections", rng, "paragraph")
    assert sorted(sections) == list(range(len(text))) and (text.page[sections] == text.page).all()
    found = unit.cut(text, "slots")
    moved = unit.moved_slots(found, "slots", np.random.default_rng(1))
    assert moved.pieces != unit.moved_slots(found, "slots", np.random.default_rng(2)).pieces
    canon = unit.cut(text, "canon")
    dealt = unit.moved_slots(canon, "canon", np.random.default_rng(1))
    assert [len(pieces) for pieces in dealt.pieces] == [len(pieces) for pieces in canon.pieces]
    assert all(pieces == unit.positioned(tuple(label for _, label in pieces)) for pieces in dealt.pieces)

    def inner(pieces: tuple) -> tuple:
        return tuple(label for place, label in pieces if place == 1)

    runs = {inner(pieces) for pieces in canon.pieces if len(inner(pieces)) >= 3}
    once = [inner(pieces) for pieces in dealt.pieces if len(inner(pieces)) >= 3]
    twice = [
        inner(pieces)
        for pieces in unit.moved_slots(dealt, "canon", np.random.default_rng(5)).pieces
        if len(inner(pieces)) >= 3
    ]
    kept, by_chance = sum(run in runs for run in once) / len(once), sum(run in runs for run in twice) / len(twice)
    assert kept < 0.5 and kept < by_chance + 0.1
    for place in range(3):
        assert sorted(unit for pieces in moved.pieces for unit in pieces if unit[0] == place) == sorted(
            unit for pieces in found.pieces for unit in pieces if unit[0] == place
        )
    assert moved.pieces != found.pieces
    assert unit.nulls_of(unit.Axis("U", "fewest", "one", "shift", "page")) == (
        "line",
        "adjust",
        "slots",
        "sections",
        "items",
    )
    assert unit.nulls_of(unit.Axis("K", rule="tall", bare="own", edit=True)) == ("line", "r2_order", "adjust")


def test_plants_read_back_by_their_own_rule() -> None:
    shape = hand()
    for axis in (unit.Axis("U", "fewest", "one", "text"), unit.Axis("U", "slots", "position", "shift", "page")):
        plant = unit.planted(shape, axis, "latin", 1)
        found = unit.cut(plant.text, axis.split)
        units = unit.flat(found, axis.maps)
        assert len(units.word) == len(plant.truth) and plant.skipped <= unit.MOST_SKIPPED
        assert plant.how["broken"] <= unit.MOST_BROKEN
        if axis.split == "fewest":
            assert unit.shape_fits(unit.profile(plant.text, axis), unit.profile(shape, axis), plant.how)
        section = units.of_words(unit.sections_of(plant.text, axis.grain or "page"))
        seen: dict[tuple, int] = {}
        for label, where, letter in zip(units.label, plant.settings[section], plant.truth):
            assert letter < 0 or seen.setdefault((label, int(where)), int(letter)) == letter
    axis = unit.Axis("K", rule="first", lag=2, bare="break")
    plant = unit.planted(shape, axis, "latin", 1)
    read = unit.read(plant.text, axis, model(), np.random.default_rng(1))
    both = (read.every >= 0) & (plant.truth >= 0)
    assert both.sum() > len(shape) * 0.8 and unit.letters_back(read, plant.truth) == 1.0


def test_reader_finds_a_planted_key_on_three_pages() -> None:
    axis = unit.Axis("U", "fewest", "one", "text")
    plant = unit.planted(hand(), axis, "latin", 1)
    read = unit.read(unit.cut(plant.text, axis.split), axis, model(), np.random.default_rng(2))
    assert unit.letters_back(read, plant.truth) > 0.8 and len(read.letters) == 1


def test_cells_have_distinct_names_and_parts() -> None:
    cells = unit_run.plant_cells()
    assert len({cell.name for cell in cells}) == len(cells)
    crossed = [cell for cell in cells if cell.foreign]
    assert crossed and all(unit_run.parts_of(cell) == ("text", "line") for cell in crossed)
    views = unit_run.view_axes()
    assert len({(label, str(axis)) for label, _, _, axis in views}) == len(views)


def test_cleaned_text_cuts_l_words_and_drops_first_lines_and_benches() -> None:
    assert unit.cut_after_l(("o", "l", "ch", "e", "d", "y")) == [("o", "l"), ("ch", "e", "d", "y")]
    assert unit.cut_after_l(("o", "l", "k", "e", "d", "y")) == [("o", "l", "k", "e", "d", "y")]
    assert unit.cut_after_l(("d", "al")) == [("d", "al")]
    raw = unit.manuscript("hand 2", 3)
    cut = unit.manuscript("hand 2", 3, "ljoint")
    assert len(cut) > len(raw) and sum(map(len, cut.units)) == sum(map(len, raw.units))
    first = unit.manuscript("hand 2", 3, "nofirst")
    assert len(set(raw.line.tolist())) - len(set(first.line.tolist())) == len(set(raw.paragraph.tolist()))
    bare = unit.manuscript("hand 2", 3, "ljoint nofirst nobench")
    assert not any(set(word) & set(unit.BENCHES) for word in bare.units)
    assert unit.held_pages(bare).tolist() == [False, True, False]
    axis = unit.Axis("K", rule="tall", lag=2, bare="own", bench="reset")
    reset = unit.steps_of(raw, axis, np.ones(len(raw), dtype=bool))
    benched = np.flatnonzero([bool(set(word) & set(unit.BENCHES)) for word in raw.units])
    after = np.minimum(benched + 2, len(raw) - 1)
    assert len(benched) and (reset.rows[benched] == -1).all() and (reset.rows[after] == -1).all()


def test_cut_after_l_is_the_rule_of_the_earlier_probe() -> None:
    import sys

    import pytest

    sys.path.insert(0, str(unit_run.HERE.parent / "2026-11-24_slovo"))
    earlier = pytest.importorskip("slovo_wordwise_null")
    for word in set(unit.manuscript("hand 2", 12).units) | set(unit.manuscript("hand 3", 12).units):
        assert unit.cut_after_l(word) == earlier.cut_after_l(word)
