"""
The probe of `qok-` as one fixed place: the ways against the tables of the component, the path against lines made by
hand.

Run from the repo:
    PYTHONPATH=scripts:workbench/b0/2026-12-07_disky:workbench/b0/2026-12-08_vynech:workbench/b0/2026-12-08_qok timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest workbench/b0/2026-12-08_qok/test_qok_common.py -q
"""

import numpy as np
import pytest

import skip_common
import qok_common as common
from box.wheel import two_discs

TURN = 65
ROW_CUT = two_discs.Shape("head.row", "tail.row")
ROW_TAIL = common.KINDS.index("tail.row")


@pytest.fixture(scope="module")
def frame() -> common.Frame:
    return common.Frame(skip_common.layout((("tutorial", 3),)))


@pytest.fixture(scope="module")
def discs() -> two_discs.Discs:
    return two_discs.Discs.drawn()


@pytest.fixture(scope="module")
def ways(frame, discs) -> dict[str, set[common.Way]]:
    return common.ways_of(discs, frame.vocabulary)


def row_cut_words(ways, slid: bool, skip: bool) -> set[str]:
    return {
        word
        for word, found in ways.items()
        for way in found
        if way.turn == TURN and way.stem_kind == 0 and way.kind == ROW_TAIL and way.slid <= slid and way.skip <= skip
    }


@pytest.mark.parametrize("slack", [0.0, 0.5])
@pytest.mark.parametrize("skip", [None, two_discs.Skip("o")])
def test_the_ways_of_the_row_cut_are_the_words_of_the_table_of_the_component(frame, discs, ways, slack, skip):
    table = discs.standing(TURN, slack=slack).table(ROW_CUT, skip).vocabulary()
    plain = discs.standing(TURN, slack=slack).table(ROW_CUT).vocabulary()

    assert row_cut_words(ways, bool(slack), skip is not None) == (table | plain) & frame.vocabulary.words


def test_the_spoke_of_qokar_writes_qokeeody_at_turn_65_and_qokeedy_with_the_o_left_out(discs, ways):
    fixed = {n for n, item in enumerate(discs.items(1)) if "".join(item) == common.FIXED}
    found = {
        word: {
            (way.skip, way.slid)
            for way in ways[word]
            if way.turn == TURN and way.outer in fixed and way.kind == ROW_TAIL
        }
        for word in ("qokeeody", "qokeody", "qokeedy")
    }

    assert (False, False) in found["qokeeody"]
    assert found["qokeody"] == {(False, True)}
    assert (True, False) in found["qokeedy"]


def test_an_inside_piece_holds_the_sign_under_the_spoke_and_touches_neither_end():
    lying = two_discs.Lying(4, 0, tuple("oteeody"), 3, 1, 1)
    inside = {
        piece for piece, kind, skip in common.pieces_of(lying) if common.KINDS[kind] == common.INSIDE and not skip
    }

    assert inside == {"tee", "teeo", "teeod", "ee", "eeo", "eeod", "e", "eo", "eod"}
    assert ("ed", common.KINDS.index(common.INSIDE), True) in common.pieces_of(lying)


def test_a_level_without_slack_or_skip_refuses_the_ways_that_need_them():
    way = common.Way(0, 0, 0, "qok", 0, 4, 0, 0, True, False)

    assert [level.allows(way) for level in common.LEVELS] == [False, True, False, True, True, True, True]
    assert [level.allows(way._replace(skip=False, slid=True)) for level in common.LEVELS][:3] == [False, False, True]


def test_the_best_path_holds_where_it_can_and_moves_no_more_than_the_step():
    sets = [frozenset({5}), frozenset({5, 30}), frozenset(), frozenset({7}), frozenset({40})]

    assert common.best_path(sets, 0) == [5, 5, 5, 5, 5]
    assert common.best_path(sets, 1) == [5, 5, 6, 7, 7]
    assert common.best_path([frozenset({67}), frozenset({1})], 2) == [67, 1]


def test_the_paths_count_what_best_path_writes_line_by_line(frame, discs, ways):
    found = common.written(ways, discs, frame)
    counted = common.paths(found.turns, frame)
    level, context = 3, common.CONTEXTS.index("line")
    for s, step in enumerate(common.STEPS):
        total = 0
        for line in np.unique(frame.line_of):
            sets = [
                frozenset(np.flatnonzero(found.turns[level, number]))
                for number in np.flatnonzero(frame.line_of == line)
            ]
            path = common.best_path(sets, step)
            total += sum(turn in mine for turn, mine in zip(path, sets))
        assert counted[0, level, context, s] == total


def test_the_null_of_the_order_keeps_every_word_in_its_line(frame):
    order = common.new_order(frame, "order", np.random.default_rng(1))

    assert sorted(order) == list(range(len(frame.tokens)))
    assert (frame.line_of[order] == frame.line_of).all() and (order != np.arange(len(order))).any()


def test_the_null_of_the_q_places_moves_only_q_words_within_their_page(frame):
    order = common.new_order(frame, "q places", np.random.default_rng(1))
    moved = order != np.arange(len(order))

    assert (frame.klass[moved] >= 0).all() and (frame.klass[order[moved]] >= 0).all()
    assert (frame.page_of[order] == frame.page_of).all()
