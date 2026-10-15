import math
import random
import argparse

import pytest

import lamac
import lamac_kolo as kolo
from language_model import Language


@pytest.fixture(scope="module")
def lang():
    return Language("ofr", "medieval")


@pytest.fixture(scope="module")
def wheel():
    return kolo.Wheel(kolo.load_rings(), "shift")


@pytest.fixture(scope="module")
def items():
    lines = lamac.lines_of("23")[:12]
    items, n_states = lamac.prepare(lines, "states64", "sign")
    return items, n_states, kolo.class_of_states(lines)


def test_row_has_four_quarters_of_seventeen(wheel):
    assert len(wheel.quarters) == 4
    assert all(len(q) == 17 for q in wheel.quarters)
    assert wheel.quarters[0][:4] == ["o", "l", "d", "r"]
    assert len(wheel.signs) == 17


def test_shift_and_facing_stay_inside_the_quarter_and_turn_moves_them():
    rings = kolo.load_rings()
    for mode in ("shift", "facing"):
        w = kolo.Wheel(rings, mode)
        for turn in (0, 5, 16):
            outs = [w.map(x, 0, turn)[0][0] for x in w.places[0]]
            assert set(outs) <= set(w.quarters[0])
            assert len(set(outs)) >= 15
        assert w.map("o", 0, 0)[0] != w.map("o", 0, 1)[0]
    assert kolo.Wheel(rings, "shift").map("o", 0, 0)[0] == ["o"]
    assert kolo.Wheel(rings, "facing").map("o", 0, 0)[0] == ["@172;"]


def test_map_of_the_inverse_gives_the_sign_back(wheel):
    rng = random.Random(3)
    missing = 0
    for _ in range(300):
        out = rng.choice(wheel.quarters[1])
        turn, k, step = rng.randrange(17), rng.randrange(7), rng.randrange(17)
        x = wheel.inverse(out, 1, turn, k, step)
        if x is None:
            missing += 1
            continue
        assert wheel.map(x, 1, turn, k, step)[0] == [out]
    assert missing < 0.15 * 300


def test_signs_outside_the_row_pass_through(wheel):
    assert wheel.map("ch", 0, 3) == (["ch"], 0)
    assert wheel.map("aiin", 2, 9, 2, 1) == (["aiin"], 0)


def test_step_moves_later_signs_of_the_word(wheel):
    assert wheel.map("o", 0, 0, 0, 1)[0] == ["o"]
    assert wheel.map("o", 0, 0, 1, 1)[0] == ["l"]
    assert wheel.map("o", 0, 0, 2, 1)[0] == ["d"]


def test_shuffled_wheel_keeps_the_signs(wheel):
    other = wheel.shuffled(random.Random(1))
    assert sorted(other.quarters[0]) == sorted(wheel.quarters[0])
    assert other.quarters[0] != wheel.quarters[0]


def test_wheel_scorer_increment_equals_full_recount(items, lang, wheel):
    rows, n_states, classes = items
    sc = kolo.WheelScorer(rows, lang, 4.0, wheel, classes)
    rng = random.Random(2)
    turns = [rng.randrange(17) for _ in range(n_states)]
    sc.set_turns(turns, 1)
    key = {z: rng.choice("estan") for z in set(wheel.signs) | set(sc.signs)}
    sc.set_key(key)
    for step in range(40):
        z = rng.choice(sorted(sc.by_out))
        new = rng.choice(["", "e", "s", "t", "a"])
        positions = sorted(sc.by_out[z])
        old = key[z]
        key[z] = new
        d, undo, bits = sc.try_positions(positions, [sc.render(key, i) for i in positions], sc.cell_cost(new) - sc.cell_cost(old))
        if step % 2:
            key[z] = old
            sc.undo_positions(undo)
        else:
            sc.total_bits = bits
        fresh = kolo.WheelScorer(rows, lang, 4.0, wheel, classes)
        fresh.set_turns(turns, 1)
        fresh.set_key(key)
        assert math.isclose(sc.total_bits, fresh.total_bits, abs_tol=1e-6)
        assert sc.out == fresh.out


def test_control_is_decodable_with_the_planted_setting(lang, wheel, items):
    _, n_states, classes = items
    enc, plain_bits, noise, _, turns, step = kolo.control_items(lang, wheel, n_states, classes, random.Random(5), step=0)
    assert step == 0 and len(turns) == n_states
    assert noise < 0.1
    assert 2.5 < plain_bits < 4.0
    assert all(x in wheel.signs for row in enc for _, xs in row for x in xs)


