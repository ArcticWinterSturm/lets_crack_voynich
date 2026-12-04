"""
stem_common.py: the stem at every level, the adjustment, the set of a word, the bits of a step, the best walk of a
line, the nulls and the planted walk.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_kmen/test_stem_common.py -q
"""

from __future__ import annotations

import random
import collections

import numpy as np

import stem_common as stems
import order_common as order

OTEY = ("o", "t", "e", "y")
OTEEDY = ("o", "t", "e", "e", "d", "y")
QOTEEDY = ("q", "o", "t", "e", "e", "d", "y")
RING3 = order.items_of(3)
BOOK = stems.book_of(
    [OTEY, OTEEDY, QOTEEDY, ("d", "aiin"), ("d", "ain"), ("ch", "e", "d", "y"), ("o", "k", "e", "e", "y")]
)


def test_levels_cut_what_they_say() -> None:
    assert stems.stem(QOTEEDY, "N1") == ("t", "e", "e", "d", "y")
    assert stems.stem(QOTEEDY, "N2") == ("t", "e", "d", "y")
    assert stems.stem(QOTEEDY, "N3") == ("t", "y")
    assert stems.stem(OTEY, "N3") == ("t", "e", "y")
    assert stems.stem(OTEY, "N4") == stems.stem(OTEEDY, "N4") == ("t", "y")
    assert stems.stem(("o", "f", "ch", "e", "y"), "N4") == stems.stem(("o", "p", "ch", "e", "d", "y"), "N4")
    assert stems.stem(("d", "aiin"), "N3") == ("d", "ain")
    assert stems.stem(("d", "aiin"), "N2") == ("d", "aiin")


def test_prefix_needs_an_opener_and_an_ending_leaves_a_unit() -> None:
    assert stems.stem(("o", "d", "aiin"), "N1") == ("o", "d", "aiin")
    assert stems.stem(("q", "k", "e", "y"), "N1") == ("q", "k", "e", "y")
    assert stems.stem(("y",), "N4") == ("y",)
    assert stems.stem(("d", "y"), "N4") == ("d", "y")
    assert stems.stem(("e", "d", "y"), "N4") == ("e", "y")


def test_adjustment_names_prefix_runs_and_ending() -> None:
    assert str(stems.adjustment(QOTEEDY)) == "qo/e2/eedy"
    assert str(stems.adjustment(OTEY)) == "o/e1/ey"
    assert str(stems.adjustment(("d", "aiin"))) == "-/e-/aiin"
    assert str(stems.adjustment(("ch", "e", "o", "l"))) == "-/e1/-"


def test_a_word_stands_on_the_item_with_its_stem() -> None:
    exact = stems.Variant(3, "N4")

    assert stems.item_set((OTEEDY,), exact) == (1,)
    assert stems.item_set((OTEEDY,), stems.Variant(3, "N3")) == ()
    assert stems.item_set((("d", "aiin"),), stems.Variant(3, "N1")) == (0, 26)
    assert stems.item_set((("p", "d", "aiin"),), exact) == ()
    assert stems.item_set(stems.with_bare_start((("p", "d", "aiin"),)), exact) == (0, 26)
    assert stems.item_set((("d", "ain", "y"),), stems.Variant(3, "N3", "loose")) == (0, 26)
    assert stems.item_set((("o",),), stems.Variant(3, "N1", "exact", "words")) == ()


def test_bits_of_a_step_on_the_drawn_ring() -> None:
    wheel = stems.Wheels(3, "all", stems.drawn_places(3))
    last = len(RING3) - 1

    assert wheel.bits(((0,), (1,)))[0] == stems.FORWARD | stems.WITHIN1 | stems.WITHIN2
    assert wheel.bits(((1,), (0,)))[0] == stems.BACKWARD | stems.WITHIN1 | stems.WITHIN2
    assert wheel.bits(((last,), (0,)))[0] & stems.FORWARD
    assert wheel.bits(((0, 26), (26,)))[0] == stems.STAND | stems.WITHIN1 | stems.WITHIN2
    assert wheel.bits(((0,), (2,)))[0] == stems.WITHIN2
    assert wheel.bits(((0,), (5,)))[0] == 0


def test_view_of_words_numbers_them_among_themselves() -> None:
    wheel = stems.Wheels(3, "words", stems.drawn_places(3))

    assert wheel.size == 19
    assert wheel.bits(((3,), (6,)))[0] & stems.FORWARD


def test_best_chain_of_the_first_line() -> None:
    line = ((0, 26), (1,), (2,), (), (9,), (9,))
    places = stems.drawn_places(3)[0]
    chain = stems.best_chain(line, places, len(RING3), "forward")

    assert chain == stems.Chain(2, 3, 0, (0, 1, 2))
    assert stems.best_chain(line, places, len(RING3), "backward") == stems.Chain(0, 2, 4, (9, 9))
    assert stems.best_chain(((1,), (), (2,)), places, len(RING3), "forward") is None
    assert stems.chain_sizes(collections.Counter({line: 3}), places, len(RING3), "forward") == {(2, 3): 3}


def test_null_wheels_keep_the_pairs_that_stand() -> None:
    pairs = collections.Counter({((0, 26), (26,)): 2, ((0,), (1,)): 1})
    for null in ("a", "b"):
        wheel = stems.Wheels(3, "all", stems.null_places(3, null, 20, 1))
        shares = wheel.shares(pairs)

        assert np.allclose(shares["stand"], 2 / 3)
        assert shares["stand or forward"].mean() < 1


def test_planted_walk_is_seen_and_random_items_are_not() -> None:
    values = {}
    for walk in (True, False):
        text = stems.planted("plant", (9,) * 40, 3, BOOK, random.Random(4), walk=walk)
        variant = stems.Variant(3, "N4")
        pairs = stems.pairs_of(stems.sets_of(text, variant))
        values[walk] = float(stems.Wheels(3, "all", stems.drawn_places(3)).shares(pairs)["stand or forward"][0])

    assert values[True] > 0.8
    assert values[False] < 0.3


def test_words_dealt_in_the_line_lose_the_walk() -> None:
    text = stems.planted("plant", (9,) * 40, 3, BOOK, random.Random(4))
    sets = stems.sets_of(text, stems.Variant(3, "N4"))
    wheel = stems.Wheels(3, "all", stems.drawn_places(3))
    dealt = stems.line_shuffled_shares(sets, wheel, 20, np.random.default_rng(1))

    assert max(dealt["stand or forward"]) < float(wheel.shares(stems.pairs_of(sets))["stand or forward"][0])
