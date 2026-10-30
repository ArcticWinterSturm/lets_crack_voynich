import random

import numpy as np
import pytest

from analysis.f66r import qline_moves as qm
from analysis.f66r import line_sign_turn as lst


@pytest.fixture(scope="module")
def loaded():
    lst.setup()
    return lst.STATE


def test_turn_zero_is_the_wheel_as_drawn(loaded):
    base = qm.build_moves(loaded["geometry"], "thread", lst.SKIPS)
    assert lst.moves_of("T34", 0)[1].neighbours == base.neighbours
    assert lst.moves_of("T34", lst.STEPS)[1].neighbours == base.neighbours


def test_turned_thread_from_qokar_moves_off_sheky(loaded):
    geometry = loaded["geometry"]
    board = loaded["boards"][0]
    qokar = geometry.index(1, 39)
    texts = lambda delta: {board.texts[t] for label, t in lst.moves_of("T34", delta)[1].neighbours[qokar] if label.startswith("thread r4")}
    assert "sheky" in texts(0)
    assert "teodar" in texts(5) and "sheky" not in texts(5)


def test_sign_places_on_the_row(loaded):
    assert lst.row_places("y") == [lst.Y_PLACE]
    assert lst.row_places("p") == lst.row_places("f")
    assert lst.row_places("sh") == []


def test_consistency_sees_a_shared_turn_and_not_a_shuffled_one():
    rng = np.random.default_rng(1)
    signs = [s for s in "aabbccddee" for _ in range(2)]
    matrix = rng.integers(0, 5, size=(len(signs), lst.STEPS))
    for j, s in enumerate(signs):
        matrix[j, 7 * (ord(s) - 96)] += 12
    lst.PLACES.update({s: [] for s in set(signs)})
    real = lst.measure((matrix, signs), random.Random(2))
    shuffled = list(signs)
    random.Random(3).shuffle(shuffled)
    assert real["z cons"] > 3
    assert lst.measure((matrix, shuffled), random.Random(2))["z cons"] < real["z cons"]
