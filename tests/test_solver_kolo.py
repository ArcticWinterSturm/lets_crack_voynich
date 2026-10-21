import math
import itertools

import numpy as np

import solver_kolo as sk


def test_first_and_last_units_read_in_the_canon():
    sk.set_unit("word")
    try:
        assert sk.front_signs("ckhey") == {"k", "e"}
        assert sk.front_signs("shedy") == {"s", "r", "d", "e"}
        assert sk.front_signs("aiin") == {"aiin"}
        assert sk.front_signs("qokeedy") == {"q"}
        assert sk.front_signs("cthy") == {"t", "e"}
        assert sk.back_signs("okeeod") == {"d"}
        assert sk.back_signs("dkedar") == {"ar"}
    finally:
        sk.set_unit("frame")


def test_frames_are_cut_as_lamac_ramstav_cuts_them():
    assert sk.first_key("okeeod") == (("o",),) and sk.last_key("okeeod") == (("d",),)
    assert sk.first_key("kedar") == sk.EMPTY_KEY and sk.last_key("kedar") == (("ar",),)
    assert sk.first_key("qokeedy") == (("q",),) and sk.last_key("qokeedy") == (("y",),)
    assert sk.first_key("daiin") == (("d",),) and sk.last_key("daiin") == sk.EMPTY_KEY
    assert sk.front_signs("chedy") == {sk.EMPTY}


def test_wheel_row_and_rays():
    wheel = sk.load_wheel()
    assert wheel.row[:17] == ["o", "l", "d", "r", None, None, "k", "m", "f", None, "t", None, None, None, "y", "e", None]
    assert wheel.row[34 + 8] == "p"
    assert sk.load_wheel(r_twelve=True).row[11] == "r"
    shuffled = wheel.shuffled(np.random.default_rng(1))
    assert all(shuffled.row[q * 17 + p] is None or shuffled.row[p] == shuffled.row[q * 17 + p] or {shuffled.row[p], shuffled.row[q * 17 + p]} == {"f", "p"} for q in range(4) for p in range(17))
    assert sorted(t for t, _, _ in shuffled.rings[3]) == sorted(t for t, _, _ in wheel.rings[3])


def tiny():
    cats = {"F": [(("o",),), (("l",),), (("d",),)], "S": [(("d",),)]}
    obs = {"F": np.array([[3, 0, 1, 2, 3], [3, 2, 3, 3, 3]], dtype=np.int32), "S": np.array([[0, 1, 1, 1, 1], [1, 1, 1, 1, 1]], dtype=np.int32)}
    lengths = np.array([3, 1])
    return sk.Encoded(obs, np.arange(4)[None, :] < lengths[:, None], cats, lengths, 4)


def test_forward_backward_is_the_sum_over_every_path():
    rng = np.random.default_rng(1)
    S = 5
    enc = tiny()
    spec = sk.Spec(S, "free", ("F", "S"), {})
    P = sk.Params(np.array([[0.5, 0.1, 0.1, 0.1]]), np.array([[2, 1, 3, 4]]), np.array([0.2]), rng.dirichlet(np.ones(S))[None], rng.dirichlet(np.ones(S))[None], np.array([False]))
    P.E = {"F": rng.dirichlet(np.ones(3), size=(1, S)), "S": np.full((1, S, 1), 0.7)}
    stats = sk.forward_backward(enc, spec, P, P.E)

    def step(s, t):
        return P.eps[0] * P.pi[0, t] + sum(P.w[0, j] * ((s + P.shifts[0, j]) % S == t) for j in range(4))

    for n in range(2):
        total = 0.0
        for path in itertools.product(range(S), repeat=enc.lengths[n] + 1):
            p = P.pi0[0, path[0]] * math.prod(step(a, b) for a, b in zip(path, path[1:]))
            for t, s in enumerate(path):
                for h in ("F", "S"):
                    if enc.obs[h][n, t] < len(enc.cats[h]):
                        p *= P.E[h][0, s, enc.obs[h][n, t]]
            total += p
        assert math.isclose(math.log(total), stats["loglik"][0, n], rel_tol=1e-9)
    assert math.isclose(stats["xi"].sum() + stats["jump"].sum(), 4.0)


