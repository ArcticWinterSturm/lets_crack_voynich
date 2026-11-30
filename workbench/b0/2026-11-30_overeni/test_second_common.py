"""
Tests of second_common. Run from data/:
PYTHONPATH=../scripts:../workbench/b0/2026-11-30_overeni timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-11-30_overeni/test_second_common.py -q
"""

from __future__ import annotations

import random
from collections import Counter

import second_common as common


def test_split_takes_the_last_run_and_what_follows() -> None:
    assert common.split_at_last_run(("q", "o", "k", "e", "e", "d", "y")) == (2, ("d", "y"))
    assert common.split_at_last_run(("o", "k", "e", "o", "d", "y")) == (1, ("o", "d", "y"))
    assert common.split_at_last_run(("ch", "e", "k", "e", "e", "y")) == (2, ("y",))


def test_split_knows_no_ending_and_no_run() -> None:
    assert common.split_at_last_run(("o", "k", "e", "e")) is None
    assert common.split_at_last_run(("d", "aiin")) is None


def test_ch_and_sh_are_not_a_run_of_e() -> None:
    assert common.split_at_last_run(("ch", "d", "y")) is None
    assert common.endings_by_run([("sh", "e", "d", "y"), ("ch", "e", "e", "e", "y")]) == {1: Counter({("d", "y"): 1}), 2: Counter(), 3: Counter({("y",): 1})}


def test_jensen_shannon_bounds() -> None:
    left = Counter({("y",): 3, ("l",): 1})
    assert common.jensen_shannon(left, left) == 0
    assert abs(common.jensen_shannon(left, Counter({("n",): 5})) - 1) < 1e-12


def test_sample_keeps_the_lengths_and_takes_the_nearest_missing() -> None:
    pools = common.by_length([("o",), ("d", "y"), ("o", "l"), ("q", "o", "k", "y")])
    drawn = common.sample_of_lengths(pools, [1, 2, 3, 9], random.Random(1))
    assert [len(units) for units in drawn] == [1, 2, 2, 4]


def test_marks_of_the_row_are_not_written() -> None:
    assert common.is_written(("s", "al", "y"))
    assert not common.is_written(("v", "s"))
    assert not common.is_written(("@170;",))
    assert not common.is_written(())


def test_wheel_items_of_ring_1() -> None:
    items = common.wheel_items((1,), common.MIN_WORD_UNITS)
    texts = [common.text_of(units) for _, units in items]
    assert "saly" in texts and "qokar" in texts
    assert all(len(units) >= 2 for _, units in items)
