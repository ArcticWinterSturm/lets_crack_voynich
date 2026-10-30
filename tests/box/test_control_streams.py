"""
box.control streams: under streams="row" a row draws from its own stream, so its numbers do not depend on the rows
measured before it or on their order; "row" is in the registration, "run" leaves the registration as it was.
"""

import random

import pytest

from box import control
from box.control import streams

RULE = control.Rule(holds="value >= 0", checks=(), power=None, show=("value",), prediction="none")


def drawn(data, rng: random.Random) -> dict:
    return {"value": rng.random()}


def started(mode: str) -> control.Control:
    run = control.Control("test", RULE, drawn, seed=7, streams=mode)
    run.header()
    return run


def test_a_row_draws_the_same_whatever_came_before_it():
    alone = started("row")
    alone.manuscript("hand 2", None)
    after = started("row")
    after.candidate("plant", "hand 1", None)
    after.manuscript("hand 1", None)
    after.manuscript("hand 2", None)
    assert after.rows[-1].values == alone.rows[0].values


def test_the_shared_stream_moves_with_the_rows_before():
    alone = started("run")
    alone.manuscript("hand 2", None)
    after = started("run")
    after.manuscript("hand 1", None)
    after.manuscript("hand 2", None)
    assert after.rows[-1].values != alone.rows[0].values


def test_the_null_of_a_row_has_its_own_stream():
    def null_texts(run: control.Control) -> list:
        return [None] * 5

    one, two = started("row"), started("row")
    row_one = one.manuscript("hand 1", None)
    two.candidate("plant", "hand 1", None)
    row_two = two.manuscript("hand 1", None)
    assert one.null(row_one, null_texts(one), "value").values == two.null(row_two, null_texts(two), "value").values


def test_row_streams_are_registered_and_run_streams_are_not():
    assert started("row").registration["streams"] == "row"
    assert "streams" not in started("run").registration
    assert started("row").sha != started("run").sha


def test_unknown_streams_fail():
    with pytest.raises(ValueError):
        control.Control("test", RULE, drawn, seed=7, streams="page")


def test_stream_is_the_derived_one():
    run = started("row")
    assert run.stream("plant", 0.2).random() == streams.rng(7, "plant", 0.2).random()
    assert streams.seed_of(7, "a", "bc") != streams.seed_of(7, "ab", "c")
