"""
analysis.kolo.ring_windows: the words a ring writes only with a window over a border of two neighbouring items.
"""

import sys
import argparse
import collections
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from box.wheel import windows
from analysis.kolo import ring_windows

ARGS = argparse.Namespace(orders=3, windows=2, longest=windows.LONGEST)


def test_a_bench_is_read_as_its_bare_gallows_and_a_sign_off_the_wheel_leaves_the_word_out():
    assert ring_windows.spelled(("shckhy",)) == (("sh", "k", "y"),)
    assert all("q" not in sign or sign == "q" for spelling in ring_windows.spelled(("qokar",)) for sign in spelling)


def test_ring_1_writes_the_glued_words_of_the_four_pages_only_over_its_borders():
    types = ring_windows.vocabulary("pages")
    own, null = ring_windows.against_orders(windows.ring_items(1), types, ARGS)
    written = {one.written for one in own}

    assert {"qokaldy", "sholdy", "kshedy", "typchey", "chor"} <= written
    assert len(own) == 45 and len(null) == 3
    assert "qokar" not in written, "an item of the ring is written inside"


def test_a_type_with_a_spelling_inside_items_does_not_count():
    found = [windows.runs([("o", "k"), ("a", "l")])]
    types = [ring_windows.Type("ka", (("k", "a"),), 1), ring_windows.Type("ka or ok", (("k", "a"), ("o", "k")), 1)]

    assert [one.written for one in ring_windows.over(found, types, 1)] == ["ka"]
    assert ring_windows.over(found, types, 2) == [], "k + a, two windows inside items"


def test_a_run_of_the_text_is_inside_a_word_or_spans_a_space():
    inside, spanning = ring_windows.stream_runs([("o", "k", "a", "l"), ("d", "y")])

    assert inside[3] == {("o", "k", "a"): 1, ("k", "a", "l"): 1}
    assert spanning[3] == {("a", "l", "d"): 1, ("l", "d", "y"): 1}


def test_only_runs_the_ring_has_over_a_border_alone_are_counted():
    inside, spanning = ring_windows.stream_runs([("o", "k", "a", "l"), ("d", "y")])
    items = [("o", "k", "a"), ("l", "d"), ("y",)]

    assert ring_windows.over_places(inside[3], items, 3) == 1, "k a l; o k a stands inside an item"
    assert ring_windows.over_places(spanning[3], items, 3) == 2


def test_a_border_is_the_last_sign_of_an_item_and_the_first_of_the_item_a_step_further():
    items = [("o", "k"), ("a", "l"), ("d",)]

    assert ring_windows.border_set(items, 1) == {("k", "a"), ("l", "d"), ("d", "o")}
    assert ring_windows.border_set(items, -1) == {("k", "d"), ("l", "o"), ("d", "a")}
    assert ring_windows.border_pairs(collections.Counter({("k", "a"): 3, ("l", "d"): 2, ("a", "l"): 9}), items, 1) == 5


def test_the_single_signs_alone_give_the_product_of_their_counts_over_the_total():
    items = [("o", "k"), ("a", "l"), ("d",)]
    left = collections.Counter({"k": 4, "l": 2, "d": 1})
    right = collections.Counter({"a": 5, "d": 10, "o": 0})

    assert ring_windows.expected_pairs(left, right, 10, items, 1) == 4 * 5 / 10 + 2 * 10 / 10
