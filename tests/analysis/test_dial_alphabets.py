"""dial_alphabets: the letters that copy a piece, and a piece of their own, while the dials keep to their quarters."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.kolo import dial_sieve as ds
from analysis.kolo import dial_sweep as sweep
from analysis.kolo import dial_alphabets as alphabets


def test_a_piece_two_letters_copy_is_the_own_piece_of_neither(monkeypatch):
    shared = np.zeros((sweep.PLACES, sweep.PLACES), dtype=bool)
    shared[0, : sweep.SIGNS] = shared[1, : sweep.SIGNS] = True
    alone = np.zeros((sweep.PLACES, sweep.PLACES), dtype=bool)
    alone[2, : sweep.SIGNS] = True
    monkeypatch.setattr(sweep, "matrices", lambda part, dials, lies_on: [(("d", "y"), shared), (("o",), alone)])
    written, own = alphabets.shares(None, None, 3, ds.MIDDLE)

    assert written[0, 0] == pytest.approx(3 / sweep.SIGNS)
    assert own[0, 0] == pytest.approx(1 / sweep.SIGNS)
    assert written[1:].sum() == 0


def test_a_part_that_copies_nothing_has_no_letters(monkeypatch):
    monkeypatch.setattr(sweep, "matrices", lambda part, dials, lies_on: [])
    written, own = alphabets.shares(None, None, 4, ds.MIDDLE)

    assert written.shape == (sweep.COPIES, sweep.COPIES)
    assert written.sum() == own.sum() == 0


def test_the_best_part_of_ring_3_gives_twelve_letters_of_seventeen_a_piece_of_their_own():
    written, own = alphabets.shares(ds.parts_of(3)[169], ds.dial_pairs()[9], 3, ds.MIDDLE)

    assert own.max() == pytest.approx(12 / sweep.SIGNS)
    assert (own <= written + 1e-9).all()
