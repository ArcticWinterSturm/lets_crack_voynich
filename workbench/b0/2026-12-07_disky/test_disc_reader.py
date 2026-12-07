"""
The probe of the wheel of two discs: the stretches, the map of what is written, the reader and its plants.

Run from the repo:
    PYTHONPATH=scripts:workbench/b0/2026-12-07_disky timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest workbench/b0/2026-12-07_disky/test_disc_reader.py -q
"""

import collections

import numpy as np
import pytest

import disc_reader
import disc_common as common
from box.wheel import two_discs
from box.control import streams

ROW_CUT = disc_reader.View("head.row", "tail.row", 0, "drawn")


@pytest.fixture(scope="module")
def tutorial() -> common.Text:
    return common.tutorial()


def test_the_tutorial_is_two_three_and_fifteen_stretches(tutorial):
    assert [stretch.page for stretch in tutorial.stretches] == ["f57r"] * 2 + ["f88v"] * 3 + ["f66r"] * 15
    assert tutorial.stretches[0].name == "f57r.1-5" and len(tutorial.stretches[0].tokens) == 41
    assert tutorial.stretches[7].name == "f66r.54-56 qor"
    assert len(tutorial.tokens) == len(tutorial.stretch_of) == 507


def test_the_map_says_what_the_table_of_the_standing_writes(tutorial):
    shape = common.NAMED["b line cut (I290)"]
    discs = two_discs.Discs.drawn()
    written = common.written_map(discs, tutorial, [shape], dials=("drawn",))

    table = discs.standing(63, "drawn").table(shape)
    for number, token in enumerate(tutorial.tokens):
        assert written[0, 63, 0, number] == any(reading in table.vocabulary() for reading in token.readings)
    qokeody = [
        number
        for number, token in enumerate(tutorial.tokens)
        if token.written == "qokeody" and token.locus == "f66r.54"
    ]
    assert len(qokeody) == 2 and written[0, 63, 0, qokeody].all(), "FAKTA I290: the standing that spells f66r.54"


def test_the_total_takes_the_best_turn_of_every_stretch():
    written = np.zeros((1, 3, 1, 5), dtype=bool)
    written[0, 0, 0, [0, 1]] = True
    written[0, 1, 0, [2, 3, 4]] = True
    written[0, 2, 0, [0, 4]] = True
    stretch_of = np.array([0, 0, 1, 1, 1])

    per = common.counts(written, stretch_of, 2)
    assert per[0, :, 0, :].tolist() == [[2, 0], [0, 3], [1, 1]]
    assert common.totals(per).tolist() == [[5]]
    assert common.counts(written, stretch_of, 2, np.array([1.0, 2, 3, 4, 5]))[0, 1, 0].tolist() == [0, 12]
    assert common.above(3, np.array([1, 2, 3, 4])) == 2


def test_the_nulls_of_the_borders_keep_the_sizes_of_the_stretches_on_every_page(tutorial):
    for kind in ("shift", "deal"):
        moved = common.null_stretches(tutorial, kind, streams.np_rng(1, kind))
        assert collections.Counter(moved.tolist()) == collections.Counter(tutorial.stretch_of.tolist())
        assert (moved != tutorial.stretch_of).any()
        assert (moved[:87] < 2).all(), "the words of f57r stay on f57r"
    with pytest.raises(ValueError):
        common.null_stretches(tutorial, "line", streams.np_rng(1))


def test_the_nulls_of_the_text_keep_the_words_and_the_shape(tutorial):
    line = disc_reader.null_text(tutorial, "line", streams.np_rng(2, "line"))
    borders = disc_reader.null_text(tutorial, "borders", streams.np_rng(2, "borders"))

    for stretch, moved in zip(tutorial.stretches, line.stretches):
        assert sorted(token.written for token in moved.tokens) == sorted(token.written for token in stretch.tokens)
        assert [token.locus for token in moved.tokens] == [token.locus for token in stretch.tokens]
    assert [token.written for token in line.tokens] != [token.written for token in tutorial.tokens]
    assert [len(stretch.tokens) for stretch in borders.stretches] == [
        len(stretch.tokens) for stretch in tutorial.stretches
    ]
    assert sorted(token.written for token in borders.tokens) == sorted(token.written for token in tutorial.tokens)


def test_a_full_plant_reads_back_at_the_turns_it_was_written_at(tutorial):
    plant = disc_reader.planted(tutorial, ROW_CUT, "full", seed=1)
    found = disc_reader.read(plant.text, ROW_CUT)

    back, same = disc_reader.letters_back(found, plant)
    assert [len(stretch.tokens) for stretch in plant.text.stretches] == [
        len(stretch.tokens) for stretch in tutorial.stretches
    ]
    assert same > 0.9 and back > 0.9
    assert found.read_share() > 0.9
    assert plant.left_out < 0.1


def test_a_thin_plant_writes_only_where_the_reader_reads_the_manuscript(tutorial):
    manuscript = disc_reader.read(tutorial, ROW_CUT)
    plant = disc_reader.planted(tutorial, ROW_CUT, "thin", seed=1)

    for was_read, wrote, stretch, shape in zip(
        manuscript.letters, plant.truth, plant.text.stretches, tutorial.stretches
    ):
        assert ((was_read >= 0) == (wrote >= 0)).all()
        for had, token, old in zip(was_read, stretch.tokens, shape.tokens):
            assert had >= 0 or token == old


def test_an_unread_word_breaks_the_run_or_is_left_out():
    found = disc_reader.Read((0, 0), (np.array([3, -1, 5]), np.array([-1, -1])))

    assert disc_reader.reading_of(found, "break").sections == [[(3,), None, (5,)]]
    assert disc_reader.reading_of(found, "skip").sections == [[(3,), (5,)]]
    assert found.read_share() == pytest.approx(0.4)
    with pytest.raises(ValueError):
        disc_reader.reading_of(found, "join")


def test_a_word_of_two_letters_is_unread():
    token = common.Token("f1r.1", "dy", ("dy",), 2)

    assert disc_reader.letter_of(token, {"dy": frozenset({4})}) == 4
    assert disc_reader.letter_of(token, {"dy": frozenset({4, 9})}) == disc_reader.UNREAD
    assert disc_reader.letter_of(token, {}) == disc_reader.UNREAD


def test_the_verdict_asks_c_and_e_above_every_draw_of_every_null():
    text = {"c": -3.0, "e": 0.8}
    nulls = {kind: {"c": [-4.0] * common.DRAWS, "e": [0.4] * common.DRAWS} for kind in disc_reader.NULLS}

    assert disc_reader.verdict_of({"text": text} | nulls)["read"]
    nulls["matched"]["e"][3] = 0.9
    assert not disc_reader.verdict_of({"text": text} | nulls)["read"]
    assert not disc_reader.verdict_of({"text": text, "line": nulls["line"]})["complete"]
