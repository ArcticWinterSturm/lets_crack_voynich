"""setting_reader: Latin written with a secret turn of the wheel for every label is read back, the turns are found."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.slovo import move_reader as one_disc
from analysis.slovo import setting_reader as reader

SYMBOLS = 34
LINES = [[(0,)] * 12 for _ in range(120)]
KINDS = np.zeros(SYMBOLS, dtype=np.int64)
LABELS = np.arange(len(LINES)) % 6


@pytest.fixture(scope="module")
def planted():
    return reader.planted(LINES, KINDS, LABELS, np.random.default_rng(3), "letters")


def test_the_planted_symbol_stands_for_one_letter_under_the_turn_of_its_label(planted):
    lines, letters, secret = planted
    places: dict[int, set[int]] = {}
    at = 0
    for line, label in zip(lines, LABELS):
        for word in line:
            for symbol in word:
                places.setdefault(symbol, set()).add((letters[at] + secret[label]) % reader.PLACES)
                at += 1

    assert at == len(letters)
    assert all(len(found) == 1 for found in places.values())


def test_the_shares_of_what_a_symbol_stands_for_sum_to_one(planted):
    lines, _, _ = planted
    uni, transition = one_disc.language_chain("latin")
    symbols, there = one_disc.padded(lines)
    table = reader.disc_reader.by_kind(np.random.default_rng(2).dirichlet(np.ones(SYMBOLS), reader.PLACES), KINDS)
    for name in reader.READERS:
        logs, posterior = reader.read(symbols, there, table, uni, transition, name)

        assert logs.shape == (len(lines),)
        assert (logs < 0).all()
        assert posterior[there].sum(1) == pytest.approx(np.ones(int(there.sum())))


def test_a_row_keeps_the_label_of_its_line():
    rows, names = reader.labelled(["f66r"], "core", "page")

    assert set(names) == {"f66r"}
    assert len(rows) == len(names)
    with pytest.raises(ValueError):
        reader.labelled(["f66r"], "core", "paragraph")


@pytest.mark.integration
@pytest.mark.timeout(500)
def test_the_secret_turns_are_found_and_the_letters_given_back(planted):
    lines, letters, secret = planted
    uni, transition = one_disc.language_chain("latin")
    rng = np.random.default_rng(1)
    value, table, turns = reader.fitted(lines, KINDS, LABELS, uni, transition, "letters", rng, restarts=4)
    still, _, _ = reader.fitted(lines, KINDS, np.zeros(len(lines), dtype=np.int64), uni, transition, "letters", rng, restarts=4, turned=False)

    assert value > still + 0.2
    assert len(set(((turns.argmax(1) - secret) % reader.PLACES).tolist())) == 1
    assert reader.given_back(lines, table, turns, LABELS, uni, transition, "letters", letters) > 0.9
