"""
order_common.py: the set of a word, the signed step, the nulls keep the sets, a planted walk is short steps.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-11-25_poradi/test_order_common.py -q
"""

from __future__ import annotations

import random

import numpy as np

import order_common as order

ITEMS = order.items_of(1)
QOKAR = ITEMS.index(("q", "o", "k", "ar"))


def test_a_word_starting_as_qokar_stands_on_qokar() -> None:
    word = (("q", "o", "k", "e", "e", "d", "y"),)

    assert order.common_start(word, ITEMS[QOKAR]) == 3
    assert order.item_set(word, ITEMS, "min2") == (QOKAR,)
    assert order.item_set(word, ITEMS, "longest") == (QOKAR,)
    assert order.item_set((("x", "x"),), ITEMS, "min1") == ()


def test_step_is_signed_and_round_the_ring() -> None:
    places = order.drawn_places(1)
    last = len(ITEMS) - 1
    pairs = (((3,), (5,)), ((5,), (3,)), ((last,), (0,)), ((4, 9), (9, 20)))

    assert order.steps_of(pairs, places)[0].tolist() == [2, -2, 1, 0]


def test_pairs_skip_or_break_at_a_word_with_no_item() -> None:
    line = ((1,), (), (2,))

    assert order.pairs_of(line, "skip") == [((1,), (2,))]
    assert order.pairs_of(line, "break") == []


def test_null_wheels_hold_every_item_once_and_dealt_keeps_lengths() -> None:
    for places in (order.dealt_places(1, 5, 1), order.shuffled_places(1, 5, 1)):
        assert all(sorted(row) == list(range(len(ITEMS))) for row in places.tolist())

    for row in order.dealt_places(1, 5, 1).tolist():
        assert sum(place != item for item, place in enumerate(row)) > 5


def test_planted_walk_steps_short_and_jumps_do_not() -> None:
    shares = {}
    for walk in (1.0, 0.0):
        text = order.planted("plant", (9,) * 30, walk, random.Random(3))
        found = order.walk_of(text, ITEMS, "min2", "skip")
        shares[walk] = float(order.near_share(order.steps_of(found.pairs, order.drawn_places(1)))[0])

    assert shares[1.0] > 0.5
    assert shares[0.0] < 0.3
    assert np.isnan(order.near_share(np.zeros((1, 3), dtype=np.int64))[0])
