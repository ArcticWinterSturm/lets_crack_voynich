"""dial_quarters: a bench as a flag, the quarters moved on and set anew at a change, line 5 of f66r in its quarters."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.kolo import dial_sieve as ds
from analysis.kolo import dial_sweep as sweep
from analysis.kolo import dial_quarters as quarters


@pytest.fixture(scope="module")
def text() -> ds.Text:
    return ds.Text.of(["f66r"], benches=True)


def tables_of(*written: tuple[int, int]) -> np.ndarray:
    """One type of word per pair of quarters, written in that pair only."""
    tables = np.zeros((len(written), quarters.QUARTERS, quarters.QUARTERS), dtype=bool)
    for kind, (of_3, of_4) in enumerate(written):
        tables[kind, of_3, of_4] = True
    return tables


def test_a_bench_is_spelt_as_its_gallows_or_left_out():
    word = (("ch", "ckh", "y"), ("ch", "cth", "y"))

    assert quarters.unbenched(word, "gallows") == (("ch", "k", "y"), ("ch", "t", "y"))
    assert quarters.unbenched(word, "drop") == (("ch", "y"),)
    assert quarters.unbenched((("o", "k", "al"),), "gallows") == (("o", "k", "al"),)


def test_the_quarters_move_on_by_the_rule_at_a_change():
    tables = tables_of((0, 0), (1, 0))
    kinds = np.array([0, 0, 1, 1])
    still = np.zeros(4, dtype=bool)
    changed = np.array([False, False, True, False])

    assert quarters.follow(tables, kinds, still, (1, 0)) == 2
    assert quarters.follow(tables, kinds, changed, (1, 0)) == 4
    assert quarters.follow(tables, kinds, changed, (0, 1)) == 2


def test_the_word_at_a_change_is_written_before_or_after_it():
    tables = tables_of((0, 0), (1, 0))
    changed = np.array([False, True, False])

    assert quarters.follow(tables, np.array([0, 1, 1]), changed, (1, 0)) == 3
    assert quarters.follow(tables, np.array([0, 0, 1]), changed, (1, 0)) == 3


def test_a_change_sets_the_quarters_anew_for_the_stretch():
    tables = tables_of((0, 0), (2, 3))
    kinds = np.array([0, 0, 1, 1, 0])

    assert quarters.stretches(tables, kinds, np.zeros(5, dtype=bool), 0) == 3
    assert quarters.stretches(tables, kinds, np.array([False, False, True, False, True]), 0) == 5
    assert quarters.stretches(tables, kinds, np.array([False, False, False, True, False]), 0) == 3
    assert quarters.stretches(tables, kinds, np.array([False, False, True, False, False]), 0) == 4
    assert quarters.stretches(tables, kinds, np.array([False, False, True, False, False]), 1) == 3


def test_line_5_of_f66r_is_written_with_the_dials_in_its_quarters(text):
    program = sweep.grown_of("5.3.19.86")
    tables = quarters.written_in_quarters(program, text, "gallows")
    whole = next(kind for kind, spellings in enumerate(text.types) if ("q", "o", "k", "e", "e", "o", "d", "y") in spellings)

    assert tables[whole, 3, 0]


def test_a_word_written_in_some_quarters_is_written_at_all(text):
    program = sweep.grown_of("5.3.19.86")
    pieces = sweep.pieces_of(program, ds.SIGN)
    tables = quarters.written_in_quarters(program, text, "gallows")

    for kind in np.flatnonzero(tables.any(axis=(1, 2))):
        spelt = quarters.unbenched(text.types[kind], "gallows")
        assert sweep.ends(spelt, program.first, pieces, sweep.ANYWHERE).any()


def test_the_stretches_are_more_uneven_with_a_change_off_the_middle():
    assert quarters.uneven((np.zeros(4, dtype=bool),)) == 1.0
    assert quarters.uneven((np.array([False, False, True, False]),)) == 0.5
    assert quarters.uneven((np.array([False, True, False, False]),)) == 0.625


def test_two_changes_side_by_side_leave_most_words_in_one_state():
    assert quarters.in_majority((np.array([False, False, True, False]),)) == 0.5
    assert quarters.in_majority((np.array([False, True, True, False]),)) == 0.75
