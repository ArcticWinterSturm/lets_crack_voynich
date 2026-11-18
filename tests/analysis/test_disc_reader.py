"""disc_reader: Latin written with two discs set in turn is read back by the reader of two discs and not by the reader of one."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.slovo import disc_reader as reader
from analysis.slovo import move_reader as one_disc

SYMBOLS = 24
LINES = [[(0,)] * 12 for _ in range(130)]
KINDS = np.zeros(SYMBOLS, dtype=np.int64)


@pytest.fixture(scope="module")
def planted():
    return reader.planted(LINES, KINDS, np.random.default_rng(3), discs=2)


@pytest.fixture(autouse=True)
def short_fit(monkeypatch):
    monkeypatch.setattr(reader, "ROUNDS", 100)


def test_the_planted_symbols_are_the_moves_from_the_letter_two_back(planted):
    lines, letters = planted
    moves: dict[int, set[int]] = {}
    at = 0
    for line in lines:
        row = [symbol for word in line for symbol in word]
        for place, symbol in enumerate(row):
            before = letters[at + place - 2] if place >= 2 else 0
            moves.setdefault(symbol, set()).add((letters[at + place] - before) % reader.PLACES)
        at += len(row)

    assert at == len(letters) == one_disc.symbols_in(LINES)
    assert all(len(found) == 1 for found in moves.values())
    assert len({move for found in moves.values() for move in found}) == reader.PLACES


def test_a_kind_with_fewer_symbols_than_moves_cannot_be_planted():
    with pytest.raises(ValueError):
        reader.symbols_of_moves(np.arange(reader.PLACES - 1), np.random.default_rng(1))


def test_the_expected_counts_are_one_a_symbol(planted):
    lines, _ = planted
    uni, transition = one_disc.language_chain("latin")
    symbols, there = one_disc.padded(lines)
    table = reader.by_kind(np.random.default_rng(2).dirichlet(np.ones(SYMBOLS), reader.PLACES), KINDS)
    counts = np.zeros((reader.PLACES, SYMBOLS))

    likelihood = reader.expected(symbols, there, table, uni, transition, counts)

    assert likelihood < 0
    assert counts.sum() == pytest.approx(there.sum())


def test_the_table_shares_its_rows_inside_a_kind():
    kinds = np.array([0, 0, 1, 1, 1])
    table = reader.by_kind(np.ones((reader.PLACES, 5)), kinds)

    assert table[:, :2].sum(1) == pytest.approx(np.ones(reader.PLACES))
    assert table[:, 2:].sum(1) == pytest.approx(np.ones(reader.PLACES))


def test_short_lines_are_left_out():
    assert reader.long_enough([[(1,), (2,)], [(1, 2), (3,)], [(4,)]]) == [[(1, 2), (3,)]]


@pytest.mark.integration
@pytest.mark.timeout(500)
def test_latin_written_with_two_discs_is_read_back_by_the_reader_of_two_discs_only(planted):
    lines, letters = planted
    uni, transition = one_disc.language_chain("latin")
    rng = np.random.default_rng(1)
    two, table = reader.fitted(lines, KINDS, uni, transition, "two discs", rng, restarts=8)
    one, single = reader.fitted(lines, KINDS, uni, transition, "one disc", rng, restarts=4)

    assert two > one + 0.2
    assert reader.given_back(lines, table, uni, transition, "two discs", letters) > 0.9
    assert reader.given_back(lines, single, uni, transition, "one disc", letters) < 0.3
