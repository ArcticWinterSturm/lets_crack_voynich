"""
The sieve with state (scripts/sito_stateful.py): the queue names and maps it, the units and the rewrites do what
the docstring says, a tiny shard writes a finished checkpoint, and the planted stateful cipher is found among
programs and rules on a text it has not seen (a smaller control than the queue's: 10 programs, 6 rules).
"""

import json
import shlex
import random
import argparse
from collections import Counter

import pytest

import lamac
import sito_check
import lamac_queue as queue
import sito_stateful as st
import f66r_stateful_wheel as sw


def test_job_line_names_and_maps():
    assert queue.SCRIPTS["sito_stateful:"] == "sito_stateful.py"
    assert queue.job_name(shlex.split("sito_stateful: --shard 7 --shards 600 --lang ofr")) == "sitostav_7of600_ofr"
    assert queue.job_name(shlex.split("sito_stateful: --control --lang ofr")) == "sitostav_control_ofr"
    assert queue.job_name(["sito_stateful:"]) == f"sitostav_0of{st.SHARDS}_ofr"


def test_sample_is_the_sito_check_sample_plus_the_plant():
    if not sito_check.LIST.exists():
        pytest.skip(f"no list of programs at {sito_check.LIST}")
    mine = [str(p) for p in st.read_sample()]
    assert mine == [str(p) for p in sito_check.random_programs(st.PROGRAMS, 0)] + [st.PLANT_PROGRAM]


def test_units():
    assert st.syllables("empereres") == ["em", "pe", "re", "res"]
    assert st.syllables("andrenoples") == ["an", "dre", "nop", "les"]
    assert st.syllables("plot") == ["plot"]
    plain = ["andrenoples", "quant", "empereres"] * 2000
    assert len(st.plain_units(plain, "word", random.Random(1))) == st.WORDS
    chunks = st.plain_units(plain, "chunk", random.Random(1))
    assert len(chunks) == st.WORDS and {len(c) for c in chunks[:-1]} == {2, 3}
    assert "".join(chunks) == "".join(plain)[: len("".join(chunks))]


def test_rewrites_change_the_last_glyph_by_the_next_start_or_by_the_end():
    text = [[[("k", "o"), ("o", "k", "y"), ("d", "a")]]]
    by_next = st.apply_rules(text, [(None, "o", "r")])
    assert by_next == [[[("k", "r"), ("o", "k", "y"), ("d", "a")]]]
    by_end = st.apply_rules(text, [("y", None, "s"), ("a", st.LINE_END, "n")])
    assert by_end == [[[("k", "o"), ("o", "k", "s"), ("d", "n")]]]


def test_free_table_moves_the_seams_towards_the_target():
    target = Counter({("y", "o"): 50, ("n", st.LINE_END): 50})
    text = [[[("k", "e"), ("o", "k", "e")] for _ in range(20)]]
    rules = st.learn_free_table(text, target)
    assert 0 < len(rules) <= st.FREE_RULES
    before = st.distance(st.seam_joint(text), 40, {k: v / 100 for k, v in target.items()})
    after = st.distance(st.seam_joint(st.apply_rules(text, rules)), 40, {k: v / 100 for k, v in target.items()})
    assert after < before


@pytest.fixture(scope="module")
def shared():
    st.setup(argparse.Namespace(lang="ofr", measure="sieve", fixed_start=False))
    return st.SHARED


@pytest.mark.integration
def test_the_state_moves_the_turn_and_static_does_not(shared):
    wheel, prog = shared["wheel"], st.sito.parse_program(st.PLANT_PROGRAM)
    units = shared["units"]["word"]
    key = st.keys_for(wheel, prog, units, random.Random(1), st.pieces_of(wheel, prog))[-1]
    rules = {r.name: r for r in sw.rules_for("words")}
    static = st.encipher(wheel, prog, rules["static"], units, key, random.Random(5))
    again = st.encipher(wheel, prog, rules["static"], units, key, random.Random(5))
    turning = st.encipher(wheel, prog, rules[st.PLANT_RULE], units, key, random.Random(5))
    assert static == again
    assert static != turning
    assert min(sum(len(line) for p in text for line in p) for text in (static, turning)) >= 0.9 * st.WORDS


@pytest.mark.integration
def test_tiny_shard_writes_a_finished_checkpoint(shared, tmp_path, monkeypatch):
    monkeypatch.setattr(lamac, "_REMOTE", None)
    path = tmp_path / "sitostav_0of90000_ofr.json"
    args = argparse.Namespace(shard=0, shards=90000, workers=1, checkpoint=path, status_dir=tmp_path / "status", lang="ofr", measure="sieve")
    st.run_shard(args)
    saved = json.loads(path.read_text())
    assert saved["finished"] and len(saved["records"]) == 1
    record = saved["records"][0]
    assert record["config"] == f"{shared['programs'][0]} | static | word"
    assert "out" in record or set(record["variants"]) == set(st.REWRITES)
    assert (tmp_path / "status" / "sitostav_0of90000_ofr.txt").exists()


def control(tmp_path, program: str, rule: str) -> dict:
    """A smaller control than the queue's: static, the plant rule and 4 other rules for the plant program; 10 programs."""
    path = tmp_path / f"control_{rule}.json"
    args = argparse.Namespace(control_rules=4, control_programs=10, workers=3, checkpoint=path, status_dir=tmp_path, lang="ofr", plant_program=program, plant_rule=rule, measure="sieve")
    st.run_control(args)
    return json.loads(path.read_text())["records"][0]


@pytest.mark.integration
def test_the_harness_finds_a_planted_stateless_cipher(shared, tmp_path, monkeypatch):
    monkeypatch.setattr(lamac, "_REMOTE", None)
    result = control(tmp_path, "k2 below proj_below", "static")
    assert result["verdict"]["rank"] == 1
    assert result["verdict"]["lead"] >= st.MARGIN
    assert result["verdict"]["plant"]["gain"] >= st.MARGIN
    assert len(result["manuscript"]) == len(st.UNITS)


@pytest.mark.integration
def test_a_planted_stateful_cipher_gives_its_program_but_not_its_rule(shared, tmp_path, monkeypatch):
    """
    16 Oct (data/sito_stateful_run.txt, full control): k2 below whole under char+17 is first of 117 programs
    under that rule, but 126th of 145 rules of its program, and its null (shuffled rings under the same rule)
    scores as much: the 36 measures see the program, not how the wheel turns. Asserted: the program; printed:
    the rest.
    """
    monkeypatch.setattr(lamac, "_REMOTE", None)
    result = control(tmp_path, st.PLANT_PROGRAM, st.PLANT_RULE)
    assert result["verdict"]["program_rank"][0] == 1
    assert len(result["manuscript"]) == 2 * len(st.UNITS)


def test_status_line_takes_the_float_gain_of_the_fingerprints(tmp_path, monkeypatch):
    monkeypatch.setattr(lamac, "_REMOTE", None)
    seen = []
    monkeypatch.setattr(lamac, "put_status", lambda name, text, *a, **k: seen.append(text))
    args = argparse.Namespace(checkpoint=tmp_path / "sitostav_fp1_fs_0of8_ofr.json", status_dir=tmp_path)
    records = [{"config": "k2 below whole", "variants": {"word+2": {"gain": 1.61}}}]
    st.write_status(args, 1, 2, "k2 below whole", 0.0, 1, records)
    assert "gain +1.61 in distance over the null" in seen[0]
