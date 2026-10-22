import numpy as np

import quarter_automaton as qa


def test_d_in_counts_f_to_p_inside_lines():
    a, b, kind = np.array([0, 1, 2]), np.array([1, 2, 3]), np.array([0, 0, 1])
    d_in, back = qa.fp_stats(a, b, kind)
    lab = np.array([0, 1, 1, 0])
    assert d_in(lab) == 1.0
    assert back(lab) == 1.0


def test_up_weights_favour_the_bench_of_f():
    up = qa.glyph_weights(False, frozenset((0, 1)))
    down = qa.glyph_weights(True, frozenset((0, 1)))
    assert up["f"] > 0 > down["f"]


def test_hmm_finds_a_sticky_two_state_chain():
    rng = np.random.default_rng(0)
    ab = qa.Alphabet()
    for g in "xy":
        ab.u(((g,),))
    W = np.array([[0.9, 0.1], [0.1, 0.9]])
    lines = []
    for _ in range(200):
        s, units = int(rng.integers(2)), []
        for _ in range(20):
            units.append(int(rng.random() < W[s, 1]))
            if rng.random() < 0.1:
                s = 1 - s
        lines.append(units)
    ids = np.array([u for ln in lines for u in ln])
    seq = qa.Seq(ids, np.arange(len(ids)), np.repeat(np.arange(200), 20), np.tile(np.arange(20), 200), 200, 20, len(ids))
    R, valid = qa.readings_tensor(ab)
    B = np.array([0.5, 0.5])
    ll4, A, lam, pi, occ = qa.fit_hmm(seq, W, B, R, valid, iterations=60)
    ll1, *_ = qa.fit_hmm(seq, W.mean(0, keepdims=True), B, R, valid)
    assert ll4 > ll1
    assert A[0, 0] > 0.8 and A[1, 1] > 0.8


def test_into_one_counts_only_the_column_of_quarter_one():
    A = np.full((4, 4), 0.25)
    assert abs(qa.into_one(A) - 3 / 12) < 1e-9


def test_norm_into_is_one_for_a_uniform_chain():
    A = np.full((4, 4), 0.25)
    occ = np.full(4, 0.25)
    assert abs(qa.norm_into(A, occ, 0) - 1.0) < 1e-9
