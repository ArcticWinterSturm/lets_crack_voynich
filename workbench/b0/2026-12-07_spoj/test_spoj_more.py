"""
Tests of spoj_more.py. Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W/2026-12-07_spoj/test_spoj_more.py -q -p no:cacheprovider
"""

import functools

import numpy as np
import pytest

import spoj_text
import spoj_more as more
import spoj_common as spoj
from box.battery import stem_runs
from box.battery import additive_key
from box.plaintext import folded17

ONE = more.Axis("A", "tall", "first", "line")
PAGE = more.Axis("A", "tall", "digits_e", "page")
TWO = more.Axis("A", "tall", "length", "paragraph", 2, "own")
PAIRS = more.Axis("S", "tall", segment="line", streams=2, view="k2s4", anchors="sum")


@functools.cache
def hand() -> spoj_text.Text:
    return spoj_text.manuscript("hand 2", 3)


@functools.cache
def views() -> dict:
    return spoj.hand_views("hand 2")


@pytest.mark.parametrize("axis", [ONE, PAGE, TWO])
def test_runs_cover_every_word_once_and_stand_on_one_anchor_inside_a_stream(axis):
    text = hand()
    units = more.units_of(text, axis)
    assert sorted(np.concatenate(units.members).tolist()) == list(range(len(text)))
    places = [stem_runs.anchor(stem, axis.rule) for stem in text.stems]
    for run in units.members:
        assert len({places[at] for at in run}) == 1
        assert len(run) == 1 or places[run[0]] != stem_runs.BARE
        assert set(np.diff(run).tolist()) <= {axis.streams}
    assert (np.diff(units.page) >= 0).all()
    assert set(units.stream.tolist()) == set(range(axis.streams))


def test_a_run_over_the_page_goes_on_past_the_end_of_a_line():
    text = hand()
    lines = [text.line[run[0]] != text.line[run[-1]] for run in more.units_of(text, PAGE).members]
    assert any(lines)
    assert not any(text.line[run[0]] != text.line[run[-1]] for run in more.units_of(text, ONE).members)


def test_pairs_of_the_streams_are_the_words_two_apart_in_a_line():
    text = hand()
    units = more.units_of(text, PAIRS)
    pairs = np.array(units.members)
    assert (pairs[:, 1] == pairs[:, 0] + 2).all()
    assert (text.line[pairs[:, 0]] == text.line[pairs[:, 1]]).all()
    assert len(set(pairs.reshape(-1).tolist())) == pairs.size
    rows, _ = more.unit_rows(text, PAIRS, views())
    assert rows.shape[1] == 4


def test_the_symbol_of_a_run_of_digits_keeps_its_length_apart():
    text = hand()
    units = more.units_of(text, PAGE)
    symbols = more.unit_symbols(text, PAGE, views(), units)
    assert symbols.max() < more.symbol_size(PAGE, views())
    for run, symbol in zip(units.members, symbols):
        kept = min(len(run), more.DIGITS_KEPT)
        low = sum(more.DIGIT_STATES**length for length in range(1, kept))
        assert low <= symbol < low + more.DIGIT_STATES**kept


@pytest.mark.parametrize("axis", [ONE, PAGE, TWO, PAIRS])
def test_a_plant_keeps_the_shape_and_its_key_reads_it_back_whole(axis):
    shape = hand()
    plant = more.planted(shape, axis, views(), "latin", 1)
    assert (plant.text.line == shape.line).all() and len(plant.text) == len(shape)
    assert set(plant.text.written) <= set(shape.written)
    rows, units = more.unit_rows(plant.text, axis, views())
    key = additive_key.Key(np.array(plant.secret["theta"]), np.array(plant.secret["sigma"]))
    assert len(rows) == len(plant.truth[0])
    assert (key.letters(rows) == plant.truth[0]).all()
    stream = plant.truth[0][(units.page == 0) & (units.stream == 0)]
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    assert model.bits(stream) - model.unigram_bits(stream) > 0.3 * len(stream)


def test_spread_letters_gives_every_letter_a_sign_when_seventeen_are_in_use():
    shares = np.linspace(2.0, 1.0, 17)
    counts = np.array([0.0, *np.linspace(50.0, 5.0, 19), 0.0])
    given = more.spread_letters(counts, shares)
    assert len(np.unique(given[counts > 0])) == 17
    greedy = spoj.letters_given(np.array([900.0, 10.0, 10.0]), np.array([0.5, 0.3, 0.2]))
    assert greedy.tolist() == [0, 1, 1]
    assert more.spread_letters(np.array([900.0, 10.0, 10.0]), np.array([0.5, 0.3, 0.2])).tolist() == [0, 1, 2]


def test_the_corrected_plant_of_the_rings_holds_the_anchor_of_neighbours_nearer_the_manuscript():
    shape = hand()
    axis = more.Axis("R", "tall", part="e")
    wanted = more.profile(shape, axis, views())["same_anchor"]
    new = more.profile(more.planted(shape, axis, views(), "latin", 1).text, axis, views())["same_anchor"]
    old_axis = spoj.Axis("C", "tall", part="e")
    old = spoj.profile(spoj.planted(shape, old_axis, views(), "latin", 0.0, 1).text, old_axis, views())["same_anchor"]
    assert abs(new - wanted) < abs(old - wanted)
