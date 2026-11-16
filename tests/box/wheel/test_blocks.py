"""
box.wheel.blocks: a ring as items with the gaps in front of them, dealt anew and laid out with its angles.
"""

import sys
import random
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))

from box.wheel import blocks

WORD_RING = [(20.0, [("d", 0.0, 30.0), ("a", 30.0, 60.0), ("l", 60.0, 100.0)]), (20.0, [("o", 0.0, 60.0), ("k", 60.0, 100.0)]), (20.0, [("e", 0.0, 100.0)])]
SEAM_RING = [(10.0, [("y", 0.0, 80.0)]), (10.0, [("d", 0.0, 20.0)]), (10.0, [("l", 0.0, 80.0)]), (10.0, [("o", 0.0, 140.0)])]


def test_a_laid_ring_has_every_sign_with_its_arc_and_its_block():
    ring = blocks.laid(WORD_RING)

    assert ring.signs == ["d", "a", "l", "o", "k", "e"]
    assert ring.arcs == [(20.0, 50.0), (50.0, 80.0), (80.0, 120.0), (140.0, 200.0), (200.0, 240.0), (260.0, 360.0)]
    assert ring.owner == [0, 0, 0, 1, 1, 2]


def test_a_run_begins_at_the_thread_in_front_of_its_first_sign_and_does_not_mind_the_end_of_an_item():
    begins = blocks.runs_of(blocks.laid(WORD_RING), False)

    assert begins[("o", "k")] == [blocks.Stand(120.0, 140.0, 3)], "the gap in front of the item"
    assert begins[("l", "o", "k")] == [blocks.Stand(80.0, 80.0, 2)], "between two signs of an item, over its end"
    assert begins[("e", "d", "a")] == [blocks.Stand(240.0, 260.0, 5)], "the ring is a circle"
    assert begins[("d",)] == [blocks.Stand(360.0, 380.0, 0)]
    assert max(len(run) for run in blocks.runs_of(blocks.laid(WORD_RING), False, longest=3)) == 3


def test_a_run_ends_at_the_thread_behind_its_last_sign():
    ends = blocks.runs_of(blocks.laid(WORD_RING), True)

    assert ends[("a", "l")] == [blocks.Stand(120.0, 140.0, 2)]
    assert ends[("d", "a")] == [blocks.Stand(80.0, 80.0, 1)]


def test_a_border_is_the_gap_between_the_last_sign_of_an_item_and_the_first_of_the_next():
    borders = blocks.borders_of(SEAM_RING)

    assert borders == {("o", "y"): [blocks.Stand(0.0, 10.0, 0)], ("y", "d"): [blocks.Stand(90.0, 100.0, 1)], ("d", "l"): [blocks.Stand(120.0, 130.0, 2)], ("l", "o"): [blocks.Stand(210.0, 220.0, 3)]}


def test_the_turns_are_those_at_which_one_thread_stands_in_both_arcs():
    turns = blocks.turns_of(blocks.borders_of(SEAM_RING)[("y", "d")], blocks.runs_of(blocks.laid(WORD_RING), False)[("d", "a")])

    assert list(turns.nonzero()[0]) == list(range(260, 291)), "360..380 on the word ring over 90..100, half a degree let in"
    assert blocks.turns_of([blocks.Stand(0.0, 0.0, 0)], [blocks.Stand(5.0, 5.0, 0)], slack=0.0).nonzero()[0].tolist() == [5]


def test_a_deal_keeps_every_item_with_its_gap_and_the_drawn_wheel():
    wheel = {4: SEAM_RING, 3: WORD_RING}
    other = blocks.dealt(wheel, random.Random(1))

    assert sorted(map(blocks.written, other[4])) == ["d", "l", "o", "y"] and sorted(map(blocks.written, other[3])) == ["dal", "e", "ok"]
    assert all(block in SEAM_RING for block in other[4])
    assert [blocks.written(block) for block in wheel[4]] == ["y", "d", "l", "o"]
    assert blocks.laid(other[3]).arcs[-1][1] == 360.0


def test_the_rings_of_the_wheel_fill_the_circle_and_are_counted_from_the_end_of_their_last_item():
    for ring, items, origin in ((3, 31, 295.55), (4, 36, 288.4)):
        drawn = blocks.blocks_of(ring)

        assert len(drawn) == items
        assert sum(gap + item[-1][2] for gap, item in drawn) == pytest.approx(360.0)
        assert blocks.origin_of(ring) == pytest.approx(origin)
    assert [blocks.written(block) for block in blocks.blocks_of(4)[-4:]] == ["oteeody", "x", "s", "l"]
