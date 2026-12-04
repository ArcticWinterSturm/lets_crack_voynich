"""
stem_slope.py and stem_divider.py: the class of a word by its tall sign, the order of a pair, the words dealt inside
thirds, the divider and the change across it.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_kmen/test_stem_slope.py -q
"""

from __future__ import annotations

import numpy as np

import stem_slope as slope
import stem_common as stems
import stem_divider as divider

OPCHEDY = (("o", "p", "ch", "e", "d", "y"),)
OTEDY = (("o", "t", "e", "d", "y"),)
QOKEEDY = (("q", "o", "k", "e", "e", "d", "y"),)
DAIIN = (("d", "aiin"),)
CHOL = (("ch", "o", "l"),)


def text_of(*lines: tuple[stems.Word, ...]) -> stems.Text:
    return stems.Text(
        "test",
        tuple(stems.Line(f"t.{k}", True, tuple("".join(word[0]) for word in line), line) for k, line in enumerate(lines)),
    )


def test_class_is_the_first_tall_sign_with_benches() -> None:
    assert slope.tall_class(OPCHEDY) == "pf"
    assert slope.tall_class(OTEDY) == "t"
    assert slope.tall_class(QOKEEDY) == ""
    assert slope.first_tall(("ch", "cph", "y")) == "p"
    assert slope.first_tall(("ch", "o", "l")) == ""


def test_order_counts_tell_the_stem_pairs_from_the_rest() -> None:
    other_t = (("t", "o", "l"),)
    found = slope.order_counts(text_of((OPCHEDY, OTEDY, CHOL), (OTEDY, OPCHEDY), (OPCHEDY, other_t), (QOKEEDY, OTEDY)))

    assert found == {("stems", True): 1, ("stems", False): 1, ("rest", True): 1}


def test_words_dealt_inside_thirds_keep_a_line_of_three() -> None:
    sets = stems.sets_of(text_of((OPCHEDY, OTEDY, DAIIN)), slope.VARIANT)
    wheel = stems.Wheels(3, "all", stems.drawn_places(3))
    dealt = slope.thirds_shuffled(sets, wheel, 5, np.random.default_rng(1))

    assert dealt == [1.0] * 5


def test_divider_and_carrier() -> None:
    assert divider.is_divider(DAIIN)
    assert divider.is_divider((("ain",),))
    assert not divider.is_divider(OTEDY)
    assert divider.is_carrier(OTEDY)
    assert divider.is_carrier(OPCHEDY)
    assert divider.features(QOKEEDY) == {"adjustment": ("qo", 2, "eedy"), "tall": "k", "e run": 2, "prefix": "qo", "ending": "eedy"}
    assert divider.features(CHOL)["tall"] is None


def test_change_across_a_divider_against_another_word() -> None:
    text = text_of((OTEDY, DAIIN, QOKEEDY), (OTEDY, CHOL, OTEDY), (OTEDY, DAIIN, DAIIN, OTEDY))
    middles = divider.middles_of(text)

    assert middles.divider.sum() == 3
    assert divider.difference(middles, "adjustment", middles.divider) == (1.0, 0.0, 1)
    assert divider.difference(middles, "tall", middles.divider) == (1.0, 0.0, 1)


def test_dividers_placed_again_keep_their_number_per_line() -> None:
    text = text_of((OTEDY, DAIIN, QOKEEDY, CHOL, OTEDY), (OTEDY, CHOL, OTEDY))
    found = divider.values_of(divider.middles_of(text), ("adjustment",), np.random.default_rng(1))

    assert found["dividers"] == 1
    assert found["middles"] == 8
    assert 0 < found["adjustment"][1] <= 1
