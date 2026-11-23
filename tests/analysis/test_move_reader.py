"""move_reader: a word is cut into units, Latin written as moves is read back by the reader of moves and not by the reader of letters."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.slovo import move_reader as reader

SYMBOLS = 24
LINES = [[(0,)] * 12 for _ in range(130)]


@pytest.fixture(scope="module")
def planted():
    return reader.planted(LINES, SYMBOLS, np.random.default_rng(3))


@pytest.fixture(autouse=True)
def short_fit(monkeypatch):
    monkeypatch.setattr(reader, "RESTARTS", 6)
    monkeypatch.setattr(reader, "ROUNDS", 100)


def test_a_word_is_cut_into_the_fewest_units():
    assert reader.units_of(("q", "o", "k", "e", "e", "d", "y")) == [("qo", "", "k", "", "ee", "", "", "d", "", "y")]
    assert reader.units_of(("d", "a", "i", "i", "n")) == [("", "", "d", "", "", "a", "ii", "", "n", "")]
    assert [("".join(unit)) for unit in reader.units_of(("o", "l", "ch", "e", "d", "y"))] == ["ol", "chedy"]
    assert reader.units_of(("x",)) is None


def test_the_schemes_write_a_unit_as_its_symbols():
    unit = reader.parts_of(("q", "o", "k", "e", "e", "d", "y"))

    assert reader.symbols_of(unit, "core") == [("core", "kee")]
    assert reader.symbols_of(unit, "front") == [("front", "qok")]
    assert reader.symbols_of(unit, "core,ending") == [("core", "kee"), ("ending", "dy")]
    assert reader.symbols_of(unit, "front,ending") == [("front", "qok"), ("ending", "eedy")]
    with pytest.raises(ValueError):
        reader.symbols_of(unit, "word")


def test_across_joins_the_ending_of_a_word_to_the_front_of_the_next():
    words = [("q", "o", "k", "e", "e", "d", "y"), ("ch", "e", "o", "l"), ("o", "l", "ch", "e", "d", "y")]
    line = [[piece for unit in reader.units_of(word) for piece in reader.symbols_of(unit, reader.ACROSS)] for word in words]

    assert reader.across(line) == [
        (("seam", "^+qok"), ("core", "ee")),
        (("seam", "dy+ch"), ("core", "eo")),
        (("seam", "l+o"), ("core", "l|ch|e"), ("seam", "dy+$")),
    ]


def test_the_planted_moves_sum_to_the_letters_of_a_line(planted):
    lines, count, letters = planted

    assert count >= reader.PLACES
    assert len(letters) == reader.symbols_in(LINES)
    assert reader.symbols_in(lines) == reader.symbols_in(LINES)


@pytest.mark.integration
@pytest.mark.timeout(300)
def test_latin_written_as_moves_is_read_back_by_the_reader_of_moves_only(planted):
    lines, count, letters = planted
    uni, transition = reader.language_chain("latin")
    rng = np.random.default_rng(1)
    as_move, table = reader.fitted(lines, count, uni, transition, "move", rng)
    as_letter, plain = reader.fitted(lines, count, uni, transition, "letter", rng)

    assert as_move > as_letter + 0.2
    assert reader.given_back(lines, table, uni, transition, "move", letters) > 0.8
    assert reader.given_back(lines, plain, uni, transition, "letter", letters) < 0.3


def test_the_first_symbol_of_a_word_carries_the_standing_the_word_before_left():
    lines = reader.manuscript(["f66r"], "front|seam")
    first = [word[0][1] for line in lines for word in line]

    assert all(lines[at][0][0][1].startswith("S:") for at in range(3))
    assert {name.split(":")[0] for name in first} <= {"S", "Y", "N", "O"}
    assert any(name.startswith("Y:qok") for name in first)
    assert [len(line) for line in lines] == [len(line) for line in reader.manuscript(["f66r"], "front")]


@pytest.mark.integration
@pytest.mark.timeout(300)
def test_latin_written_by_the_seam_is_read_back_by_the_reader_of_the_seam():
    rng = np.random.default_rng(5)
    lines = [[(int(rng.integers(2)),) for _ in range(12)] for _ in range(130)]
    anew = np.array([True, False])
    plant, count, letters, planted_anew = reader.planted_by_seam(lines, anew, 3 * reader.PLACES, np.random.default_rng(3))
    uni, transition = reader.language_chain("latin")
    value, table = reader.fitted(plant, count, uni, transition, "seam", np.random.default_rng(1), planted_anew)

    assert planted_anew.sum() == count // 2
    assert reader.given_back(plant, table, uni, transition, "seam", letters, planted_anew) > 0.8
    assert value > reader.fitted(plant, count, uni, transition, "move", np.random.default_rng(1))[0] + 0.2


def test_a_table_gives_each_kind_of_symbol_its_own_shares():
    counts = np.ones((reader.PLACES, 4))
    table = reader.by_kind(counts, np.array([True, True, False, False]))

    assert np.allclose(table[:, :2].sum(1), 1) and np.allclose(table[:, 2:].sum(1), 1)
    assert np.allclose(reader.by_kind(counts, np.zeros(4, dtype=bool)).sum(1), 1)


def test_a_text_drawn_from_the_chain_has_the_lines_and_only_pairs_the_text_has():
    import random

    lines = [[(0,), (1,), (2,)], [(0,), (2,), (1,), (1,)]]
    drawn = reader.drawn_from_chain(lines, random.Random(1))
    pairs = {(0, 1), (1, 2), (0, 2), (2, 1), (1, 1)}

    assert [len(line) for line in drawn] == [3, 4]
    for line in drawn:
        row = [symbol for word in line for symbol in word]
        assert row[0] == 0
        assert all(pair in pairs or pair[0] == 2 and pair[1] == 0 for pair in zip(row, row[1:]))
