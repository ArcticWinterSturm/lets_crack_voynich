"""
Tests of spoj_common.py and spoj_run.py. Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W/2026-12-07_spoj/test_spoj_common.py -q -p no:cacheprovider
"""

import functools

import numpy as np
import pytest

import spoj_run
import spoj_text
import spoj_common as spoj
from box.plaintext import folded17

B_FIRST = spoj.Axis("B", "tall", "k2s4", "line", "first")
B_SUM = spoj.Axis("B", "tall", "k2s4", "line", "sum")
C_PREFIX = spoj.Axis("C", "tall", part="prefix")


@functools.cache
def hand() -> spoj_text.Text:
    return spoj_text.manuscript("hand 2", 3)


@functools.cache
def views() -> dict:
    return spoj.hand_views("hand 2")


@functools.cache
def latin() -> folded17.Model:
    return folded17.trained("latin", folded17.held_out_text("latin"))


def test_groups_start_at_the_line_and_leave_the_last_words_of_a_line_idle():
    text = hand()
    words = spoj.unit_words(text, 2, "line")
    assert (text.line[words[:, 0]] == text.line[words[:, 1]]).all()
    assert (words[:, 1] == words[:, 0] + 1).all()
    lines = [line for page in text.segments("line") for line in page]
    assert len(words) == sum(len(line) // 2 for line in lines)
    assert {int(line[0]) for line in lines if len(line) > 1} <= set(words[:, 0].tolist())
    across = spoj.unit_words(text, 3, "paragraph")
    assert len(across) >= len(spoj.unit_words(text, 3, "line"))


def test_the_row_of_a_group_is_the_given_place_the_bare_marks_and_the_symbol():
    text = hand()
    view = views()["k2s4"]
    rows, words = spoj.grouped_rows(text, B_SUM, view)
    places = spoj.anchors_of(text, "tall")[words]
    known = np.where(places == spoj.BARE_PARAM, 0, places).sum(1) % spoj.PLACES
    assert (rows[:, 0] == known).all()
    assert ((rows[:, 1:3] == spoj.BARE_PARAM) == (places == spoj.BARE_PARAM)).all()
    digits = view.digits(text.edits)[words]
    assert (rows[:, -1] == spoj.FIRST_SYMBOL + digits[:, 0] * view.states + digits[:, 1]).all()
    first, _ = spoj.grouped_rows(text, B_FIRST, view)
    assert first.shape[1] == 3
    order = np.random.default_rng(3).permutation(spoj.PLACES)
    turned, _ = spoj.grouped_rows(text, B_FIRST, view, order)
    seen = places[:, 0] != spoj.BARE_PARAM
    assert (turned[seen, 0] == order[places[seen, 0]]).all()


def test_the_null_adjust_keeps_every_stem_and_the_edits_of_a_stem_on_its_page():
    text = hand()
    null = spoj.null_text(text, "adjust", np.random.default_rng(5))
    assert null.stems == text.stems
    assert null.edits != text.edits
    for number in range(len(text.pages)):
        mine = np.flatnonzero(text.page == number)
        assert sorted(map(str, (null.edits[at] for at in mine))) == sorted(map(str, (text.edits[at] for at in mine)))
    with pytest.raises(ValueError):
        spoj.null_text(text, "matched", np.random.default_rng(5))


def test_the_null_line_keeps_the_first_and_the_last_word_of_every_line():
    text = hand()
    null = spoj.null_text(text, "line", np.random.default_rng(5))
    for line in (line for page in text.segments("line") for line in page):
        assert null.written[line[0]] == text.written[line[0]] and null.written[line[-1]] == text.written[line[-1]]
        assert sorted(null.written[at] for at in line) == sorted(text.written[at] for at in line)
    assert null.written != text.written


def test_signs_of_family_c_come_from_the_ray_table_and_a_bare_stem_has_its_own():
    signs, names = spoj.sign_table()
    assert signs.shape == (4, spoj.PLACES + 1, 4)
    assert names[signs[0, 6, 1]] == "k"
    assert names[signs[0, 0, 2]] == "aiin"
    assert [names[at] for at in signs[2, spoj.BARE_PARAM]] == [f"bare on ring {ring}" for ring in (1, 2, 3, 4)]
    values = spoj.ring_values(hand(), "ending")
    assert set(values.tolist()) <= {0, 1, 2, 3}


def test_letters_given_puts_the_most_frequent_sign_on_the_most_frequent_letter():
    shares = np.array([0.5, 0.3, 0.2])
    given = spoj.letters_given(np.array([10.0, 60.0, 30.0, 0.0]), shares)
    assert given[1] == 0 and given[2] == 1 and given[0] == 2


@pytest.mark.parametrize("axis", [B_FIRST, C_PREFIX])
def test_a_plant_is_the_manuscripts_words_and_is_read_back(axis):
    shape = hand()
    plant = spoj.planted(shape, axis, views(), "latin", 0.0, 2)
    assert plant.text.written != shape.written
    assert set(plant.text.written) <= set(shape.written)
    assert (plant.text.line == shape.line).all()
    found = spoj.read(plant.text, axis, views(), latin(), np.random.default_rng(1))
    assert spoj.letters_back(found, plant.truth) > 0.7
    null = spoj.null_read(
        plant.text, axis, "line", views(), latin(), np.random.default_rng(2), np.random.default_rng(3)
    )
    assert found.order > null.order + 0.3


def test_the_rule_needs_c_and_e_above_every_draw_of_every_null_of_the_family():
    high = [0.0] * spoj.DRAWS
    parts = {"text": {"order": 1.0, "c": 1.0, "e": 1.0}} | {
        kind: {"order": high, "c": high, "e": high} for kind in spoj.NULLS["B"]
    }
    name = spoj_run.Cell("hand 2", 3, B_FIRST, True).name
    assert spoj_run.verdict_of(parts, name)["read"] is True
    parts["adjust"] = {"order": high, "c": high, "e": [2.0] + high[1:]}
    assert spoj_run.verdict_of(parts, name)["read"] is False
    probe = {"text": {"order": 1.0, "c": 1.0, "e": 1.0}, "line": {"order": high, "c": [2.0] + high[1:], "e": high}}
    failed = spoj_run.verdict_of(probe, name)
    assert failed["probe"] is False and failed["read"] is False
    cell = spoj_run.Cell("hand 2", 3, B_FIRST, True)
    assert not spoj_run.worth_running(cell, "adjust", probe)
    assert spoj_run.worth_running(cell, "line", {})
    c_name = spoj_run.Cell("hand 2", 3, C_PREFIX, True).name
    assert "read" not in spoj_run.verdict_of(parts | {"adjust": parts["line"]}, c_name)
