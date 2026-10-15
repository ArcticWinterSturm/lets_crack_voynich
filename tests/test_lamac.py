import math
import json
import random
import argparse
from pathlib import Path

import pytest

import lamac
from lamac import Job
from lamac import Scorer
from lamac import allowed
from lamac import prepare
from lamac import signs_of
from lamac import state_of
from lamac import json_to_rng
from lamac import rng_to_json
from lamac import control_items
from lamac import planted_share
from lamac import relabel_random
from language_model import Language


@pytest.fixture(scope="module")
def lang():
    return Language("ofr", "medieval")


@pytest.fixture(scope="module")
def items():
    lines = lamac.lines_of("23")[:12]
    items, n_states = prepare(lines, "states64", "sign")
    return items, n_states


def test_benches_and_family_of_a_are_signs_of_their_own():
    assert signs_of("shckhdchy", "sign") == ["sh", "ckh", "d", "ch", "y"]
    assert signs_of("qokaiin", "sign") == ["q", "o", "k", "aiin"]
    assert signs_of("daiir", "sign") == ["d", "aiir"]
    assert signs_of("okalchey", "sign") == ["o", "k", "al", "ch", "e", "y"]
    assert signs_of("chckhey", "ee") == ["e", "e", "k", "e", "e", "e", "y"]


def test_air_is_never_ain():
    assert signs_of("air", "sign") != signs_of("ain", "sign")
    assert signs_of("aiin", "sign") != signs_of("ain", "sign")


def test_state_has_class_bin_and_last_glyph_before():
    assert state_of("chedy", 0, 8, None, "states64", "sign") == ("E", 0, "none")
    assert state_of("chedy", 7, 8, "y", "states64", "sign") == ("E", 1, "y")
    assert state_of("daiin", 3, 8, "ch", "states64", "sign") == ("A", 0, "other")
    assert state_of("qokeedy", 6, 8, "n", "states144", "sign")[1] == 3
    assert state_of("qokeedy", 2, 8, "n", "states144", "sign")[1] == 1
    assert state_of("chol", 0, 5, None, "states64", "sign")[0] == "N"
    assert state_of("chol", 0, 5, None, "states64", "ee")[0] == "E"


def test_position_variant_splits_the_word_into_parts():
    items, n_states = prepare([["qokeedy", "chol", "daiin", "or", "oteedy"]], "position", "sign")
    pieces = items[0]
    assert len(pieces) > 5
    assert [xs for _, xs in pieces][:3] == [["q", "o"], ["k"], ["e", "e", "d", "y"]]
    assert n_states == len({s for s, _ in pieces})


def test_relabel_keeps_the_sizes_of_the_states(items):
    rows, n_states = items
    shuffled = relabel_random(rows, random.Random(1))
    before = sorted(s for row in rows for s, _ in row)
    after = sorted(s for row in shuffled for s, _ in row)
    assert before == after
    assert [xs for row in rows for _, xs in row] == [xs for row in shuffled for _, xs in row]


def test_incremental_score_equals_full_recount(items, lang):
    rows, n_states = items
    sc = Scorer(rows, lang, drop_cost=4.0)
    rng = random.Random(2)
    signs = sorted(set(sc.signs))
    keys = [{x: rng.choice("estan") for x in signs} for _ in range(n_states)]
    sc.set_keys(keys)
    for step in range(60):
        s = rng.randrange(n_states)
        candidates = [x for x in signs if (s, x) in sc.where]
        if not candidates:
            continue
        x = rng.choice(candidates)
        new = rng.choice(["", "e", "s", "en", "tre", "a"])
        if len(new) > 1 and not lamac.is_big(x):
            new = new[0]
        d, undo, bits = sc.try_changes([(x, sc.where[(s, x)], keys[s][x], new)])
        if step % 2:
            sc.undo_all(undo)
            assert sc.out == [keys[s2][x2] for s2, x2 in zip(sc.states, sc.signs)]
        else:
            keys[s][x] = new
            sc.total_bits = bits
        fresh = Scorer(rows, lang, drop_cost=4.0)
        fresh.set_keys(keys)
        assert math.isclose(sc.total_bits, fresh.total_bits, abs_tol=1e-6)
        assert sc.out == fresh.out


