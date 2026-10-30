"""
wheel_e_inverse (scripts/analysis/stranka/wheel_e_inverse.py): the machine's units are counted as the manuscript's words, the
ruler writes as the thread, every a-family item of the wheel has two i, page_sigma sees a planted page shift,
a page without signs writes at its setting, and the inverse finds a planted walk of settings and not a random one.
"""

import random

import numpy as np
import pytest

from box import sources
from box.wheel import readback
from box.language import i_tokens
from box.score import sigma_bands
from analysis.stranka import wheel_e_inverse as w


@pytest.fixture(scope="module")
def table():
    return readback.WheelTable.real()


def test_units_counted_as_the_manuscript():
    assert sigma_bands.e_value("".join(("e", "e", "e", "d", "aiin")))[1] == sigma_bands.e_value("chedaiin")[1] == 3
    assert sigma_bands.e_value("ete")[1] == sigma_bands.e_value("cth")[1] == 2
    assert sigma_bands.i_raw("eeedaiin") == sigma_bands.i_raw("chedaiin") == 2
    assert sigma_bands.i_value("daiin")[1] == 2 and sigma_bands.i_value("dar") is None


def test_ruler_writes_as_thread(table):
    assert np.array_equal(table.lines("ruler")[0], table.lines("thread")[0])


def test_every_a_family_item_of_the_wheel_has_two_i():
    found = {g.text for ring in (1, 2, 3, 4) for g in sources.wheel.glyphs(ring) if i_tokens.FAMILY.search(g.text)}
    assert found and {sigma_bands.i_raw(t) for t in found} == {2}


def test_sigma_sees_a_page_shift():
    rng = random.Random(3)
    flat = [sigma_bands.Token(p, k % 5, rng.choice((0, 1, 2))) for p in range(30) for k in range(200)]
    assert sigma_bands.sigma_of(flat, 20) < 0.05
    shift = {p: rng.choice((-1, 0, 1)) for p in range(30)}
    moved = [sigma_bands.Token(t.page, t.key, t.value + (shift[t.page] if rng.random() < 0.3 else 0)) for t in flat]
    assert 0.15 < sigma_bands.sigma_of(moved, 20) < 0.35
    assert sigma_bands.sigma_of([sigma_bands.Token(p, 0, 2) for p in range(5) for _ in range(30)], 20) == 0


def test_fixed_page_writes_at_its_setting(table):
    writer = w.Writer(readback.Batch("verbose", "thread", "whole", "none"), 1, "12|34")
    letters = list(range(17))
    for sigma, origin in ((0, 0), (23, 5), (67, 16)):
        words = readback.forward(w.Fixed(sigma, origin, len(letters)), table, writer.machine, [(x,) for x in letters])
        assert words == [readback.letter_output(table, writer.batch, origin, 1, x, sigma) for x in letters]


def test_inverse_finds_a_walk_not_a_spread():
    """On a one-to-one mu the walk is found; on a two-to-one mu (sin) it is not, which is what the real machines do."""
    rng = random.Random(5)
    ramp = np.linspace(-0.3, 0.3, readback.NPOS)
    walk = w.walk_of(40, rng)
    xs = ramp[walk] + np.array([rng.gauss(0, 0.01) for _ in walk])
    assert w.step_measure((xs, ramp, walk), random.Random(1))["z"] >= 3
    spread = [rng.randrange(readback.NPOS) for _ in range(40)]
    assert w.step_measure((ramp[spread], ramp, spread), random.Random(1))["z"] < 3
    sin = 0.3 * np.sin(np.arange(readback.NPOS) * 2 * np.pi / readback.NPOS)
    noisy = sin[walk] + np.array([rng.gauss(0, 0.01) for _ in walk])
    assert w.step_measure((noisy, sin, walk), random.Random(1))["z"] < 3
