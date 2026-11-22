"""untwist: a text written with a turning wheel and the alphabet in a secret order on the row is untwisted into places and read back."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.slovo import untwist

SYMBOLS = 40
LINES = [[(0,)] * 12 for _ in range(320)]
KINDS = np.zeros(SYMBOLS, dtype=np.int64)
TURNS = np.tile((np.arange(12) * 5) % untwist.PLACES, (len(LINES), 1))


@pytest.fixture(scope="module")
def planted():
    return untwist.planted(untwist.Text.of(LINES, TURNS), KINDS, np.random.default_rng(3))


def test_a_text_knows_its_symbols_turns_and_where_its_lines_start():
    lines = [[(1, 2), (3,)], [(4,), (5,)]]
    turns = np.array([[0, 0, 5], [0, 7, 0]])
    text = untwist.Text.of(lines, turns)

    assert text.symbols.tolist() == [1, 2, 3, 4, 5]
    assert text.turns.tolist() == [0, 0, 5, 0, 7]
    assert text.starts.tolist() == [True, False, False, True, False]


def test_a_planted_symbol_stands_on_one_row_and_a_letter_on_one_place(planted):
    text, letters, row_of = planted
    places = (row_of[text.symbols] - text.turns) % untwist.PLACES

    assert len({(int(letter), int(place)) for letter, place in zip(letters, places)}) == len(set(letters.tolist()))
    assert untwist.secret_order(letters, text, row_of)[letters].tolist() == places.tolist()


def test_the_truth_scores_above_rows_dealt_at_random(planted):
    text, letters, row_of = planted
    order = untwist.secret_order(letters, text, row_of)
    rng = np.random.default_rng(1)

    truth = untwist.scored(text, row_of, np.argsort(order))
    assert truth > untwist.scored(text, rng.integers(untwist.PLACES, size=SYMBOLS), np.argsort(order)) + 0.2 * len(letters)


def test_climbing_does_not_lower_the_score(planted):
    text, _, _ = planted
    rng = np.random.default_rng(2)
    rows, letters = rng.integers(untwist.PLACES, size=SYMBOLS), rng.permutation(untwist.PLACES)
    before = untwist.scored(text, rows, letters)
    rows = untwist.rows_climbed(text, rows, letters, rng)
    middle = untwist.scored(text, rows, letters)
    letters = untwist.letters_climbed(text, rows, letters)

    assert before <= middle <= untwist.scored(text, rows, letters)


def test_the_untwisted_places_keep_the_words_of_the_lines(planted):
    text, _, row_of = planted
    lines = [[(1, 2), (3,)], [(4,)]]
    small = untwist.Text.of(lines, np.array([[0, 5, 0], [3, 0, 0]]))
    sections = untwist.sections_of(small, np.arange(10), lines)

    assert sections == [[(1, 14), (3,)], [(1,)]]


@pytest.mark.integration
@pytest.mark.timeout(500)
def test_latin_on_a_row_in_a_secret_order_is_read_back(planted):
    text, letters, row_of = planted
    order = untwist.secret_order(letters, text, row_of)
    found = untwist.searched(text, SYMBOLS, np.random.default_rng(5))

    assert found.score >= untwist.scored(text, row_of, np.argsort(order)) - 1e-6
    assert float((found.letters[found.places(text)] == letters).mean()) > 0.9


def test_the_part_of_the_score_a_symbol_takes_part_in_moves_as_the_whole_score(planted):
    text, _, _ = planted
    rng = np.random.default_rng(4)
    rows, letters = rng.integers(untwist.PLACES, size=SYMBOLS), rng.permutation(untwist.PLACES)
    read = letters[(rows[text.symbols] - text.turns) % untwist.PLACES]
    for language in (untwist.language_of(), untwist.language_of("latin", triples=True), untwist.language_of("italian", triples=True)):
        for symbol in (0, 7, 23):
            part = untwist.language_of_rows(text, read, letters, np.flatnonzero(text.symbols == symbol), language)
            whole = np.array([spoken(text, with_row(rows, symbol, row), letters, language) for row in range(untwist.PLACES)])

            assert part - part[0] == pytest.approx(whole - whole[0])


def with_row(rows: np.ndarray, symbol: int, row: int) -> np.ndarray:
    out = rows.copy()
    out[symbol] = row
    return out


def spoken(text: untwist.Text, rows: np.ndarray, letters: np.ndarray, language: untwist.Language) -> float:
    """The language part of the score, every place counted."""
    read = letters[(rows[text.symbols] - text.turns) % untwist.PLACES]
    everywhere = np.arange(len(read))
    earlier, before = read[np.maximum(everywhere - 2, 0)], read[np.maximum(everywhere - 1, 0)]
    return float(language.terms(earlier[None, :], before[None, :], read[None, :], text.starts, text.seconds).sum())


def test_a_language_of_the_battery_is_scored_by_pairs_or_by_triples():
    pairs, triples = untwist.language_of("latin"), untwist.language_of("latin", triples=True)

    assert pairs.triples is None and pairs.reach == 1
    assert triples.triples.shape == (untwist.PLACES,) * 3 and triples.reach == 2
    assert np.exp2(triples.pairs).sum(1) == pytest.approx(np.ones(untwist.PLACES), abs=1e-2)
    with pytest.raises(ValueError):
        untwist.language_of("klingon")


def test_the_letters_to_plant_come_in_the_seventeen_classes():
    letters = untwist.letters_of("italian", 500)

    assert len(letters) == 500
    assert set(letters.tolist()) <= set(range(untwist.PLACES))