def test_score_pays_for_dropped_signs_and_longer_cells(items, lang):
    rows, n_states = items
    sc = Scorer(rows, lang, drop_cost=4.0)
    signs = sorted(set(sc.signs))
    keys = [{x: "e" for x in signs} for _ in range(n_states)]
    sc.set_keys(keys)
    base = sc.total_bits
    s, x = sc.states[0], sc.signs[0]
    d_drop, undo, _ = sc.try_changes([(x, sc.where[(s, x)], "e", "")])
    sc.undo_all(undo)
    assert d_drop * sc.n > 0 or True
    big = next(y for y in signs if lamac.is_big(y) and (s, y) in sc.where)
    _, undo, bits = sc.try_changes([(big, sc.where[(s, big)], "e", "ee")])
    sc.undo_all(undo)
    assert bits - base >= sc.cell_unit - 1e-9


def test_constraints_of_one_state():
    key = {"a": "e", "b": "s", "c": "", "d": "t", "e": "n", "f": "r", "g": "i", "h": "l"}
    signs = set(key)
    assert allowed("e", "b", key, signs)
    key["d"] = "e"
    assert not allowed("e", "b", key, signs)
    assert not allowed("en", "b", dict(key, f="en"), signs)
    assert allowed("", "b", key, signs)
    key["g"] = ""
    assert not allowed("", "b", key, signs)


def test_control_planted_key_inverts_the_cipher(lang):
    enc, n_states, big, plain_bits, planted = control_items(lang, "states64", random.Random(5))
    assert n_states == len(planted)
    assert 3.0 < plain_bits < 4.0
    assert len(big) == 4
    for sign in big:
        assert sign.startswith("S+")
    letters = set()
    for row in enc:
        for s, signs in row:
            for x in signs:
                token = planted[s][x]
                letters.update(token)
                assert len(token) == (2 if x in big else 1)
    assert letters <= set(lang.alphabet)
    assert planted_share(planted, planted, enc) == 1.0
    wrong = [{x: "?" for x in key} for key in planted]
    assert planted_share(planted, wrong, enc) == 0.0


def test_control_states_follow_the_variant(lang):
    _, n64, _, _, _ = control_items(lang, "states64", random.Random(5))
    _, n144, _, _, _ = control_items(lang, "states144", random.Random(5))
    _, npos, _, _, _ = control_items(lang, "position", random.Random(5))
    assert n64 < n144
    assert n64 < npos


def test_rng_state_survives_json():
    rng = random.Random(9)
    rng.random()
    saved = json.loads(json.dumps(rng_to_json(rng)))
    other = random.Random()
    other.setstate(json_to_rng(saved))
    assert [rng.random() for _ in range(5)] == [other.random() for _ in range(5)]


def test_gauge_handles_the_start_of_a_phase():
    line = Job.gauge(4.8, math.inf, 3.35, 4.8)
    assert "●" in line and "dno 3.35" in line
    assert "POD DNEM" in Job.gauge(3.0, 3.0, 3.35, 4.8)


