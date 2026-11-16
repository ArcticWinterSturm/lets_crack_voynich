"""
analysis.kolo.ring_windows: the words a ring writes only with a window over a border of two neighbouring items.
"""

import sys
import argparse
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
