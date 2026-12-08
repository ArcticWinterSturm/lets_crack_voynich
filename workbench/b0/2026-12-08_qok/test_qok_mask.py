"""
The mask over an item, the stems, the cover and the path at an unwritten word.

Run from the repo:
    PYTHONPATH=scripts:workbench/b0/2026-12-07_disky:workbench/b0/2026-12-08_vynech:workbench/b0/2026-12-08_qok timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest workbench/b0/2026-12-08_qok/test_qok_mask.py -q
"""

import collections

import numpy as np
import pytest

import qok_mask
import skip_common
import qok_common as common
from box.wheel import two_discs


@pytest.fixture(scope="module")
def frame() -> common.Frame:
    return common.Frame(skip_common.layout((("tutorial", 3),)))


def test_the_mask_over_eeody_has_twelve_forms_with_the_y_kept_and_twenty_three_without():
    last = qok_mask.forms(qok_mask.MASKED, qok_mask.LAST)
    every = qok_mask.forms(qok_mask.MASKED, qok_mask.ANY)

    assert len(last) == 12 and len(every) == 23 and last < every
    assert {"eeody", "eedy", "eey", "edy", "ey", "y"} <= last
    assert "ye" not in every and "dey" not in every and "eeo" in every - last


def test_a_word_is_split_at_its_longest_stem_by_units():
    assert qok_mask.split(("q", "o", "k", "e", "e", "d", "y")) == qok_mask.Split("qok", "eedy", ("e", "e", "d", "y"))
    assert qok_mask.split(("sh", "e", "d", "y")).stem == "sh"
    assert qok_mask.split(("s", "ain")) == qok_mask.Split("s", "ain", ("ain",))
    assert qok_mask.split(("a", "r")).stem == "" and qok_mask.split(("ch",)).end == ""


def test_every_word_of_the_text_is_split_into_what_it_spells(frame):
    words = qok_mask.split_words(frame)

    assert all(word.stem + word.end == token.readings[0] for word, token in zip(words, frame.tokens))


def test_the_greedy_cover_takes_the_item_that_writes_most_first():
    ends = collections.Counter({"edy": 5, "al": 3, "x": 2})
    taken = qok_mask.greedy(ends, [tuple("dal"), tuple("oteeody"), tuple("qq")])

    assert [number for number, _ in taken] == [1, 0] and taken[-1][1] == 0.8


def test_two_labellings_that_go_together_share_their_entropy_and_free_ones_nothing():
    stems = np.array(["a", "a", "b", "b"])

    assert qok_mask.information(stems, np.array(["x", "x", "y", "y"])) == pytest.approx(1.0)
    assert qok_mask.information(stems, np.array(["x", "y", "x", "y"])) == pytest.approx(0.0)


def test_a_mark_that_goes_with_the_stretch_has_a_chi_square_and_an_even_one_none():
    stretches, pages = np.array([0, 0, 1, 1]), np.zeros(4, dtype=int)

    assert qok_mask.chi_square(np.array([1.0, 1.0, 0.0, 0.0]), stretches, pages) == pytest.approx(4.0)
    assert qok_mask.chi_square(np.array([1.0, 0.0, 1.0, 0.0]), stretches, pages) == pytest.approx(0.0)


def test_a_disc_that_stands_at_unwritten_words_writes_no_more_and_a_broken_path_no_less(frame):
    discs = two_discs.Discs.drawn()
    found = common.written(common.ways_of(discs, frame.vocabulary), discs, frame)
    moves, stands, breaks = (common.paths(found.turns, frame, unwritten=kind) for kind in common.UNWRITTEN)
    free, held = common.STEPS.index(common.FREE), common.STEPS.index(0)

    assert (stands <= moves).all() and (moves <= breaks).all()
    assert (stands[..., free] == moves[..., free]).all() and (stands[..., held] == moves[..., held]).all()
    assert (breaks[..., free] == moves[..., free]).all() and (stands < moves).any() and (moves < breaks).any()


def test_a_path_breaks_at_a_word_no_turn_writes():
    turns = np.zeros((len(common.LEVELS), 3, two_discs.PLACES), dtype=bool)
    turns[:, 0, 5] = turns[:, 2, 40] = True

    class OneLine:
        unit_names = ("text",)

        def padded(self, context):
            return np.array([[0, 1, 2]])

        def group_units(self, context):
            return np.array([0])

    counted = {kind: common.paths(turns, OneLine(), unwritten=kind)[0, 0, 0] for kind in common.UNWRITTEN}

    assert counted["moves"].tolist() == [1, 1, 1, 1, 2]
    assert counted["stands"].tolist() == [1, 1, 1, 1, 2]
    assert counted["breaks"].tolist() == [2, 2, 2, 2, 2]
