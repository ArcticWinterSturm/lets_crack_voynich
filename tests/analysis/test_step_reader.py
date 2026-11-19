"""step_reader: Latin written with the wheel turned by a secret step after every word is read back under that step only."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.slovo import step_reader as reader
from analysis.slovo import move_reader as one_disc

SYMBOLS = 34
LINES = [[(0,)] * 12 for _ in range(120)]
KINDS = np.zeros(SYMBOLS, dtype=np.int64)
EACH_LINE = np.arange(len(LINES))
SECRET = (5,)


@pytest.fixture(scope="module")
def planted():
    return reader.planted(LINES, KINDS, EACH_LINE, SECRET, np.random.default_rng(3), "letters")


def test_the_words_are_counted_from_the_start_of_their_stretch():
    lines = [[(1, 2), (3,)], [(4,), (5, 6), (7,)], [(8,)]]

    assert reader.word_numbers(lines, np.array([0, 1, 2])).tolist() == [[0, 0, 1, 0], [0, 1, 1, 2], [0, 0, 0, 0]]
    assert reader.word_numbers(lines, np.array([0, 0, 1])).tolist() == [[0, 0, 1, 0], [2, 3, 3, 4], [0, 0, 0, 0]]


def test_a_kind_of_symbols_is_turned_by_its_own_step():
    symbols = np.array([[0, 1, 0, 1]])
    words = np.array([[0, 0, 1, 1]])

    assert reader.offsets_of(symbols, words, np.array([0, 1]), (3, 16)).tolist() == [[0, 0, 3, 16]]
    assert reader.offsets_of(symbols, np.array([[6, 6, 7, 7]]), np.array([0, 1]), (3, 16)).tolist() == [[1, 11, 4, 10]]


def test_the_planted_symbol_stands_for_one_letter_turned_by_the_number_of_its_word(planted):
    lines, letters = planted
    places: dict[int, set[int]] = {}
    at = 0
    for line in lines:
        for number, word in enumerate(line):
            for symbol in word:
                places.setdefault(symbol, set()).add((letters[at] + number * SECRET[0]) % reader.PLACES)
                at += 1

    assert at == len(letters)
    assert all(len(found) == 1 for found in places.values())


def test_the_shares_of_what_a_symbol_stands_for_sum_to_one(planted):
    lines, _ = planted
    uni, transition = one_disc.language_chain("latin")
    symbols, there = one_disc.padded(lines)
    offsets = reader.offsets_of(symbols, reader.word_numbers(lines, EACH_LINE), KINDS, SECRET)
    table = reader.disc_reader.by_kind(np.random.default_rng(2).dirichlet(np.ones(SYMBOLS), reader.PLACES), KINDS)
    for name in reader.READERS:
        likelihood, posterior = reader.read(symbols, there, offsets, table, uni, transition, name)

        assert likelihood < 0
        assert posterior[there].sum(1) == pytest.approx(np.ones(int(there.sum())))


@pytest.mark.integration
@pytest.mark.timeout(500)
def test_the_secret_step_reads_the_text_and_no_step_does_not(planted):
    lines, letters = planted
    uni, transition = one_disc.language_chain("latin")
    rng = np.random.default_rng(1)
    symbols, there = one_disc.padded(lines)
    words = reader.word_numbers(lines, EACH_LINE)
    found = {}
    for step in (0, 5):
        offsets = reader.offsets_of(symbols, words, KINDS, (step,))
        value, table = reader.fitted(symbols, there, offsets, KINDS, uni, transition, "letters", rng, restarts=4)
        found[step] = (value, reader.given_back(lines, offsets, table, uni, transition, "letters", letters))

    assert found[5][0] > found[0][0] + 0.2
    assert found[5][1] > 0.9
    assert found[0][1] < 0.3