def walk(k: int, pieces: int, share: float, rng: np.random.Generator) -> list[sk.Piece]:
    wheel = sk.load_wheel()
    out = []
    others = [(("q",),), (("ar",),), (("e", "e"),)]
    for i in range(pieces):
        s = 20 if rng.random() < 0.8 else int(rng.integers(68))
        words = []
        for _ in range(9):
            s = (s + k) % 68
            sign = wheel.row[s]
            key = ((sign,),) if sign and rng.random() < share else others[int(rng.integers(3))]
            words.append(sk.Word(key, key, ""))
        out.append(sk.Piece(f"p{i // 10}", words, None))
    return out


def test_the_bound_model_finds_a_planted_step_and_the_free_one_does_not_beat_it():
    rng = np.random.default_rng(3)
    pieces = walk(3, 80, 0.6, rng)
    found = sk.solve(pieces, "B", sk.load_wheel(), ks=[1, 2, 3, 5], iterations=12, inner=False)
    assert found["best_k"] == 3
    assert found["stage1"] > 0.3
    assert found["start"] % 17 == 23 % 17
    words = [w for p in pieces for w in p.words]
    dealt = [sk.Piece(p.page, [words[i] for i in rng.permutation(len(words))[:9]], None) for p in pieces]
    assert sk.solve(dealt, "B", sk.load_wheel(), ks=[1, 2, 3, 5], iterations=12, inner=False)["stage1"] < 0.05


def test_the_seam_null_keeps_the_last_units_and_the_seam_table():
    rng = np.random.default_rng(5)
    keys = [((x,),) for x in "oldry"]
    pieces = [sk.Piece(f"p{i % 3}", [sk.Word(keys[rng.integers(5)], keys[rng.integers(5)], "") for _ in range(rng.integers(2, 8))], None) for i in range(30)]
    dealt = sk.seam_null(pieces, rng)

    def table(ps):
        return sorted(((p.page, p.words[j - 1].last if j else None, p.words[j].first) for p in ps for j in range(len(p.words))), key=repr)

    assert [[w.last for w in p.words] for p in dealt] == [[w.last for w in p.words] for p in pieces]
    assert table(dealt) == table(pieces)
    placed = sk.place_null(pieces, rng)
    assert sorted((p.page, j, w.first) for p in placed for j, w in enumerate(p.words)) == sorted((p.page, j, w.first) for p in pieces for j, w in enumerate(p.words))


def test_the_status_runs_to_a_forced_hundred_percent(monkeypatch):
    import lamac
    import lamac_view

    seen = []
    monkeypatch.setattr(lamac, "put_status", lambda name, text, status_dir, force=False: seen.append((name, text, force)))
    pieces = walk(3, 4, 0.6, np.random.default_rng(3))
    wheel = sk.load_wheel()
    for stage in ("1", "2"):
        seen.clear()
        progress = sk.Progress("solverkolo_x", stage)
        if stage == "1":
            warm = sk.stage_one(pieces, "B", wheel, ks=[1, 3], iterations=2, progress=progress)["warm"]
        else:
            sk.stage_two(pieces, "B", wheel, sk.ranked_warm([warm], 0), [0], iterations=2, progress=progress)
        assert math.isclose(progress.done, progress.total)
        progress.finish()
        heads = [lamac_view.PROGRESS.search(text) for _, text, _ in seen]
        assert all(heads) and {name for name, _, _ in seen} == {"solverkolo_x"}
        percents = [int(m.group(5)) for m in heads]
        assert percents == sorted(percents) and percents[0] < 100
        assert heads[-1].group(1) == f"stage{stage}" and heads[-1].group(4) == "done" and percents[-1] == 100 and seen[-1][2]


def test_expand_names():
    assert sk.expand(["manuscript", "wheel0-2", "seam3"]) == ["manuscript", "wheel0", "wheel1", "wheel2", "seam3"]
