"""
analysis.kolo.knife_sieve: the count of the sieve (a grid of turns, every program at once) against the exact arcs of
box.wheel.knife.writes, on line 5 of f66r and words made of pieces of the wheel.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from box.wheel import cut
from box.wheel import knife
from analysis.kolo import knife_sieve as sieve

WORDS = ("qokeeody", "qokeody", "qokody", "qokar", "sheky", "okeey", "dar", "shedy", "daiin", "oteody")


@pytest.fixture(scope="module")
def text() -> sieve.Text:
    spelled = [tuple(["sh", *word[2:]]) if word.startswith("sh") else tuple(word) for word in WORDS]
    return sieve.Text(list(WORDS), ["line"], [list(range(len(WORDS)))], [(one,) for one in spelled], list(range(len(WORDS))))


def test_the_raster_takes_the_bins_whose_middle_lies_in_an_arc():
    bins = sieve.raster(((359.9, 360.12), (10.0, 10.02)))

    assert bins.sum() == 4 and bins[[0, 1, sieve.BINS - 2, sieve.BINS - 1]].all()
    assert sieve.raster(()).sum() == 0


@pytest.mark.parametrize("least", (1, 2))
@pytest.mark.parametrize("under", (cut.AFTER, cut.SKIP))
def test_the_sieve_counts_the_words_the_exact_arcs_write(text, under, least):
    """
    12|34: a program the sieve says writes a word does write it by the exact arcs, and every 97th program of the
    family writes by the exact arcs at most one word more than the sieve saw (an arc narrower than the grid).
    """
    rule = cut.Rule(cut.SIGN, under)
    marks = knife.markers()
    found = sieve.Sieve("12|34", rule, marks, least)
    counts = found.counts(text)
    parts = found.parts
    exact_of = lambda first, second: sum(bool(knife.writes("12|34", (parts[first], parts[second]), spelling, rule, least)) for (spelling,) in text.types)

    assert counts.max() >= 1
    best = divmod(int(counts.argmax()), len(parts))
    assert exact_of(*best) >= counts[best]
    for flat in range(0, counts.size, 97):
        first, second = divmod(flat, len(parts))
        assert 0 <= exact_of(first, second) - counts[first, second] <= 1


def test_line_5_the_two_beaks_write_three_words_of_the_made_up_line(text):
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    found = sieve.Sieve("12|34", rule, knife.markers())
    names = [part.describe() for part in found.parts]
    first, second = names.index("before v r3:20 (of vo) on ring 1"), names.index("after v r1:0 on ring 4")

    assert found.counts(text)[first, second] == 3
    shown = sieve.describe_reading("12|34", rule, (found.parts[first], found.parts[second]), text)
    assert "written 3 of 10 words" in shown and "~qokar" in shown
