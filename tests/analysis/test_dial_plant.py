"""dial_plant: a procedure writes every word of its own text, the quarter moves on by one at the flagged words, a letter with no piece moves nothing."""

from __future__ import annotations

import random

import numpy as np
import pytest

from analysis.kolo import dial_sieve as ds
from analysis.kolo import dial_sweep as sweep
from analysis.kolo import dial_plant as plant

KEY = "5.3.19.86"
WORDS = 60
EVERY = 10


@pytest.fixture(scope="module")
def written() -> plant.Plant:
    return plant.write(sweep.grown_of(KEY), random.Random(7), WORDS, "state", EVERY)


def test_the_procedure_writes_every_word_of_its_own_text(written):
    score = sweep.scored(sweep.grown_of(KEY), written.text)

    assert score.open == WORDS
    assert score.in_rows == WORDS


def test_the_quarter_of_ring_3_moves_on_by_one_at_the_flagged_words(written):
    assert [at for at, flag in enumerate(written.flags) if flag] == list(range(EVERY - 1, WORDS, EVERY))
    for at in range(1, WORDS):
        before, after = written.states[at - 1], written.states[at]
        assert after[1] == before[1]
        assert after[0] == (before[0] + written.flags[at]) % sweep.COPIES


def test_the_letters_of_a_word_are_its_pieces_in_turn(written):
    for word, letters in zip(written.spelt, written.truth):
        assert [disc for disc, _, _ in letters] == [ds.DISCS[at % 2] for at in range(len(letters))]
        assert letters[0][2] == 0
        assert all(0 < at < len(word) for _, _, at in letters[1:])


def test_the_same_draw_writes_the_same_text():
    one = plant.write(sweep.grown_of(KEY), random.Random(3), 20, "free", EVERY)
    other = plant.write(sweep.grown_of(KEY), random.Random(3), 20, "free", EVERY)

    assert one.spelt == other.spelt
    assert one.states == (None,) * 20


def test_a_letter_with_no_piece_moves_nothing():
    nowhere = [(("d", "y"), np.zeros((sweep.PLACES, sweep.PLACES), dtype=bool))]
    place = {3: 5, 4: 9}

    assert plant.set_and_copy(nowhere, place, 3, 2, [0, 1, 2, 3], random.Random(1)) is None
    assert place == {3: 5, 4: 9}
