import math
import itertools

import numpy as np

import solver_kolo as sk
import solver_kolo_motion as sm
from test_solver_kolo import tiny


def test_forward_backward_is_the_sum_over_every_path_with_a_row_per_move():
    rng = np.random.default_rng(1)
    S = 5
    enc = tiny()
    spec = sk.Spec(S, "free", ("F", "S"), {})
    P = sk.Params(np.zeros((1, 4)), np.zeros((1, 4), dtype=np.int64), np.ones(1), rng.dirichlet(np.ones(S))[None], rng.dirichlet(np.ones(S))[None], np.array([True]))
    P.E = {"F": rng.dirichlet(np.ones(3), size=(1, S)), "S": np.full((1, S, 1), 0.7)}
    motion = sm.Motion(["a", "b"], rng.dirichlet(np.ones(S), size=2) * np.array([[0.8], [0.6]]), np.array([0.2, 0.4]), np.array([False, True]))
    cov = np.array([[0, 1, 0, 1], [1, 0, 0, 0]])
    stats = sm.forward_backward(enc, spec, P, motion, P.E, cov)

    def step(u, s, t):
        return motion.eps[u] * P.pi[0, t] + motion.w[u, (t - s) % S]

    total_ll = 0.0
    for n in range(2):
        total = 0.0
        for path in itertools.product(range(S), repeat=enc.lengths[n] + 1):
            p = P.pi0[0, path[0]] * math.prod(step(cov[n, t], a, b) for t, (a, b) in enumerate(zip(path, path[1:])))
            for t, s in enumerate(path):
                for h in ("F", "S"):
                    if enc.obs[h][n, t] < len(enc.cats[h]):
                        p *= P.E[h][0, s, enc.obs[h][n, t]]
            total += p
        total_ll += math.log(total)
    assert math.isclose(total_ll, stats["loglik"], rel_tol=1e-9)
    assert math.isclose(stats["xi"].sum() + stats["jumps"].sum(), 4.0)
    assert math.isclose(stats["xi"][0].sum() + stats["jumps"][0].sum(), 2.0)


def test_m2_reads_a_planted_table_of_the_last_unit():
    rng = np.random.default_rng(4)
    wheel = sk.load_wheel()
    table = {"y": 3, "ar": 7, "l": 12}
    others = [(("q",),), (("e", "e"),)]
    pieces = []
    for i in range(90):
        s = 20 if rng.random() < 0.8 else int(rng.integers(68))
        words = []
        for j in range(9):
            if j:
                s = (s + table[sm.label(sm.last_unit(words[-1].written))]) % 68
            sign = wheel.row[s]
            key = ((sign,),) if sign and rng.random() < 0.7 else others[int(rng.integers(2))]
            words.append(sk.Word(key, key, "o" + list(table)[int(rng.integers(3))]))
        pieces.append(sk.Piece(f"p{i // 10}", words, None))
    row = sm.fit_motion(pieces, "M2", wheel, sk.PLACES, 1, iterations=20)
    tops = {name: sm.top_shift(w)[0] for name, w in zip(row["rows"], row["w"])}
    assert {u: tops[u] for u in table} == table
    assert row["gain"] > 0.3


def test_job_names_are_unique_and_carry_the_prefix():
    lines = sm.job_lines(["clean"], ["2"], 9)
    names = [line.split("--job ")[1] for line in lines]
    assert len(set(names)) == len(names) and all(n.startswith("solvermotion_") for n in names)
    assert all(line.startswith("solvermotion: run ") for line in lines)
    texts = [t for line in lines if " M1 " in line for t in line.split("--texts ")[1].split(" --job")[0].split()]
    assert texts[0] == "manuscript" and len(texts) == 1 + sk.WHEELS + 9 + 9 + 4


def test_the_glyph_chains_are_the_sum_over_every_reading_and_path():
    rng = np.random.default_rng(2)
    S = 4
    units = [[(("o",),), (("e", "k", "e"), ("k", "e", "e"))], [(("y",),)]]
    rows = sm.glyph_rows([units], "M3b")
    glyphs = {"e": 0, "k": 1, "o": 2, "y": 3}
    steps = sm.glyph_steps([units], rows, glyphs)
    motion = sm.Motion(rows, rng.dirichlet(np.ones(S), size=len(rows)) * 0.7, np.full(len(rows), 0.3), np.zeros(len(rows), dtype=bool))
    Ept = np.concatenate([rng.random((4, S)), np.ones((1, S))])
    pi, pi0 = rng.dirichlet(np.ones(S)), rng.dirichlet(np.ones(S))
    stats = sm.units_forward_backward(steps, Ept, pi, pi0, motion)
    index = {name: i for i, name in enumerate(rows)}

    def move(row, a, b):
        return motion.eps[row] * pi[b] + motion.w[row, (b - a) % S]

    total = 0.0
    for reading in units[0][1]:
        seq = ["o", *reading, "y"]
        moves = [index.get(g, index[sm.OTHER]) for g in seq[:-1]]
        moves[-1] = index[sm.WORD]
        for path in itertools.product(range(S), repeat=len(seq)):
            p = 0.5 * pi0[path[0]] * math.prod(move(r, a, b) for r, a, b in zip(moves, path, path[1:]))
            total += p * math.prod(Ept[glyphs[g], s] for g, s in zip(seq, path))
    assert math.isclose(math.log(total), stats["loglik"], rel_tol=1e-9)
    assert math.isclose(stats["xi"].sum() + stats["jumps"].sum(), 4.0)
    assert math.isclose(stats["GT"].sum(), 5.0)
