import random

import pytest
import numpy as np

from vm2 import lattices
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

PROGRAM = st.Program("q2", ("thread3",), "span_one")


@pytest.fixture(scope="module")
def world():
    wheel = st.Wheel()
    wheel.add_spans()
    return wheel, st.Composer(wheel), rd.Universe.of(wheel)


def test_two_spans_after_each_other_are_the_span_over_both(world):
    _, composer, universe = world
    book = composer.span_book(PROGRAM)
    checked = 0
    for s in (0, 5, 100, 200):
        table = book[s]
        for a in range(st.NP):
            for b in range(st.NP):
                for c in range(st.NP):
                    if min(table[a, b], table[b, c], table[a, c]) < 0:
                        continue
                    whole = universe.pieces[table[a, c]]
                    parts = universe.pieces[table[a, b]] + universe.pieces[table[b, c]]
                    if len(parts) <= st.SPAN_MAX:
                        assert parts == whole
                        checked += 1
    assert checked > 50


def test_the_tails_of_the_axes(world):
    _, composer, universe = world
    one = composer.span_book(PROGRAM)
    item = composer.span_book(st.Program("q2", ("thread3",), "span_item"))
    after = composer.span_book(st.Program("q2", ("thread3",), "span_next"))
    assert (one[:, :, : st.NP] == item[:, :, : st.NP]).all()
    assert (after[:, :, : st.NP] == one[:, :, : st.NP]).all()
    assert (after[:, :, st.SPAN_TAIL] == -1).all()
    tails = [universe.pieces[x] for x in one[:, :, st.SPAN_TAIL].reshape(-1) if x >= 0]
    assert tails and all(len(t) == 1 for t in tails)
    long_tails = [universe.pieces[x] for x in item[:, :, st.SPAN_TAIL].reshape(-1) if x >= 0]
    assert max(len(t) for t in long_tails) > 1
    assert all(t[0] == universe.pieces[x][0] for t, x in zip(long_tails, one[:, :, st.SPAN_TAIL].reshape(-1)) if x >= 0)


def test_a_span_starts_with_the_tail_of_one_sign(world):
    _, composer, universe = world
    book = composer.span_book(PROGRAM)
    for s, x, y in zip(*np.nonzero(book[:, :, : st.NP] >= 0)):
        assert universe.pieces[book[s, x, y]][0] == universe.pieces[book[s, x, st.SPAN_TAIL]][0]


def test_a_span_book_wants_a_span_and_no_walk(world):
    _, composer, _ = world
    with pytest.raises(ValueError):
        composer.span_book(st.Program("next.letter", ("thread3",), "span_one"))
    with pytest.raises(ValueError):
        composer.span_book(st.Program("q1", ("thread3",), "item"))
    assert composer.span_book(st.Program("any", ("thread3",), "span_one")).shape[1:] == (4 * st.NP, 4 * st.NP + 1)


def test_packed_cells_keep_every_piece_once():
    book = np.array([[[3, -1, 3, 7], [-1, -1, -1, -1]]])
    packed = st.packed_cells(book)
    assert packed.tolist() == [[[3, 7], [-1, -1]]]


def test_the_shorter_way_reads_a_span_back_from_the_earlier_thread(world):
    _, composer, universe = world
    ahead = composer.span_book(st.Program("q3", ("thread4",), "span_one"))
    arc = composer.span_book(st.Program("q3", ("thread4",), "arc_one"))
    s = 10
    for a in range(st.NP):
        for b in range(a + 1, st.NP):
            if arc[s, a, b] >= 0 and arc[s, b, a] >= 0:
                assert arc[s, a, b] == arc[s, b, a] == ahead[s, a, b]
    doubled = [universe.pieces[arc[s, x, x]] for x in range(st.NP) if arc[s, x, x] >= 0]
    assert doubled and all(len(p) == 1 for p in doubled)
    assert (arc[s, :, : st.NP] >= 0).mean() > (ahead[s, :, : st.NP] >= 0).mean()


@pytest.mark.parametrize("output", ("arc_one", "arc_item", "arc_next"))
def test_the_strict_reading_reads_the_plant_and_not_its_atoms(world, output):
    _, composer, universe = world
    book = composer.span_book(st.Program("q3", ("thread4",), output))
    plain = pl.latin_letters(1500)
    setting = int(np.flatnonzero((book >= 0).any((1, 2)))[7])
    permutation = np.random.default_rng(3).permutation(pl.ALPHABET)
    made = sp.write(universe, book, output, [setting], [[5, 3, 6, 4, 7, 2, 5, 6, 4, 3] * 3], plain, 3, permutation)
    walk = sp.SpanWalk(output)
    got = rd.read(universe, book[setting : setting + 1], rd.page_of(universe, made.plant.sections), walk=walk)
    atoms = rd.page_of(universe, [rd.dealt_words(made.plant.sections[0], random.Random(1))])
    assert got.words_read == 1.0
    assert rd.read(universe, book[setting : setting + 1], atoms, walk=walk).words_read < 0.8


def test_a_word_the_strict_reading_cannot_read_is_skipped_not_the_section(world):
    _, composer, universe = world
    book = composer.span_book(st.Program("q3", ("thread4",), "arc_one"))
    tail = universe.pieces[book[0, 0, st.SPAN_TAIL]]
    words = [[lattices.chain_of_units(units)] for units in (tail, ("q",), tail)]
    got = rd.read(universe, book[0:1], rd.page_of(universe, [words]), walk=sp.SpanWalk("arc_one"))
    assert got.reading.sections[0][1] is None
    assert got.reading.sections[0][0] is not None and got.reading.sections[0][2] is not None


@pytest.mark.parametrize("output", st.SPANS)
def test_the_plant_reads_back_whole_under_its_setting(world, output):
    _, composer, universe = world
    program = st.Program("q3", ("thread4",), output)
    book = composer.span_book(program, gap="none" if output in st.BEAKS else "letter")
    plain = pl.latin_letters(1500)
    shape = [[5, 3, 6, 4, 7, 2, 5, 6, 4, 3] * 3]
    setting = int(np.flatnonzero((book >= 0).any((1, 2)))[7])
    permutation = np.random.default_rng(3).permutation(pl.ALPHABET)
    made = sp.write(universe, book, output, [setting], shape, plain, 3, permutation)
    assert made.plant.written > 0
    page = rd.page_of(universe, made.plant.sections)
    got = rd.read(universe, st.packed_cells(book)[setting : setting + 1], page, packed=True)
    assert got.words_read == 1.0
    assert all(len(letters) >= 1 for letters in made.plant.truth[0])


@pytest.mark.parametrize("beak", st.BEAKS)
def test_a_piece_up_to_the_beak_runs_from_the_thread_to_the_stopper(world, beak):
    wheel, composer, universe = world
    book = composer.span_book(st.Program("q2", ("thread3",), beak), gap="none")
    one = composer.span_book(PROGRAM)
    assert (book == book[:, :, :1]).all()
    signs = wheel.spans[3].signs
    ring = signs + signs[: st.SPAN_MAX + 1]
    stops = ("v",) if beak == "beak_v" else ("v", "@172;")
    written = 0
    for s, x in zip(*np.nonzero(book[:, :, 0] >= 0)):
        piece = universe.pieces[book[s, x, 0]]
        assert not set(piece) & set(stops)
        assert piece[0] == universe.pieces[one[s, x, st.SPAN_TAIL]][0]
        n = len(piece)
        assert any(ring[i : i + n] == piece and ring[i + n] in stops for i in range(len(signs)))
        written += 1
    assert written > 10