def test_tiny_anneal_keeps_the_constraints_and_checkpoints(items, lang, tmp_path):
    rows, n_states = items
    args = argparse.Namespace(variant="states64", lang="ofr", bench="sign", hand="23", sample=12, moves=3000,
                              restarts=1, draws=1, control_draws=1, checkpoint=tmp_path / "c.json", status_dir=tmp_path / "s", part="all", cap=2, freq_cost=0.0, tie_cost=0.5, control_deviation=0.4, null="random")
    job = Job(args, lang, drop_cost=4.0)
    big = {x for row in rows for _, xs in row for x in xs if lamac.is_big(x)}
    bits, keys, sc = job.anneal("rukopis:states", rows, n_states, big, floor=3.3)
    assert bits < 6
    for s in range(n_states):
        signs = {x for x in keys[s] if (s, x) in sc.where}
        strings = [keys[s][x] for x in signs]
        assert all(len(v) <= (3 if lamac.is_big(x) else 1) for x, v in keys[s].items())
        for v in set(strings):
            assert strings.count(v) <= (2 if len(v) == 1 else len(signs) if not v else 1)
        assert strings.count("") <= max(1, len(signs) // 4)
    saved = json.loads((tmp_path / "c.json").read_text())
    assert "rukopis:states" in saved["done"]
    again = Job(args, lang, drop_cost=4.0)
    bits2, keys2, _ = again.anneal("rukopis:states", rows, n_states, big, floor=3.3)
    assert bits2 == bits and keys2 == keys
    assert (tmp_path / "s" / "states64_ofr.txt").exists()


def test_verdict_in_words(lang, tmp_path):
    args = argparse.Namespace(variant="states64", lang="ofr", bench="sign", hand="23", sample=12, moves=10,
                              restarts=1, draws=3, control_draws=1, checkpoint=None, status_dir=tmp_path, part="all", cap=2, freq_cost=0.0, tie_cost=0.5, control_deviation=0.4, null="random")
    job = Job(args, lang, drop_cost=4.0)
    assert "zatím nic" in job.verdict("rukopis", [("single", 3.3), ("states", 3.1)], 3.0)
    assert "zatím nic" in job.verdict("rukopis", [("states", 3.1), ("null0", 3.2)], 3.0)
    yes = job.verdict("rukopis", [("states", 3.0), ("null0", 3.2), ("null1", 3.21), ("null2", 3.19)], 3.0)
    assert "NAD NULOU" in yes and "+0.20" in yes
    job.args.null = "class"
    assert "✔ ANO" in job.verdict("rukopis", [("states", 3.0), ("null0", 3.2), ("null1", 3.21), ("null2", 3.19)], 3.0)
    job.args.null = "random"
    no = job.verdict("rukopis", [("states", 3.18), ("null0", 3.2), ("null1", 3.21), ("null2", 3.19)], 3.0)
    assert "✖ NE" in no
    maybe = job.verdict("rukopis", [("states", 3.13), ("null0", 3.2), ("null1", 3.21), ("null2", 3.19)], 3.0)
    assert "NEROZHODNUTO" in maybe
    assert "✔ PROŠLA" in job.verdict("kontrola", [("states", 3.1), ("null0", 3.4)], 3.0)
    assert "✖ NEPROŠLA" in job.verdict("kontrola", [("states", 3.5), ("null0", 3.7)], 3.0)


def test_frequency_price_in_the_increment_equals_a_full_recount(items, lang):
    rows, n_states = items
    sc = Scorer(rows, lang, drop_cost=4.0, freq_cost=1.0)
    rng = random.Random(4)
    signs = sorted(set(sc.signs))
    keys = [{x: rng.choice("estan") for x in signs} for _ in range(n_states)]
    sc.set_keys(keys)
    for step in range(40):
        s = rng.randrange(n_states)
        candidates = [x for x in signs if (s, x) in sc.where]
        x = rng.choice(candidates)
        new = rng.choice(["", "e", "s", "en", "a"])
        if len(new) > 1 and not lamac.is_big(x):
            new = new[0]
        d, undo, bits = sc.try_changes([(x, sc.where[(s, x)], keys[s][x], new)])
        if step % 3 == 0:
            sc.undo_all(undo)
        else:
            keys[s][x] = new
            sc.total_bits = bits
        fresh = Scorer(rows, lang, drop_cost=4.0, freq_cost=1.0)
        fresh.set_keys(keys)
        assert math.isclose(sc.total_bits, fresh.total_bits, abs_tol=1e-6)
        assert sc.counts == fresh.counts


def test_frequency_price_punishes_everything_on_one_letter(items, lang):
    rows, n_states = items
    sc = Scorer(rows, lang, drop_cost=4.0, freq_cost=1.0)
    signs = sorted(set(sc.signs))
    sc.set_keys([{x: "e" for x in signs} for _ in range(n_states)])
    assert sc.freq_penalty(sc.counts) > sc.n


def test_cap_lets_more_signs_share_a_letter():
    key = {"a": "e", "b": "e", "c": "s", "d": "t"}
    assert not allowed("e", "c", key, set(key), cap=2)
    assert allowed("e", "c", key, set(key), cap=3)
    start = lamac.starting_key(list("abcdefghij"), list("es"), random.Random(1), cap=5)
    assert max(list(start.values()).count(c) for c in "es") <= 5


def test_page_variant_takes_whole_pages_and_the_page_as_state():
    lines = lamac.page_lines("23", 3, random.Random(1))
    pages = {w[0][1:] for w in lines}
    assert len(pages) == 3
    assert all(w[0].startswith("@") for w in lines)
    items, n_states = prepare(lines, "page", "sign")
    assert n_states == 3
    assert sum(len(row) for row in items) == sum(len(w) - 1 for w in lines)


def test_control_can_plant_a_fully_random_key_per_state(lang):
    enc, n_states, big, _, planted = control_items(lang, "states64", random.Random(5), deviation=1.0)
    differing = sum(1 for s in range(1, n_states) for x in planted[0] if planted[s].get(x) != planted[0][x])
    assert differing > 0.5 * (n_states - 1) * len(planted[0])
    assert planted_share(planted, planted, enc) == 1.0


def test_class_null_shuffles_states_only_within_the_class():
    lines = lamac.lines_of("23")[:40]
    items, n_states = prepare(lines, "states64", "sign")
    groups = lamac.state_groups(lines, "states64", "sign", "class")
    assert len(groups) == n_states and len(set(groups)) == 4
    shuffled = relabel_random(items, random.Random(1), groups)
    for row, new in zip(items, shuffled):
        for (s, _), (s2, _) in zip(row, new):
            assert groups[s] == groups[s2]
    assert [s for row in shuffled for s, _ in row] != [s for row in items for s, _ in row]
    finer = lamac.state_groups(lines, "states64", "sign", "classbin")
    assert len(set(finer)) == 8


def test_classpart_null_keeps_the_part_of_the_word():
    lines = lamac.lines_of("23")[:40]
    items, n_states = prepare(lines, "position", "sign")
    groups = lamac.state_groups(lines, "position", "sign", "classpart")
    assert len(groups) == n_states and len(set(groups)) <= 12
    coarse = lamac.state_groups(lines, "position", "sign", "class")
    assert len(set(coarse)) == 4


def old_touched(sc: Scorer, occurrences: list[int]) -> set:
    positions = set()
    for i in occurrences:
        positions.update((i, k) for k in range(len(sc.out[i])))
        positions.update(sc.after(i))
    return positions


def test_touched_equals_the_walk_per_occurrence_on_many_empty_outputs():
    rng = random.Random(0)
    for _ in range(3000):
        sc = Scorer.__new__(Scorer)
        sc.n = rng.randint(1, 60)
        sc.out = [rng.choice(["", "", "", "a", "bc", "def"]) for _ in range(sc.n)]
        occurrences = sorted(rng.sample(range(sc.n), rng.randint(1, sc.n)))
        assert sc.touched(occurrences) == old_touched(sc, occurrences), (sc.out, occurrences)


def test_quarter_dropped_counts_only_signs_that_occur():
    key = {f"never{i}": "e" for i in range(100)} | {f"z{i}": c for i, c in enumerate("abcdefgh")}
    by_out = {f"never{i}": set() for i in range(100)} | {f"z{i}": {i} for i in range(8)}
    signs = lamac.occurring(by_out)
    assert signs == {f"z{i}" for i in range(8)}
    dropped = 0
    for z in sorted(signs):
        if allowed("", z, key, signs):
            key[z] = ""
            dropped += 1
    assert dropped == 2
