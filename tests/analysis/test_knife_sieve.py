"""
analysis.kolo.knife_sieve: the count of the sieve (a grid of turns, every program at once) against the exact arcs of
box.wheel.knife.writes, on line 5 of f66r and words made of pieces of the wheel. hold: the standings the sieve finds
against knife.stands, line 5 with ring 4 carrying, and the places null (the same words written, other settings).
"""

import sys
import random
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


LINE_5 = ("qokeeody", "qokeody", "qokeody", "qokar", "sheky", "qokeeody", "okedy", "kodary")
TWO_BEAKS = "before of ring 1 under a mark of disc 1  +  after of ring 4 under a mark of disc 0"


@pytest.fixture(scope="module")
def line_5() -> sieve.Text:
    spelled = dict.fromkeys(tuple(["sh", *word[2:]]) if word.startswith("sh") else tuple(word) for word in LINE_5)
    types = [(one,) for one in spelled]
    return sieve.Text(list(LINE_5), ["f66r.54"], [list(range(len(LINE_5)))], types, [list(spelled).index(tuple(["sh", *word[2:]]) if word.startswith("sh") else tuple(word)) for word in LINE_5])


@pytest.mark.parametrize("layout", sieve.THREE_DISCS)
def test_the_three_discs_of_the_sieve_stand_where_the_knife_says(text, layout):
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    wheel = sieve.ThreeDiscs(layout, rule)
    found = wheel.stands(text)

    assert found and set(found) <= set(wheel.programs)
    assert all(wheel.of[wheel.parts[first].knife.ring] != wheel.of[wheel.parts[first].knife.marker.ring] for first, _ in wheel.programs)
    for program in random.Random(1016).sample(wheel.programs, 60):
        parts = (wheel.parts[program[0]], wheel.parts[program[1]])
        for kind, (spelling,) in enumerate(text.types):
            assert set(found.get(program, {}).get(kind, ())) == set(knife.stands(layout, parts, spelling, rule))


def test_line_5_ring_3_set_once_and_ring_4_carrying(line_5):
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    wheel = sieve.ThreeDiscs("12|3|4", rule)
    program = next(program for program in wheel.programs if wheel.describe(program) == TWO_BEAKS)
    found = wheel.stands(line_5)
    lines = [[line_5.type_of[word] for word in members] for members in line_5.lines]
    rows = sieve.settings(found, lines, (1, 2))

    assert rows[(program, 2)] == sieve.Row(written=7, held=5, lines=1, most=5)
    assert rows[(program, 1)].most == 2
    shown = sieve.describe_settings(wheel, program, 2, found[program], line_5)
    assert "f66r.54   5 of 8" in shown and "~sheky" in shown
    assert "qokeeody(a of qokar / d q4 | t of oteeody)" in shown and "qokar(a of qokar / d q4 | d of teodar)" in shown


def test_the_places_null_writes_the_same_words_at_other_settings(text):
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    rng = random.Random(1017)
    moved = {ring: tuple(rng.uniform(0, 360) for _ in cut.ring_atoms(ring, cut.SIGN)) for ring in cut.ROUND_RINGS}
    real, null = sieve.ThreeDiscs("12|3|4", rule).stands(text), sieve.ThreeDiscs("12|3|4", rule, moved=moved).stands(text)

    assert {program: set(by_type) for program, by_type in real.items()} == {program: set(by_type) for program, by_type in null.items()}
    assert real != null
