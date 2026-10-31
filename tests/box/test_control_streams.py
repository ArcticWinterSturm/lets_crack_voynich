"""
box.control streams: under streams="row" a row draws from its own stream, so its numbers do not depend on the rows
measured before it or on their order; "row" is in the registration, "run" leaves the registration as it was.
"""

import sys
import random
import subprocess
from pathlib import Path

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


def test_the_stream_is_the_same_in_another_process():
    code = "from box.control import streams; print(streams.rng(25, 'latin', 3).random(), streams.np_rng(25, 'latin').random())"
    scripts = Path(__file__).resolve().parents[2] / "scripts"
    runs = {subprocess.run([sys.executable, "-c", code], env={"PYTHONPATH": str(scripts), "PYTHONHASHSEED": seed}, capture_output=True, text=True, check=True).stdout for seed in ("1", "2")}
    assert len(runs) == 1


def test_salt_zero_is_the_registered_draw_and_a_salt_draws_anew():
    plain = streams.rng(7, "plant", 0.2).random()
    with streams.salted(0):
        assert streams.rng(7, "plant", 0.2).random() == plain
    with streams.salted(1):
        one = streams.rng(7, "plant", 0.2).random()
        assert streams.salted_seed(7) != 7
    with streams.salted(2):
        two = streams.rng(7, "plant", 0.2).random()
    assert len({plain, one, two}) == 3
    assert streams.rng(7, "plant", 0.2).random() == plain and streams.salted_seed(7) == 7


def test_a_salt_reaches_both_streams_of_a_control():
    plain = started("run")
    plain.manuscript("hand 1", None)
    row = started("row")
    row.manuscript("hand 1", None)
    with streams.salted(3):
        salted_run, salted_row = started("run"), started("row")
        salted_run.manuscript("hand 1", None)
        salted_row.manuscript("hand 1", None)
    assert salted_run.rows[0].values != plain.rows[0].values and salted_row.rows[0].values != row.rows[0].values
    assert salted_run.registration["salt"] == 3 and "salt" not in plain.registration


def test_salts_do_not_nest():
    with streams.salted(1), pytest.raises(ValueError):
        with streams.salted(2):
            pass
    assert streams.SALT == 0
