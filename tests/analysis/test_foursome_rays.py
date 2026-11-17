"""foursome_rays: a word is letters in a row each read in the quarter its place in the foursome gives, and a text written under the turn 1234 is written whole under it."""

from __future__ import annotations

import random

import pytest

from analysis.kolo import dial_foursome as foursome
from analysis.kolo import foursome_rays as rays

ROUND = (0, 1, 2, 3)
ACROSS = (0, 2, 1, 3)


@pytest.fixture(autouse=True)
def rings_3_and_4_turn():
    rays.TURNING = (3, 4)
    yield
    rays.TURNING = (3, 4)


def test_a_word_of_two_pieces_moves_the_place_in_the_foursome_on_by_two():
    ends = ((0b010, 0, 0), (0, 0b1000, 0), (0, 0, 0), (0, 0, 0))

    assert rays.moved(3, ends, ROUND) == 1 << (rays.QUARTERS * 0 + 2)
    assert rays.moved(3, ends, ACROSS) == 0


def test_a_word_no_quarter_writes_moves_nothing():
    assert rays.moved(2, ((0, 0),) * rays.QUARTERS, ROUND) == 0


def test_a_ring_as_drawn_offers_what_the_ray_through_a_sign_crosses():
    assert ("s", "a", "l", "y") in rays.on_ray(1, 0, "whole")[1]
    assert rays.on_ray(1, 0, "whole")[14] == frozenset()
    assert ("s", "a", "l", "y") in rays.offered(1, 0, "whole")[0]
    assert ("q", "o", "k", "a", "r") in rays.offered(1, 0, "whole")[3]


def test_the_ray_through_the_sign_a_beak_is_set_on_crosses_the_beak():
    for ring in (3, 4):
        for setting in (0, 17, 40, 67):
            assert ("v",) in rays.on_ray(ring, setting, "whole")[setting]
    assert rays.on_ray(3, 0, "whole") != rays.on_ray(3, 17, "whole")


def test_a_text_written_under_the_turn_round_the_row_is_written_whole_under_it():
    lines, _ = rays.write((3, 4), "whole", random.Random(5), 2)
    words = [(word,) for line in lines for word in line]
    known = {spellings: rays.moves(spellings, (3, 4), "whole", [ROUND]) for spellings in words}

    for line in lines:
        written = rays.in_rows([known[(word,)][ROUND] for word in line], rays.HELD, foursome.ON)
        assert written.max() == len(line)
