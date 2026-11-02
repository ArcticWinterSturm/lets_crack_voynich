import random

import numpy as np
import pytest

from vm2 import lattices
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

GATE = st.Program("q1", ("next2", "thread4"), "item")


@pytest.fixture(scope="module")
def wheel():
    return st.Wheel()


@pytest.fixture(scope="module")
def universe(wheel):
    return rd.Universe.of(wheel)


@pytest.fixture(scope="module")
def composer(wheel):
    return st.Composer(wheel)


@pytest.fixture(scope="module")
def sections():
    return rd.manuscript_sections()


@pytest.fixture(scope="module")
def page(universe, sections):
    return rd.page_of(universe, sections)


def test_the_words_are_in_the_wheels_units_never_eva(sections):
    """cth is no unit of the wheel: a bench reads as its canon, opener or ligature, or as the unit [t]."""
    units = {letter for section in sections for word in section for chain in word for unit in chain for letters, _ in unit for letter in letters}
    assert "[t]" in units or "[k]" in units
    assert not {"cth", "ckh", "cph", "cfh", "aiin", "ain"} & units


def test_there_is_no_alphabet_inside_the_search(universe, composer, page):
    """The model is flat, and renaming the signs of the row changes neither a paragraph's value nor what is written."""
    model = rd.flat_model()
    assert np.ptp(model.unigram) == 0 and np.ptp(model.bigram) == 0
    book = composer.codebook(GATE)
    t = int(np.flatnonzero((book >= 0).any((1, 2)))[0])
    plain = rd.read(universe, book[t : t + 1], page)
    renamed = rd.read(universe, book[t : t + 1], page, tuple(np.random.default_rng(3).permutation(17).tolist()))
    assert plain.values == pytest.approx(renamed.values)
    assert [w is None for s in plain.reading.sections for w in s] == [w is None for s in renamed.reading.sections for w in s]


def test_the_null_deals_the_atoms_and_keeps_the_shape(sections):
    section = sections[0]
    dealt = rd.dealt_words(section, random.Random(1))
    assert [len(rd.atoms_of(w)) for w in section] == [len(w[0]) for w in dealt]
    unit_set = lambda words: sorted(str(a) for w in words for a in rd.atoms_of(w))
    assert unit_set(section) == unit_set(dealt)
    assert dealt != section


def test_a_written_text_comes_back_up_to_the_homophones(universe, composer, sections):
    """Forward through the code book, backward through the core under the true setting."""
    book = composer.codebook(GATE)
    settings = [int(x) for x in np.flatnonzero((book >= 0).any((1, 2)))[:3]]
    made = pl.write(universe, book, settings, pl.lengths_of(sections), list(np.random.default_rng(0).integers(0, 17, 6000)), 0)
    page = rd.page_of(universe, made.sections)
    by = rd.all_settings(universe, book, page)
    read = rd.Read(rd.decrypt.Reading([by.words[p][settings[p]] for p in range(3)]), settings, [], [])
    assert pl.round_trip(read, made, book)["up_to_homophones"] == 1.0
    assert made.left_out > 0
