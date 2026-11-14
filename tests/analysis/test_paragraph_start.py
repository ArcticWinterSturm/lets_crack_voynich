"""paragraph_start: an item read inside a word, the copies of the start of ring 3, line 5 of f66r in pieces, the benches of f66r."""

from __future__ import annotations

import collections

import pytest

from analysis.kolo import paragraph_start as start


@pytest.fixture(scope="module")
def seen() -> list[start.Seen]:
    return start.seen_on("f66r")


def test_the_signs_more_than_the_item_are_what_is_left_over():
    assert start.inside(("o", "t", "e", "y"), ("o", "t", "e", "e", "d", "y")) == ("e", "d")
    assert start.inside(("o", "t", "e", "y"), ("o", "t", "y")) is None
    assert start.inside(("d", "aiin"), ("d", "aiin")) == ()


def test_the_copies_of_the_start_of_ring_3_hold_its_items():
    assert start.nearest(("p", "d", "a", "i", "i", "n")) == (("d", "a", "i", "i", "n"), ("p",))
    assert start.nearest(("o", "t", "e", "e", "d", "y")) == (("o", "t", "e", "y"), ("e", "d"))
    assert start.nearest(("o", "p", "ch", "e", "d", "y")) == (("o", "f", "ch", "e", "y"), ("d",))


def test_line_5_of_f66r_is_two_pieces_and_whole_items(seen):
    line = {one.written: one for one in seen if one.locus == "f66r.54"}

    assert line["qokeeody"].pieces == 2
    assert line["qokar"].whole
    assert line["sheky"].whole


def test_the_words_are_counted_from_the_start_of_their_paragraph(seen):
    opening = [one for one in seen if one.locus == "f66r.50"]

    assert [one.step for one in opening] == list(range(1, 10))
    assert {one.line for one in opening} == {0}
    assert len(start.paragraphs_of(seen)) == 5


def test_the_benches_of_f66r_by_gallows():
    found = start.benches_on("f66r")

    assert collections.Counter(one.gallows for one in found) == {"t": 9, "k": 5, "p": 3, "f": 1}
    assert (found[0].locus, found[0].before, found[0].after) == ("f66r.52", "", "dy")
