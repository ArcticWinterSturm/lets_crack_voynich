"""
The probe of two pointers: the stems, the window, the map against words built by hand, the bench as a switch.

Run from the repo:
    PYTHONPATH=scripts:workbench/b0/2026-12-07_disky:workbench/b0/2026-12-08_vynech timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest workbench/b0/2026-12-08_vynech/test_two_pointers.py -q
"""

import numpy as np
import pytest

import skip_common
import two_pointers as pointers
from box.wheel import two_discs

ROW = pointers.SHAPES["head.row + tail.row"]


@pytest.fixture(scope="module")
def where() -> skip_common.Layout:
    return skip_common.layout((("tutorial", 3),))


@pytest.fixture(scope="module")
def drawn() -> two_discs.Discs:
    return two_discs.Discs.drawn()


def test_the_first_pointer_takes_qok_at_the_r_of_the_fourth_quarter(drawn):
    stems = pointers.heads(drawn, ROW, "bare")

    assert stems["qok"] == {54 % 17} and stems["qo"] == {53 % 17} and "qoka" not in stems
    assert pointers.heads(drawn, pointers.SHAPES["sign + tail.row"], "bare")["k"] == {6}
    assert set(stems) <= set(pointers.heads(drawn, ROW, "slack"))


def test_the_window_holds_a_tail_of_oteeody_at_the_turns_that_bring_it_there(drawn):
    found = set()
    for turn in range(two_discs.PLACES):
        stood = drawn.standing(turn, pointers.DIAL, slack=0.5, nest=two_discs.INNER)
        plain, left_out, *_ = pointers.tails(stood, pointers.window_place(0), ROW, "bare")
        for piece in plain:
            if piece.endswith("ody"):
                assert piece.replace("o", "") in left_out and piece not in left_out
                found.add(piece)
    assert found, "some turn brings oteeody under the first o of the row"
    print(sorted(found))


def test_the_map_is_every_stem_with_the_piece_cut_in_the_window(where, drawn):
    written = pointers.written_map(drawn, where.text, "bare")
    stems = pointers.heads(drawn, ROW, "bare")

    for turn in (3, 20, 41):
        stood = drawn.standing(turn, pointers.DIAL, slack=0.5, nest=two_discs.INNER)
        for o, offset in enumerate(pointers.OFFSETS):
            for step, pieces in enumerate(pointers.tails(stood, pointers.window_place(offset), ROW, "bare")):
                words = {stem + piece for stem in stems for piece in pieces}
                wanted = [any(reading in words for reading in token.readings) for token in where.text.tokens]
                assert written[turn, o, step].tolist() == wanted
    in_window = pointers.windows(written)
    assert (in_window[:, 0] == written[:, pointers.OFFSETS.index(0)]).all()
    assert (in_window[:, 4] == written.any(axis=1)).all() and (in_window[:, 2] <= in_window[:, 4]).all()


def test_the_step_as_a_setting_never_writes_less_than_either_copy(where, drawn):
    sums = pointers.unit_sums(pointers.windows(pointers.written_map(drawn, where.text, "bare")), where)
    never, always, section = (sums[0, :, :, pointers.RULES.index(rule), 0] for rule in ("never", "always", "section"))

    assert sums.shape == (3, 5, len(pointers.SHAPES), len(pointers.RULES), 1)
    assert (section >= never).all() and (section >= always).all()
    assert (np.diff(never, axis=0) >= 0).all(), "a wider window writes at least as much"


def test_a_bench_is_dropped_from_its_word_and_flips_the_setting(where):
    stripped, marks = pointers.without_bench(where)
    with_bench = [token for token in where.text.tokens if any(pointers.BENCH.search(r) for r in token.readings)]

    assert marks.sum() == len(with_bench) > 0
    assert not any(pointers.BENCH.search(r) for token in stripped.text.tokens for r in token.readings)
    never = np.zeros((2, 5, len(marks)), dtype=bool)
    always = np.zeros((2, 5, len(marks)), dtype=bool)
    never[0, :, ~marks] = True
    always[0, :, marks] = True
    found = pointers.bench_sums(never, always, stripped, marks)
    ignored, toggle_on, toggle_word, new_turn = found[:, 0, 0, :]
    assert toggle_word.tolist() == [len(marks), marks.sum()], "every word: the bench words with the other setting"
    assert ignored[0] < len(marks) and new_turn[0] >= ignored[0] and toggle_on[0] >= 0
