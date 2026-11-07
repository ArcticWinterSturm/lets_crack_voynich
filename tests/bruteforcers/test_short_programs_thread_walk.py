import itertools

import pytest
import numpy as np

from box.wheel import angle_rings
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import positions as ps
from bruteforcers.short_programs import thread_walk as tw


@pytest.fixture(scope="module")
def universe():
    return tw.Universe()


@pytest.fixture(scope="module")
def drawn(universe):
    return tw.Board(universe)


@pytest.fixture(scope="module")
def two_lines(universe):
    """The first two lines of f66r as one section (a new line inside it)."""
    text = ps.manuscript_text("f66r:paragraph")
    keep = [k for k, line in enumerate(text.lines[0]) if line < 2]
    return universe.text(
        ps.Text(
            "test:two_lines",
            [[text.sections[0][k] for k in keep]],
            [[text.lines[0][k] for k in keep]],
            [[text.written[0][k] for k in keep]],
        )
    )


def test_the_board_lays_the_thread_on_the_row_place_by_place(universe, drawn):
    assert drawn.at.shape == (204, st.PLACES, 9, 3)
    setting = int(np.flatnonzero(drawn.settings == 63)[0])
    start = tw.POINT_SETS[3].index("start")
    before = tw.CUT_KINDS.index((0, "before"))
    after = tw.CUT_KINDS.index((2, "after"))
    assert universe.reading.pieces[drawn.at[setting, 53, before, start]] == ("q", "o", "k")
    assert universe.reading.pieces[drawn.at[setting, 52, after, start]] == ("e", "e", "o", "d", "y")


def test_a_dealt_board_writes_pieces_of_the_same_universe(universe, drawn):
    dealt = tw.Board(universe, angle_rings.dealt(angle_rings.load(), 1))
    assert (dealt.at >= -1).all()
    assert set(np.unique(dealt.at[dealt.at >= 0])) <= set(range(len(universe.reading.pieces)))
    assert not np.array_equal(dealt.at, drawn.at)


@pytest.mark.parametrize("step", [0, 1, 2, None])
def test_reach_is_the_least_move_around_the_row(step):
    rng = np.random.default_rng(3)
    values = rng.integers(0, 50, size=(2, st.PLACES, 3)).astype(np.float32)
    got = tw.reach(values, step)
    away = tw.reach_away(values, step)
    limit = st.PLACES // 2 if step is None else step
    for n in range(st.PLACES):
        moves = range(-limit, limit + 1)
        assert np.allclose(got[:, n], np.min([values[:, (n - m) % st.PLACES] + abs(m) for m in moves], axis=0))
        others = [values[:, (n - m) % st.PLACES] + abs(m) for m in moves if m != 0]
        expected = np.min(others, axis=0) if others else np.full(values[:, n].shape, tw.INF)
        assert np.allclose(away[:, n], expected)


AXES = [
    tw.Walk(step=2),
    tw.Walk(step=1, line="carry", slip="stay"),
    tw.Walk(step=3, pieces=None),
    tw.Walk(step=2, pair="item", line="carry"),
    tw.Walk(step=0),
    tw.Walk(step=1, points=1),
]


@pytest.mark.parametrize("walk", AXES, ids=[w.name for w in AXES])
def test_the_vm_reads_the_value_and_the_walk_the_scan_finds(universe, drawn, two_lines, walk):
    board = drawn if walk.points == 3 else tw.Board(universe, points=walk.points)
    found = tw.score(board, two_lines, walk)
    read = tw.read_walk(universe, board, two_lines, walk, found.settings)
    assert [-v for v in read.values] == found.costs
    assert tw.walked(read) == [found.walked]
    for word in itertools.chain.from_iterable(read.words):
        if word is None:
            continue
        assert walk.pieces is None or walk.pieces[0] <= len(word) <= walk.pieces[1]
        assert all(p.move is None or abs(p.move) <= walk.step for p in word)


def test_the_reader_counts_at_least_the_path_and_the_ties_include_it(universe, drawn, two_lines):
    walk = tw.Walk(step=2)
    found = tw.score(drawn, two_lines, walk)
    read = tw.read_walk(universe, drawn, two_lines, walk, found.settings)
    setting = read.settings[0]
    checked = 0
    for k, word in enumerate(read.words[0]):
        if word is None:
            continue
        ty = two_lines.types[two_lines.word_type[k]]
        entry = None if word[0].move is None else (word[0].place - word[0].move) % st.PLACES
        assert tw.word_readings(drawn, ty, setting, entry, walk) >= 1
        assert tw.word_readings(drawn, ty, setting, None, tw.Walk(step=None)) >= 1
        assert tw.word_ties(drawn, ty, setting, entry, word[-1].place, walk) >= 1
        checked += 1
    assert checked >= 5


def test_a_plant_of_the_walk_is_read_back_at_its_step(universe, drawn):
    shape = ps.manuscript_text("f58r:line")
    shape = ps.Text("shape", shape.sections[:4], shape.lines[:4], shape.written[:4])
    plant = tw.write_plant(drawn, shape, 1, 5, "test:plant")
    assert all(2 <= len(word) <= 4 for row in plant.truth for word in row)
    assert all(abs(p.move) <= 1 for row in plant.truth for word in row for p in word)
    words = universe.text(plant.text)
    at_one = tw.score(drawn, words, tw.Walk(step=1))
    at_zero = tw.score(drawn, words, tw.Walk(step=0))
    assert at_one.coverage >= 0.85
    assert at_zero.coverage < at_one.coverage
