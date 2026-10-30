import random

import numpy as np
import pytest

from analysis.f66r import qline_moves as q


@pytest.fixture(scope="module")
def wheel():
    geometry = q.load_geometry()
    real = q.real_board(geometry)
    q.STATE.update(geometry=geometry, boards=[real, real.swapped(geometry.index(1, 24))])
    q.ENGINES.clear()
    return geometry, real


def test_anchor_is_qokar_and_q_stands_once(wheel):
    geometry, real = wheel
    assert real.texts[real.anchor] == "qokar"
    assert real.index[("q",)].tolist() == [real.anchor]


def test_thread_from_qokar_cuts_sheky_on_ring_4(wheel):
    geometry, _ = wheel
    moves = q.moves_for(geometry, q.MAIN)
    anchor = geometry.index(*q.ANCHOR)
    sheky = geometry.index(4, 30)
    assert ("thread r4", sheky) in moves.neighbours[anchor]
    assert moves.distance[anchor, sheky] == 1


def test_skip_two_jumps_over_the_neighbour(wheel):
    geometry, _ = wheel
    moves = q.moves_for(geometry, q.MAIN)
    anchor = geometry.index(*q.ANCHOR)
    assert ("skip +2", geometry.index(1, 41)) in moves.neighbours[anchor]
    assert ("skip -2", geometry.index(1, 37)) in moves.neighbours[anchor]
    assert all(t != geometry.index(1, 40) for label, t in moves.neighbours[anchor] if label.startswith("skip"))


def test_splits_are_pieces_on_the_wheel(wheel):
    _, real = wheel
    found = list(q.splits(("q", "o", "k", "ar"), real.index))
    assert (("q", "o", "k", "ar"),) in found
    assert all(1 <= len(split) <= q.MAX_PIECES and all(p in real.index for p in split) for split in found)


def test_qokar_from_the_anchor_costs_nothing(wheel):
    geometry, real = wheel
    engine = q.engine_for(q.MAIN, 0)
    best = q.explanations(engine, (("q", "o", "k", "ar"),), {real.anchor: 0})[0]
    assert best.cost == (0, 1)
    assert best.slots == (real.anchor,)


def test_word_step_agrees_with_explicit_explanations(wheel):
    geometry, real = wheel
    engine = q.engine_for(q.MAIN, 0)
    rng = random.Random(3)
    state = np.full(len(geometry.slots), q.NEG, dtype=np.int64)
    for s in rng.sample(range(len(geometry.slots)), 5):
        state[s] = rng.randrange(0, 200)
    reading = (("o", "k", "e", "d", "y"),)
    stepped = engine.word_step(state, reading)
    starts = {int(s): int(state[s]) for s in np.nonzero(state > q.NEG // 2)[0]}
    for end in np.nonzero(stepped > q.NEG // 2)[0][:6]:
        found = q.explanations(engine, reading, starts, end=int(end))
        assert found
        assert starts[found[0].start] + q.SCALE * (q.FULL - q.MOVE_WEIGHT * found[0].moves - found[0].n_pieces) + 1 == stepped[end]


def test_q_word_resets_to_the_anchor(wheel):
    geometry, real = wheel
    word = q.WordForm("qokar", "t", True, (("q", "o", "k", "ar"),))
    value, history = q.line_value(q.engine_for(q.MAIN, 0), [word])
    before, _ = history[0]
    assert np.nonzero(before > q.NEG // 2)[0].tolist() == [real.anchor]
    assert value // q.SCALE == q.FULL - 1 and value % q.SCALE == 1


def test_swap_moves_only_qokar_and_the_anchor(wheel):
    geometry, real = wheel
    k = geometry.index(1, 24)
    moved = real.swapped(k)
    assert moved.anchor == k and moved.texts[k] == "qokar" and moved.texts[real.anchor] == real.texts[k]
    assert sum(a != b for a, b in zip(real.texts, moved.texts)) == 2


def test_backtrack_explains_as_many_words_as_the_programme(wheel):
    geometry, real = wheel
    engine = q.engine_for(q.MAIN, 0)
    qlines = q.load_lines()[0]
    for line in qlines:
        value, history = q.line_value(engine, line)
        steps = q.backtrack(engine, line, history)
        assert sum(step is not None for step in steps) == value % q.SCALE
        assert sum(q.FULL - q.MOVE_WEIGHT * step.moves - step.n_pieces for step in steps if step) == value // q.SCALE
