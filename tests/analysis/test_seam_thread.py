"""
analysis.kolo.seam_thread: one thread for the seam of two words on one ring and the start of the next word on another.
"""

import sys
import collections
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from box.wheel import blocks
from analysis.kolo import seam_thread
from analysis.kolo import ring_windows

WORD_RING = [(20.0, [("d", 0.0, 30.0), ("a", 30.0, 60.0), ("l", 60.0, 100.0)]), (20.0, [("o", 0.0, 60.0), ("k", 60.0, 100.0)]), (20.0, [("e", 0.0, 100.0)])]
SEAM_RING = [(10.0, [("y", 0.0, 80.0)]), (10.0, [("d", 0.0, 20.0)]), (10.0, [("l", 0.0, 80.0)]), (10.0, [("o", 0.0, 140.0)])]
SEAMS = collections.Counter({(("y", "d"), ("d", "a")): 5, (("l", "o"), ("o", "k")): 3, (("d", "l"), ("l", "o")): 2, (("y", "q"), ("q", "o")): 7, (("k", "d"), ("d", "a")): 11})


def test_a_seam_is_the_border_it_needs_and_the_start_of_the_next_word(monkeypatch):
    words = [("o", "d", "y"), ("d", "a", "l"), ("o",), ("o", "k", "e")]
    monkeypatch.setattr(ring_windows, "running", lambda which: [ring_windows.Type("".join(word), (word,), 1) for word in words])

    assert seam_thread.seams_of("any", 2) == {(("y", "d"), ("d", "a")): 1, (("o", "o"), ("o", "k")): 1}, "a next word under two signs is left out"
    assert seam_thread.seams_of("any", 2, mirror=True) == {(("y", "d"), ("d", "y")): 1, (("l", "o"), ("a", "l")): 1}


def test_two_kinds_of_seam_are_written_at_the_turn_where_both_threads_agree():
    kinds, tokens = seam_thread.written_by_turn(SEAMS, SEAM_RING, WORD_RING)

    assert kinds[275] == 2 and tokens[275] == 8, "y|da and l|ok"
    assert kinds[259] == 0 and kinds[260] == 2 and kinds[290] == 2 and kinds[291] == 0
    assert kinds[315] == 1 and tokens[315] == 2, "d|lo: the run begins inside an item and runs over its end"
    assert kinds.max() == 2, "a seam with no border on the seam ring, or with a sign the word ring lacks, is never written"


def test_the_drawing_offers_a_kind_of_seam_where_a_border_stands_over_a_run_that_begins_with_its_second_sign():
    own = seam_thread.offered(SEAM_RING, WORD_RING, 2)

    assert set(own) == {(("y", "d"), ("d", "a")), (("l", "o"), ("o", "k")), (("d", "l"), ("l", "o"))}, "o|y: the word ring has no y"
    assert sum(own.values())[275] == 2 and sum(own.values())[315] == 1 and sum(own.values())[0] == 0


def test_the_thread_reads_as_many_signs_of_the_next_word_as_the_word_ring_has_from_it():
    borders = blocks.borders_of(SEAM_RING)
    begins = blocks.runs_of(blocks.laid(WORD_RING), False)
    read = seam_thread.signs_read("y", ("d", "a", "l", "e"), borders, begins, {})

    assert read[275] == 3 and read[0] == 0, "dal, then the ring goes on with o"
    assert seam_thread.signs_read("k", ("d", "a"), borders, begins, {}).max() == -1, "no border k|d"


def test_a_local_turn_lacks_the_starts_of_the_two_rings_to_the_shift_on_the_wheel():
    assert seam_thread.shift_of(4, 3) == pytest.approx(7.15)


def test_item_starts_over_the_same_sign_are_counted_by_half_degrees():
    over = seam_thread.matched(seam_thread.starts(SEAM_RING, True), seam_thread.starts(WORD_RING, True), 1.0)

    assert over[(140 - 220) * 2 % 720] == 2, "o over ok and d over dal at the same turn, 80 degrees back"
    assert over.sum() == 10 and over[0] == 0, "two signs, each within one degree: five half steps"


def test_the_four_pages_write_the_most_kinds_of_seam_at_the_local_turn_59():
    kinds, _ = seam_thread.written_by_turn(seam_thread.seams_of("pages", 2), blocks.blocks_of(4), blocks.blocks_of(3))

    assert int(kinds.argmax()) == 59 and kinds.max() == 9
