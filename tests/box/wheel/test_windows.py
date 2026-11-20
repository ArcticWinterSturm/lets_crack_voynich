"""
box.wheel.windows: a ring read through a window that does not mind the borders of the items.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))

from box.wheel import windows

RING = [("o", "k", "a"), ("l",), ("sh", "e", "y")]


def test_a_run_says_where_it_starts_and_how_many_borders_it_crosses():
    found = windows.runs(RING, longest=4)

    assert found[("o", "k")] == {(0, 0)}
    assert found[("a", "l")] == {(0, 1)}
    assert found[("a", "l", "sh")] == {(0, 2)}
    assert found[("y", "o")] == {(2, 1)}, "the ring is a circle"
    assert ("o", "k", "a", "l", "sh") not in found, "longer than the longest window"


def test_a_word_is_cut_into_the_fewest_runs_inside_items():
    assert windows.fewest(("o", "k", "a", "l")) == (("o", "k", "a", "l"),)
    assert windows.fewest(("ch", "o", "l")) == (("ch",), ("o", "l"))
    assert windows.fewest(("q", "o", "k", "e", "e", "y")) == (("q",), ("o", "k", "e", "e", "y"))
    assert sum(len(piece) for piece in windows.fewest(("q", "o", "k", "e", "e", "d", "y"))) == 7
    assert windows.fewest(("?", "o", "l")) == (("?",), ("o", "l"))
    assert windows.fewest(()) == ()


def test_a_window_is_never_longer_than_the_ring():
    found = windows.runs([("a",), ("b",)], longest=5)

    assert max(len(run) for run in found) == 2 and found[("b", "a")] == {(1, 1)}


def test_a_word_is_inside_over_or_not_written():
    found = [windows.runs(RING)]

    assert windows.kind(("o", "k", "e", "y"), found) == windows.INSIDE, "ok + ey, two windows inside items"
    assert windows.kind(("l", "sh", "e", "y"), found) == windows.INSIDE, "l + shey"
    assert windows.kind(("a", "l", "o", "k"), found) == windows.OVER, "al + ok: two windows write it only when one reads a | l over the border"
    assert windows.kind(("a", "l", "o", "k"), found, windows=3) == windows.INSIDE, "a + l + ok"
    assert windows.kind(("k", "a", "l", "sh", "o"), found) == windows.OVER
    assert windows.kind(("e", "o"), found) == windows.INSIDE
    assert windows.kind(("q", "o"), found) == windows.NOT_WRITTEN


def test_two_windows_do_not_write_what_needs_three():
    found = [windows.runs(RING)]

    assert windows.ways(("k", "o", "e"), found, windows=2) == []
    assert windows.ways(("k", "o", "e"), found, windows=3) == [((0, ("k",)), (0, ("o",)), (0, ("e",)))]


def test_the_borders_a_word_needs_are_rows_of_neighbouring_items():
    found = [windows.runs(RING)]

    assert windows.borders(("k", "a", "l", "sh", "o"), found) == {(0, (0, 1, 2))}
    assert windows.borders(("y", "o", "k"), found) == {(0, (2, 3))}, "the window y | ok over the end of the circle: item 3 is item 0 again"
    assert windows.borders(("o", "k", "a"), found) == set()


def test_a_new_order_keeps_the_runs_inside_items_and_changes_those_over_borders():
    drawn = windows.runs(windows.ring_items(1))
    other = windows.runs(list(reversed(windows.ring_items(1))))
    inside = {run for run, places in drawn.items() if windows.stays_inside(places)}

    assert inside == {run for run, places in other.items() if windows.stays_inside(places)}
    assert set(drawn) != set(other)
    assert ("l", "sh", "k") in drawn and ("k", "sh", "e", "r") in drawn, "l | shkeal and k | sher are neighbours on ring 1"
