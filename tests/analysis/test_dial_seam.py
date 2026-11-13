"""dial_seam: what meets at one standing, the share against the deals, the pieces of line 5 of f66r."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.kolo import dial_seam as seam
from analysis.kolo import dial_sieve as ds
from analysis.kolo import dial_sweep as sweep


@pytest.fixture(scope="module")
def text() -> ds.Text:
    return ds.Text.of(["f66r"], benches=True)


def test_two_pieces_meet_when_some_standing_copies_both():
    ends = np.zeros((2, 4, 4), dtype=bool)
    starts = np.zeros((2, 4, 4), dtype=bool)
    ends[0, 1, 2] = ends[1, 3, 3] = True
    starts[0, 1, 2] = starts[1, 0, 0] = True

    assert seam.met(ends, starts).tolist() == [[True, False], [False, False]]
    assert seam.met(ends, np.roll(starts, (2, 1), axis=(1, 2))).tolist() == [[False, False], [True, False]]


def test_the_z_is_the_text_less_its_deals():
    assert seam.z_of(30, 100, 300, 1000) == 0.0
    assert seam.z_of(50, 100, 300, 1000) > 3
    assert seam.z_of(10, 100, 300, 1000) < -3
    assert seam.z_of(0, 0, 3, 10) == 0.0
    assert seam.z_of(5, 5, 50, 50) == 0.0


def test_line_5_of_f66r_has_its_two_pieces_at_one_standing(text):
    program = sweep.grown_of("5.3.19.86")
    words = seam.open_words(text)
    end = seam.Cut.of(program.parts_4[0], program.dials, ds.SIGN, words)
    start = seam.Cut.of(program.parts_3[0], program.dials, ds.SIGN, words)
    whole = [word for word in words if ("q", "o", "k", "e", "e", "o", "d", "y") in word][0]

    assert start.starts[words.index(whole), start.pieces.index(("q", "o", "k"))]
    assert end.ends[words.index(whole), end.pieces.index(("e", "e", "o", "d", "y"))]
    assert seam.met(end.where, start.where)[end.pieces.index(("e", "e", "o", "d", "y")), start.pieces.index(("q", "o", "k"))]


def test_the_neighbours_at_one_setting_are_among_those_with_the_pieces(text):
    program = sweep.grown_of("5.3.19.86")
    words = seam.open_words(text)
    end = seam.Cut.of(program.parts_4[0], program.dials, ds.SIGN, words)
    start = seam.Cut.of(program.parts_3[0], program.dials, ds.SIGN, words)
    table = seam.Neighbours.of(text, [], words)
    have = table.have(end, start)
    together = seam.met(end.where, start.where)

    got, of, got_dealt, of_dealt = table.shares(end, start, have, together)
    everything = table.shares(end, start, have, np.ones_like(together))

    assert table.counts.shape[1] == 1 and table.counts[:, 0].sum() > 100
    assert 0 < got <= of == everything[0] == everything[1]
    assert (got_dealt, of_dealt) == (0, 0)
    assert "qokeeody | qokeody" in " ".join(table.shown(end, start, together, words, most=50))
