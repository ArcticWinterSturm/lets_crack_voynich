import random

import numpy as np
import pytest

from vm2 import lattices
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import short_programs_floor as floor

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
    """A bench gallows is one unit as written (cth, a sign no piece of the wheel holds) or the bench view's [t]; the a family is spelled."""
    units = {letter for section in sections for word in section for chain in word for unit in chain for letters, _ in unit for letter in letters}
    assert {"cth", "[t]", "ckh", "[k]"} <= units
    assert not {"aiin", "ain"} & units
    assert not any(len(letters) == 3 and letters.count("e") == 2 and set(letters) - {"e"} <= set("ktpf") for section in sections for word in section for chain in word for unit in chain for letters, _ in unit)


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
    sections_read = [rd.read(universe, book[t : t + 1], page).reading.sections[p] for p, t in enumerate(settings)]
    read = rd.Read(rd.decrypt.Reading(sections_read), settings, [], [])
    assert pl.round_trip(read, made, book)["up_to_homophones"] == 1.0
    assert made.left_out > 0


def rows_with(gains, c_dealt=0.2, c_atoms=0.2, letters=1000, w=None):
    return [
        floor.Row(f"q1+below+item{k}", "quarter", letters, 1.0, g, w if w is not None else g, c_dealt, c_atoms, -5000.0, False, False, [0, 0, 0], [0] * 17, np.zeros(3, dtype=np.float32))
        for k, g in enumerate(gains)
    ]


def test_a_page_as_good_as_its_null_gives_no_candidate():
    rows = rows_with([0.0] * 50)
    floor.judge(rows)
    assert not any(r.candidate for r in rows)


def test_a_z_without_a_gain_over_the_null_is_no_candidate():
    gains = list(np.random.default_rng(0).normal(-300, 20, 60)) + [-50.0]
    rows = rows_with(gains)
    floor.judge(rows)
    assert rows[-1].z > 3 and not rows[-1].candidate


def test_a_candidate_needs_the_gain_over_both_nulls_and_enough_letters():
    gains = list(np.random.default_rng(0).normal(0, 20, 60)) + [500.0]
    rows = rows_with(gains)
    floor.judge(rows)
    assert rows[-1].candidate and sum(r.candidate for r in rows) == 1
    for kwargs in ({"c_atoms": -0.1}, {"c_dealt": -0.1}, {"letters": 50}, {"w": 0.0}):
        again = rows_with(gains, **kwargs)
        floor.judge(again)
        assert not again[-1].candidate


def test_the_family_without_power_gives_no_candidate_and_nothing_found_is_weak():
    gains = list(np.random.default_rng(0).normal(0, 20, 60)) + [500.0]
    rows = rows_with(gains)
    for r in rows:
        r.family = "any"
    floor.judge(rows)
    assert rows[-1].z > 3 and not rows[-1].candidate
    assert floor.verdict(rows, True).startswith("verdict: weak")
    assert floor.verdict(rows, False).startswith("verdict: control failed")


def test_the_words_null_keeps_the_read_words_whole(universe, composer, sections, page):
    book = composer.codebook(st.Program("q1", ("below",), "sign"))
    got = rd.read(universe, book, page)
    dealt = rd.dealt_read_words(sections, got.pieces, random.Random(4))
    for words, read_words, out in zip(sections, got.pieces, dealt):
        wanted = sorted(tuple(x for piece in w for x in piece) for w in read_words if w is not None)
        found = sorted(tuple(unit[0][0][0] for unit in chains[0]) for chains, w in zip(out, read_words) if w is not None)
        assert wanted == found
        assert all(chains is original for chains, original, w in zip(out, words, read_words) if w is None)


def test_the_round_trip_on_a_clean_book_finds_settings_and_letters(universe, sections):
    """A book without gaps or collisions, other tables per setting: everything comes back, the settings blind."""
    rng = np.random.default_rng(0)
    singles = [k for k, p in enumerate(universe.pieces) if len(p) == 1 and not p[0].startswith("[")][:20]
    book = np.stack([rng.permutation(singles)[:17] for _ in range(30)])[:, :, None]
    settings = [3, 17, 29]
    made = pl.write(universe, book, settings, pl.lengths_of(sections), pl.latin_letters(4000), 1)
    got = sg.straighten(universe, book, rd.page_of(universe, made.sections), 1, **sg.QUICK)
    assert got.settings == settings
    assert pl.letters_back(got.solution, got.read, made) > 0.95


@pytest.mark.integration
def test_the_gate_program_comes_back_and_its_step_switched_off_does_not(universe, composer, sections):
    plain = pl.latin_letters(8000)
    book = composer.codebook(GATE)
    settings, permutation = pl.favourable_draw(book, plain, 1)
    assert min(pl.table_distance(book, a, b) for a, b in ((settings[0], settings[1]), (settings[0], settings[2]), (settings[1], settings[2]))) >= pl.MIN_TABLE_DISTANCE
    made = pl.write(universe, book, settings, pl.lengths_of(sections), plain, 1, permutation=permutation)
    assert made.left_out > 0
    page = rd.page_of(universe, made.sections)
    flat = [rd.read(universe, book[t : t + 1], page).reading.sections[p] for p, t in enumerate(settings)]
    assert pl.round_trip(rd.Read(rd.decrypt.Reading(flat), settings, [], []), made, book)["up_to_homophones"] == 1.0
    true = sg.straighten(universe, book, page, 1)
    off = sg.straighten(universe, composer.codebook(st.Program("q1", ("thread4",), "item")), page, 1)
    assert pl.letters_back(true.solution, true.read, made) >= 0.6
    assert pl.letters_back(off.solution, off.read, made) < 0.3
    assert true.value > off.value + 200
