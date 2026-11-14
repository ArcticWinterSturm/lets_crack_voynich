"""bench_letter: the gallows of the benches as signs of the row, the benches with their rests, the share of the readings as good."""

from __future__ import annotations

import numpy as np
import pytest

from analysis.kolo import dial_sieve as ds
from analysis.kolo import bench_letter as letter


@pytest.fixture(scope="module")
def text() -> ds.Text:
    return ds.Text.of(["f66r"], benches=True)


def test_the_gallows_of_the_benches_are_places_7_11_and_9_of_the_row():
    assert [letter.own_sign(name) + 1 for name in letter.GALLOWS] == [7, 11, 9]


def test_the_benches_of_f66r_with_the_signs_after_them(text):
    found = letter.benches_of(text)

    assert len(found) == 18
    assert (found[0].word, found[0].gallows, found[0].rest) == ("cthdy", "t", ("d", "y"))
    assert {bench.gallows for bench in found} == {"k", "t", "f"}


def test_a_rest_begins_with_a_piece_or_is_one():
    bench = letter.Bench("chckhedy", "k", ("e", "d", "y"))

    assert letter.first_piece(bench, {("e",), ("e", "d")}, whole=False) == ("e", "d")
    assert letter.first_piece(bench, {("e",), ("e", "d")}, whole=True) is None
    assert letter.first_piece(bench, {("e", "d", "y")}, whole=True) == ("e", "d", "y")


def test_the_share_is_the_least_when_only_the_own_signs_write():
    written = np.zeros((3, 17), dtype=bool)
    written[0, 6] = written[1, 10] = written[2, 8] = True
    own, best, share = letter.against_readings(written, ["k", "t", "f"])

    assert (own, best) == (3, 3)
    assert share == pytest.approx(1 / 4080)


def test_the_share_is_one_when_every_sign_writes():
    assert letter.against_readings(np.ones((3, 17), dtype=bool), ["k", "t", "f"]) == (3, 3, 1.0)