def test_tiny_wheel_anneal_runs_and_checkpoints(items, lang, wheel, tmp_path):
    rows, n_states, classes = items
    args = argparse.Namespace(mode="shift", step=0, lang="ofr", hand="23", sample=12, moves=2000, draws=1, control_draws=1,
                              part="all", checkpoint=tmp_path / "c.json", status_dir=tmp_path / "s", cap=2, freq_cost=0.0,
                              variant="kolo", bench="sign", restarts=1, tie_cost=0.5, control_deviation=0.4, null="random", row12="r", state="states64")
    job = kolo.WheelJob(args, lang, 4.0, wheel, classes)
    bits, turns, key, sc = job.anneal_wheel("rukopis:states", rows, n_states, classes, wheel, 3.3)
    assert len(turns) == n_states and all(0 <= t < 17 for t in turns)
    assert bits < 6
    again = kolo.WheelJob(args, lang, 4.0, wheel, classes)
    bits2, turns2, key2, _ = again.anneal_wheel("rukopis:states", rows, n_states, classes, wheel, 3.3)
    assert (bits2, turns2, key2) == (bits, turns, key)


def test_queue_names_wheel_jobs():
    import lamac_queue
    assert lamac_queue.job_name(["kolo:", "--mode", "shift", "--step", "0", "--lang", "ofr"]) == "kolo_shift_step0_ofr"
    assert lamac_queue.job_name(["kolo:", "--mode", "facing", "--lang", "latin", "--part", "kontrola"]) == "kolo_facing_stepx_latin_kontrola"
    assert lamac_queue.job_name(["--variant", "states64", "--lang", "ofr", "--null", "class"]) == "states64_ofr_nullclass"


def test_twelfth_place_can_be_read_as_s():
    w = kolo.Wheel(kolo.load_rings(), "shift", "s")
    assert all(q[11] == "s" for q in w.quarters)
    assert "s" in w.signs and w.quarters[0].count("r") == 1
    import lamac_queue
    assert lamac_queue.job_name(["kolo:", "--mode", "shift", "--step", "0", "--row12", "s", "--lang", "ofr"]) == "kolo_shift_step0_row12s_ofr"


def test_turn_per_line():
    lines = lamac.lines_of("23")[:10]
    items, n_states, classes = kolo.prepare_by_line(lines, "line", "23")
    assert n_states == 10
    assert all(s == li for li, row in enumerate(items) for s, _ in row)
    import lamac_queue
    assert lamac_queue.job_name(["kolo:", "--mode", "shift", "--step", "1", "--state", "line", "--lang", "ofr"]) == "kolo_shift_step1_line_ofr"


def test_queue_names_word_jobs():
    import lamac_queue
    assert lamac_queue.job_name(["slovo:", "--lang", "latin"]) == "slovo_latin"
    assert lamac_queue.job_name(["slovo:", "--lang", "ofr", "--part", "kontrola"]) == "slovo_ofr_kontrola"


def test_free_drops_stop_at_a_quarter_of_the_output_signs_that_occur(items, lang, wheel, tmp_path):
    rows, _, _ = items
    one_state = [[(0, xs) for _, xs in row] for row in rows]
    args = argparse.Namespace(mode="shift", step=0, lang="ofr", hand="23", sample=12, moves=3000, draws=1, control_draws=1,
                              part="all", checkpoint=None, status_dir=None, cap=2, freq_cost=0.0,
                              variant="kolo", bench="sign", restarts=1, tie_cost=0.5, control_deviation=0.4, null="random", row12="r", state="states64")
    job = kolo.WheelJob(args, lang, 0.0, wheel, {0: 0})
    _, _, key, sc = job.anneal_wheel("rukopis:states", one_state, 1, {0: 0}, wheel, 3.3)
    signs = lamac.occurring(sc.by_out)
    assert len(set(key)) > len(signs)
    dropped = sum(1 for z in signs if not key[z])
    assert 0 < dropped <= max(1, len(signs) // 4)


def test_swap_exchanges_two_entries_and_keeps_cap_and_quarter():
    key = {"a": "e", "b": "e", "c": "s", "d": "", "e": "t", "qo": "ou"}
    signs = set(key)
    changes = kolo.swapped(key, "c", "d", big={"qo"})
    assert changes == {"c": "", "d": "s"}
    after = key | changes
    assert sum(1 for z in key if key[z] != after[z]) == 2
    assert sorted(after.values()) == sorted(key.values())
    assert all(lamac.allowed(after[z], z, after, signs) for z in signs)
    assert kolo.swapped(key, "a", "b", big=set()) is None
    assert kolo.swapped(key, "c", "c", big=set()) is None
    assert kolo.swapped(key, "c", "qo", big={"qo"}) is None
    assert kolo.swapped(key, "qo", "e", big={"qo", "e"}) == {"qo": "t", "e": "ou"}


def test_frequency_key_gives_the_commonest_sign_the_commonest_letter():
    by_out = {"x": {0, 1, 2}, "y": {3}, "z": {4, 5}, "w": set()}
    key = kolo.frequency_key({"x": "a", "y": "b", "z": "c", "w": "d"}, by_out, ["e", "s"])
    assert key == {"x": "e", "z": "s", "y": "e", "w": "d"}
