import lamac_queue
from pathlib import Path
import sieve_axes as sx
import sieve_pool


def test_program_at_follows_the_enumeration():
    listed = list(sx.programs(2)) + list(sx.programs(3))[:300]
    assert [sx.program_at(i, (2, 3)) for i in range(len(listed))] == listed


def test_automata_and_rules_count():
    assert len(sx.automata()) == 4 + 4 * 3 * 3 * 3
    assert len(sx.rules(sx.sg.DRIVERS)) == 2 + 5 * 17
    assert len(sx.rules()) == 87 + 17 + 17 + 2 * 16 + 2 * 14


def test_new_drivers_round_trip_and_keep_the_old_space():
    old, new = sieve_pool.Space("l2"), sieve_pool.Space("l2x")
    assert len(old.rules) == 87 and len(new.rules) == 181 and new.size == old.size // 87 * 181
    for position in (0, 3, 777, new.size - 1):
        _, core = new.core(position)
        assert sx.parse_core(str(core)) == core
    assert sx.driver_parts("word/p7-k") == ("word", "p", 7, "-k") and sx.shifts_for(0) == ("+1", "-1")


def test_autokey_and_word_skip_turns():
    import random

    prog = sieve_pool.NEW_AXIS_PROGRAM
    device = sieve_pool.device_of(prog)
    s = sx.Setting(device, sx.Core(prog, "autokey", 3), sx.Scribe(), random.Random(1), 0, 0)
    s.start_word()
    assert s.current() == s.line_turn
    s.advance(4)
    assert s.current() == (device.cell_place[4] + 3) % 17
    s.start_word()
    assert s.current() == s.line_turn
    w = sx.Setting(device, sx.Core(prog, "letter/w1-k", 4), sx.Scribe(), random.Random(1), 0, 0)
    w.start_word()
    w.advance(0)
    w.start_word()
    assert w.current() == (w.line_turn + 4 - 4) % 17


def test_new_axis_plant_reads_back_and_its_twin_does_not():
    plant = next(core for core, _, _ in sieve_pool.plants() if core.driver == "letter/w1+1")
    device = sieve_pool.device_of(plant.program)
    assert sx.judge_readback(device, plant, 3, pages=4)["passed"]
    twin = sx.judge_readback(device, plant, 3, pages=4, twin=sx.twin_of(plant))
    assert not twin["passed"] and twin["wrong"] > 0.3


def test_quarter_graphs_as_remotefox_reads_them():
    assert sx.GRAPHS["hands"] == {0: (1, 3), 1: (3,), 2: (3,), 3: (2,)}
    assert sx.GRAPHS["views"] == {0: (1,), 1: (2,), 2: (3,), 3: (2,)}
    assert all(q not in succ for q, succ in sx.GRAPHS["inscriptions"].items())


def test_automaton_moves_on_its_trigger_only():
    core = sx.Core(sx.program_at(0, (2,)), "word", 1, "one", "views", "word", "input")
    a = sx.Automaton(core)
    a.fire(5, "char")
    assert a.quarter == 0
    a.fire(5, "word")
    a.fire(5, "word")
    a.fire(5, "word")
    a.fire(5, "word")
    assert a.quarter == 2
    a.reset("line")
    assert a.quarter == 0


def test_core_round_trips_through_its_text():
    space = sieve_pool.Space("l23")
    for position in (0, 1, 12345, space.size - 1):
        _, core = space.core(position)
        assert sx.parse_core(str(core)) == core


def test_permutation_visits_distinct_cores():
    space = sieve_pool.Space("l2")
    assert len({space.core(p)[0] for p in range(5000)}) == 5000


def test_job_line_runs_the_script_under_its_name():
    line = sieve_pool.job_lines("l2", 1000)[17].split()
    assert lamac_queue.SCRIPTS[line[0]] == "sieve_pool.py"
    assert lamac_queue.job_name(line) == "sieve_pool_l2_17of1000"


def test_sieve_data_comes_from_the_bundle_wherever_the_job_runs(tmp_path, monkeypatch):
    import sieve_data
    import sieve_grammar

    monkeypatch.chdir(tmp_path)
    assert set(sieve_grammar.load_targets()["targets"]) >= {"M1", "M4", "M27x"}
    assert sieve_grammar.kept_conditions()
    assert sieve_data.load("sieve_seam_survivors")


def test_bundle_file_from_a_try_folder(tmp_path):
    import os
    import subprocess
    import sys

    scripts = Path(__file__).resolve().parent.parent / "scripts"
    main = tmp_path / "try_x.py"
    main.write_text("import lamac\nprint(lamac.bundle_file('sieve_targets.json'))\ntry:\n    lamac.bundle_file('missing.json')\nexcept FileNotFoundError:\n    print('missing loud')\n")
    out = subprocess.run([sys.executable, str(main)], cwd=tmp_path, env={**os.environ, "PYTHONPATH": str(scripts)}, capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stderr
    assert out.stdout.splitlines() == [str(scripts / "sieve_targets.json"), "missing loud"]


def test_no_sieve_script_reads_data_by_file_location_or_working_directory():
    import re

    scripts = Path(__file__).resolve().parent.parent / "scripts"
    for path in sorted(scripts.glob("sieve_*.py")):
        text = path.read_text()
        uses = [line for line in text.splitlines() if "Path(__file__)" in line and "sys.path.insert" not in line]
        assert not uses, (path.name, uses)
        assert not re.search(r'Path\("[^"]*"\)\.read_text', text), path.name
        assert "HERE /" not in text, path.name


def test_marker_pilot_output_fits_a_try_and_round_trips():
    import dataclasses
    import pytest
    import sieve_grammar as sg

    base = sg.marker_pilot_machines()
    jobs = [(dataclasses.replace(m, marker=mk, marker_mode=mode), seed) for m, seed in base for mk, mode in sg.MARKER_COMBOS]
    jobs = [j for j in jobs if not sg.constant_marker(j[0])]
    worst = "M1 M2 M3y M4 M6 M7 M9e M9a M11 M13 M14 M14b M15 M20e M27h M27x"
    results = [{"machine": str(m), "base": str(dataclasses.replace(m, marker="none", marker_mode="state")), "marker": m.marker, "marker_mode": m.marker_mode, "floor1": [], "passed": False, "at": "italianmed F 0.5", "fails": worst.split(), "texts": 27} for m, _ in jobs[0::4]]
    line = sg.compact_marker_results(results, base)
    assert len(line) < sg.MARKER_LINE_LIMIT
    back = sg.expand_marker_results(line, base)
    assert [(r["machine"], r["fails"], r["texts"]) for r in back] == [(r["machine"], r["fails"], r["texts"]) for r in results]
    with pytest.raises(ValueError):
        sg.compact_marker_results(results * 3, base)


def test_cut_and_complement_jobs_are_named_apart():
    cut = sieve_pool.job_lines("l2", 17323, "cut")[3].split()
    compl = sieve_pool.job_lines("l2", 143912, "complement")[3].split()
    assert lamac_queue.job_name(cut) == "sieve_pool_l2_cut_3of17323" and "cut" in cut
    assert lamac_queue.job_name(compl) == "sieve_pool_l2_compl_3of143912" and "complement" in compl


def test_cut_and_complement_run_floors_2_3_on_disjoint_cores_and_merge_into_mark(monkeypatch, tmp_path):
    import json

    space = sieve_pool.Space("l2")
    reads_back = {}

    def fake_readback(device, core, seed, measure=2):
        reads_back.setdefault(seed, seed % 2 == 0)
        return {"amb2": 0.0 if reads_back[seed] else 0.5, "passed": reads_back[seed], "lost": 0.0}

    def fake_floors(device, core, scribe, hand, kept, rng, marks=(), fs=None, gates=(), band=None, ms_band=None):
        return {"passed": True, "texts": 1, "at": "latin F 0.14", "m1": True}

    monkeypatch.setattr(sieve_pool.sx, "judge_readback", fake_readback)
    monkeypatch.setattr(sieve_pool, "floors23_m1", fake_floors)
    monkeypatch.setitem(sieve_pool._FLOOR1, "x", [])
    monkeypatch.setattr(sieve_pool.sx, "floor1", lambda stat: [])
    monkeypatch.setattr(sieve_pool.sx, "static", lambda device, core: {})
    out = {}
    for mode in ("mark", "cut", "complement"):
        out[mode] = [sieve_pool.evaluate(*space.core(p), ["M4"], readback=mode) for p in range(12)]
    ran_cut = {r["i"] for r in out["cut"] if "hands" in r}
    ran_compl = {r["i"] for r in out["complement"] if "hands" in r}
    assert ran_cut and ran_compl and not ran_cut & ran_compl
    assert ran_cut | ran_compl == {r["i"] for r in out["mark"] if "hands" in r}
    path = tmp_path / "both_run.txt"
    path.write_text("\n".join("RESULT " + json.dumps(r) for r in out["complement"] + out["cut"]) + "\n")
    merged = sieve_pool.load_records([str(path)])
    assert sorted(r["i"] for r in merged) == sorted(r["i"] for r in out["mark"])
    assert all("hands" in r for r in merged)


def test_band_is_the_hull_over_both_bench_readings():
    old, both = sx.bands(("plain",)), sx.bands()
    for hand in sx.HANDS:
        for code, (lo, hi) in old[hand].items():
            nlo, nhi = both[hand][code]
            assert (lo is None) == (nlo is None) and (hi is None) == (nhi is None)
            assert lo is None or nlo <= lo
            assert hi is None or nhi >= hi


def test_check_masks_round_trip_and_two_plants_fit_a_try():
    import random

    rng = random.Random(1)
    texts = sieve_pool.DRAWS * sieve_pool.CHECK_LANGUAGES * len(sx.AXIS_F)
    lists = [[rng.getrandbits(26) for _ in range(texts)] for _ in range(3)]
    packed = sieve_pool.pack_masks(*lists)
    assert sieve_pool.unpack_masks(packed) == lists
    assert 2 * len(packed) < 36_000


class EagerLazy:
    """st.Lazy over a patched st.measures: every value at once, as a full measure draws them."""

    def __init__(self, pages, rng, only):
        self.values = sieve_pool.st.measures(pages, rng, only)

    def value(self, code):
        return self.values[code]

    def finish(self):
        pass


def fake_machine(monkeypatch, bands):
    """generate and measures without a wheel run: the values come from the scan's rng, as the real measures draw it."""
    monkeypatch.setattr(sieve_pool.sx, "generate", lambda device, core, scribe, group, f, rng, hand: ((group, f), None))
    monkeypatch.setattr(sieve_pool.st, "measures", lambda pages, rng, only: {c: rng.random() for c in sorted(only)})
    monkeypatch.setattr(sieve_pool.st, "Lazy", EagerLazy)
    monkeypatch.setattr(sieve_pool.sx, "bands", lambda readings=None: bands)
    monkeypatch.setattr(sieve_pool.sx, "floor1", lambda stat: [])
    monkeypatch.setattr(sieve_pool.sx, "static", lambda device, core: {})
    monkeypatch.setattr(sieve_pool.sx, "judge_readback", lambda device, core, seed, measure=2: {"amb2": 0.0, "passed": True, "lost": 0.0})
    monkeypatch.setattr(sieve_pool, "_FLOOR1", {})


KEPT = ["M4", "M11", "M13"]


def test_mark_only_leaves_hands_1_and_3_bit_for_bit_and_keeps_the_old_verdict_as_full(monkeypatch):
    bands = {h: {c: (0.0, 0.5) for c in KEPT + ["M1"]} for h in sx.HANDS}
    bands["2"] = {c: (0.0, 0.95) for c in KEPT + ["M1"]}
    bands["2"]["M11"] = (0.0, 0.003)
    fake_machine(monkeypatch, bands)
    space = sieve_pool.Space("l2x")
    changed = full = 0
    for p in range(30):
        monkeypatch.setattr(sieve_pool, "MARK_ONLY", {})
        before = sieve_pool.evaluate(*space.core(p), KEPT)
        monkeypatch.setattr(sieve_pool, "MARK_ONLY", {"2": ("M11",)})
        after = sieve_pool.evaluate(*space.core(p), KEPT)
        assert "mo" not in before and after["mo"] == {"2": ["M11"]}
        assert after["hands"]["1"] == before["hands"]["1"] and after["hands"]["3"] == before["hands"]["3"]
        assert after["hands"]["2"]["full"] == before["hands"]["2"]["p"] and after["hands"]["2"]["t"] == before["hands"]["2"]["t"]
        assert before["hands"]["2"]["p"] <= after["hands"]["2"]["p"]
        changed += after["hands"]["2"]["p"] != before["hands"]["2"]["p"]
        full += after["hands"]["2"]["full"]
    assert changed and 0 < full < 30


def test_hand_2_passes_where_m11_was_the_only_problem(monkeypatch):
    bands = {h: {c: (0.0, 1.0) for c in KEPT + ["M1"]} for h in sx.HANDS}
    for h in sx.HANDS:
        bands[h]["M11"] = (2.0, 3.0)
    fake_machine(monkeypatch, bands)
    core = sieve_pool.Space("l2x").core(0)
    monkeypatch.setattr(sieve_pool, "MARK_ONLY", {})
    before = sieve_pool.evaluate(*core, KEPT)
    monkeypatch.setattr(sieve_pool, "MARK_ONLY", {"2": ("M11",)})
    after = sieve_pool.evaluate(*core, KEPT)
    assert all(not before["hands"][h]["p"] and before["hands"][h]["fails"] == ["M11"] for h in sx.HANDS)
    h2 = after["hands"]["2"]
    assert h2["p"] and h2["full"] is False and h2["m1"] and h2["at"]
    value, inside, n_in, n = h2["mk"]["M11"]
    assert not inside and 0 <= value <= 1 and n_in == 0 and n == h2["t"]
    assert after["hands"]["1"] == before["hands"]["1"] and after["hands"]["3"] == before["hands"]["3"]


def test_summary_leaves_stale_hand_2_records_out_and_the_rerun_wins(tmp_path, monkeypatch):
    import json

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sx, "MEASURE", 1)
    old = {"i": 5, "core": "x", "f1": [], "rbp": True, "hands": {h: {"p": True, "t": 1} for h in sx.HANDS}}
    new = dict(old, mo={"2": ["M11"]}, hands={h: {"p": True, "t": 1, **({"full": False, "mk": {"M11": [2.5, False, 0, 1]}} if h == "2" else {})} for h in sx.HANDS})
    cut_only = {"i": 6, "core": "y", "f1": [], "rbp": False}
    assert [sieve_pool.stale(old, h) for h in sx.HANDS] == [False, True, False]
    assert sieve_pool.alive(old, "1", "plain") and not sieve_pool.alive(old, "2", "plain")
    assert sieve_pool.alive(new, "2", "plain") and not sieve_pool.alive(new, "2", "full") and sieve_pool.alive(new, "1", "full")
    path = tmp_path / "run.txt"
    path.write_text("\n".join("RESULT " + json.dumps(r) for r in (new, old, cut_only)) + "\n")
    assert sorted(json.dumps(r, sort_keys=True) for r in sieve_pool.load_records([str(path)])) == sorted(json.dumps(r, sort_keys=True) for r in (new, cut_only))
    (tmp_path / "checkpoints").mkdir()
    kept = ["M4", "M11"]
    states = {"a": [old], "b": [cut_only], "c": [new]}
    for job, recs in states.items():
        state = {"kept": kept, "records": recs, "finished": True, **({"mark_only": {"2": ["M11"]}} if job == "c" else {})}
        (tmp_path / "checkpoints" / f"sieve_pool_l2x_cut_{job}.json").write_text(json.dumps(state))
    jobs = tmp_path / "jobs.txt"
    jobs.write_text("".join(f"sieve_pool: run --space l2x --job sieve_pool_l2x_cut_{j}\n" for j in "abcd"))
    assert sieve_pool.redo_jobs(str(jobs)) == ["sieve_pool: run --space l2x --job sieve_pool_l2x_cut_a"]


def test_run_drops_a_checkpoint_made_under_another_mark_only(tmp_path, monkeypatch):
    import json
    import argparse

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sieve_pool, "evaluate", lambda index, core, kept, readback="mark", measure=2: {"i": index, "core": str(core), "f1": ["x"]})
    monkeypatch.setattr(sieve_pool, "report", lambda records: None)
    cp = tmp_path / "checkpoints" / "sieve_pool_l2x_cut_0of99999999.json"
    cp.parent.mkdir()
    cp.write_text(json.dumps({"kept": KEPT, "records": [{"i": -1}], "finished": True}))
    args = argparse.Namespace(kept=",".join(KEPT), space="l2x", shard=0, shards=99_999_999, limit=0, job=None, checkpoint=cp, readback="cut")
    sieve_pool.run(args)
    state = json.loads(cp.read_text())
    assert state["mark_only"] == {"2": ["M11"]} and state["finished"] and all(r["i"] != -1 for r in state["records"])
    sieve_pool.run(args)
    assert json.loads(cp.read_text())["records"] == state["records"]


BLIND_PROGRAM = sx.sg.Program((1, "item"), (), (1, "spoke"))
STATE_WORD = sx.Scribe("group", "inside", "update", "none", "word_first", "state")
STATE_LINE = sx.Scribe("group", "word", "update", "prefix_o_seam", "line_first", "state")


def tiny_pages(monkeypatch):
    for h in sx.HANDS:
        monkeypatch.setitem(sx._SHAPES, h, [[4, 5, 3], [5, 4]])


def test_rule_blind_class_writes_one_text_per_group_and_only_a_state_marker_tells_rules_apart(monkeypatch):
    import json
    import random
    from collections import defaultdict

    tiny_pages(monkeypatch)
    space = sieve_pool.Space("l2xd")
    device = sieve_pool.device_of(BLIND_PROGRAM)
    assert sx.rule_blind(device, sx.Core(BLIND_PROGRAM, "none", 0))
    for scribe in (sx.Scribe(), STATE_LINE, STATE_WORD):
        texts = defaultdict(set)
        for d, k in space.rules[::4]:
            core = sx.Core(BLIND_PROGRAM, d, k)
            texts[sx.text_group(core, scribe)].add(json.dumps(sx.generate(device, core, scribe, "latin", 0.3, random.Random(5), "1")[0]))
        assert all(len(t) == 1 for t in texts.values())
    word = [json.dumps(sx.generate(device, sx.Core(BLIND_PROGRAM, "word", k), STATE_WORD, "latin", 0.3, random.Random(5), "1")[0]) for k in (1, 2)]
    assert word[0] != word[1]
    seeing = sieve_pool.NEW_AXIS_PROGRAM
    sdev = sieve_pool.device_of(seeing)
    assert not sx.rule_blind(sdev, sx.Core(seeing, "word", 1, "one"))
    pair = [json.dumps(sx.generate(sdev, sx.Core(seeing, "word", k, "one"), sx.Scribe(), "latin", 0.3, random.Random(5), "1")[0]) for k in (1, 2)]
    assert pair[0] != pair[1]


def test_class_mode_is_each_members_own_evaluation_bit_for_bit_and_one_group_one_verdict(monkeypatch):
    import json
    import zlib

    tiny_pages(monkeypatch)

    def measures(pages, rng, only):
        text = json.dumps(pages)
        for _ in range(len(text) % 7):
            rng.random()
        return {c: zlib.crc32((text + c).encode()) % 1000 / 1000 for c in sorted(only)}

    monkeypatch.setattr(sieve_pool.st, "measures", measures)
    monkeypatch.setattr(sieve_pool.st, "Lazy", EagerLazy)
    monkeypatch.setattr(sieve_pool.sx, "bands", lambda readings=None: {h: {c: (0.0, 0.3) for c in KEPT + ["M1"]} for h in sx.HANDS})
    monkeypatch.setattr(sieve_pool, "floor1_of", lambda core: [])
    monkeypatch.setattr(sieve_pool.sg, "LANGUAGES", ("latin", "castilian", "enhg"))
    monkeypatch.setattr(sieve_pool.sx, "AXIS_F", (0.14, 0.41))
    monkeypatch.setitem(sieve_pool.sx.F_GRIDS, 2, (0.14, 0.41))
    monkeypatch.setattr(sieve_pool, "scribes_for", lambda seed, n=4, measure=None: [STATE_WORD, sx.Scribe(), STATE_LINE])
    space = sieve_pool.Space("l2xd")
    auto = space.autos.index(("any", "none", "word", "input"))
    prog = next(p for p in range(space.programs) if sx.program_at(p, (2,)) == BLIND_PROGRAM)
    seed_index = space.index_of(prog, 0, auto)
    rules = [space.rules.index(r) for r in (("none", 0), ("line", 3), ("word", 2), ("word", 9), ("prevfirst", 4), ("letter/w1-k", 5), ("indicator", 1), ("indicator", 6))]
    memo: dict = {}
    shared, alone = [], []
    for r in rules:
        i = space.index_of(prog, r, auto)
        shared.append(sieve_pool.evaluate(i, space.core_at(i), KEPT, readback="mark", seed_index=seed_index, memo=memo))
        alone.append(sieve_pool.evaluate(i, space.core_at(i), KEPT, readback="mark", seed_index=seed_index, memo={}))
    strip = lambda rec: {k: v for k, v in rec.items() if k not in ("sec", "rb_sec")}
    assert [strip(x) for x in shared] == [strip(x) for x in alone]
    verdict = lambda rec: {k: v for k, v in strip(rec).items() if k not in ("i", "core")}
    by_group = {}
    for rec in shared:
        by_group.setdefault(sx.text_group(sx.parse_core(rec["core"]), sx.Scribe()), []).append(verdict(rec))
    assert set(by_group) == {"fixed", "draw", "indicator"}
    assert all(rec["si"] == seed_index and rec["rs"] == "split" and "hands" in rec for rec in shared)
    assert any(r["hands"][h]["p"] for r in shared for h in sx.HANDS) and any(not r["hands"][h]["p"] for r in shared for h in sx.HANDS)


def test_class_record_expands_into_the_l2x_cores_and_merges_with_l2x(tmp_path, monkeypatch):
    import json

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sx, "MEASURE", 1)
    l2x, l2xd = sieve_pool.Space("l2x"), sieve_pool.Space("l2xd")
    prog, auto = 37, 85
    rec = {"cls": [prog, auto], "a": 19, "si": l2xd.index_of(prog, 0, auto), "v": [], "m": [], "sec": 0.0, "rb_sec": 0.0}
    members = []
    for r in range(19, 25):
        i = l2xd.index_of(prog, r, auto)
        m = {"i": i, "core": str(l2xd.core_at(i)), "f1": [], "rb": 0.05, "lost": 0.0, "rbp": True, "rb_sec": 0.5, "hands": {h: {"p": r % 2 == 0, "t": 3} for h in sx.HANDS}, "sec": 10.0}
        sieve_pool.class_add(rec, m)
        members.append(m)
    assert len(rec["v"]) == 2 and rec["m"] == [0, 1, 0, 1, 0, 1] and rec["sec"] == 60.0 and rec["rb_sec"] == 3.0
    old_i = members[0]["i"]
    old = {"i": old_i, "core": members[0]["core"], "f1": [], "rbp": False, "rb": 0.3, "rb_sec": 0.4, "sec": 0.4}
    (tmp_path / "checkpoints" / "zz").mkdir(parents=True)
    (tmp_path / "checkpoints" / "sieve_pool_l2xd_cut_c37_85_19.json").write_text(json.dumps({"records": [rec, {"i": 5, "blind": 1}]}))
    (tmp_path / "checkpoints" / "sieve_pool_l2x_cut_0of36040.json").write_text(json.dumps({"records": [old]}))
    got = {r["i"]: r for r in sieve_pool.load_records([])}
    assert sorted(got) == sorted(m["i"] for m in members) and 5 not in got
    for m in members:
        assert got[m["i"]]["core"] == str(l2x.core_at(m["i"])) == m["core"]
        assert got[m["i"]]["hands"] == m["hands"] and got[m["i"]]["sec"] == 10.0
    assert got[old_i]["rbp"] is True


def test_rule_blocks_keep_one_readback_group_and_cover_every_rule():
    blocks = sieve_pool.rule_blocks()
    assert blocks == [(0, 19), (19, 44), (44, 70), (70, 87), (87, 134), (134, 181)]
    rules = sieve_pool.Space("l2xd").rules
    for lo, hi in blocks:
        assert len({sx.text_group(sx.Core(BLIND_PROGRAM, *rules[r]), sx.Scribe()) for r in range(lo, hi)}) == 1 and hi - lo <= sieve_pool.BLOCK


def test_l2xd_jobs_leave_taken_shards_to_l2x_and_name_every_job_apart(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sx, "MEASURE", 1)
    monkeypatch.setattr(sieve_pool, "SINGLES_PER_JOB", {"cut": 3, "complement": 1})
    monkeypatch.setattr(sieve_pool, "BLOCKS_PER_JOB", {"cut": 1, "complement": 1})
    (tmp_path / "checkpoints" / "zpracovano").mkdir(parents=True)
    (tmp_path / "checkpoints" / "zpracovano" / "sieve_pool_l2x_cut_2of10.json").write_text('{"finished": true, "records": []}')
    (tmp_path / "checkpoints" / "sieve_pool_l2x_cut_3of10.json").write_text('{"finished": false, "records": []}')
    (tmp_path / "inflight.txt").write_text("sieve_pool_l2x_cut_0of10 @t14\nsieve_pool_l2x_compl_4of10\n")
    monkeypatch.setattr(sieve_pool, "L2XD_SHARDS", {"cut": 10, "complement": 10})
    monkeypatch.setattr(sieve_pool, "blind_classes", lambda *_: [(1, 2, True), (3, 4, False), (5, 6, False)])
    (tmp_path / "checkpoints" / "sieve_pool_l2x_cut_1of10.json").write_text('{"finished": true, "records": []}')
    lines = sieve_pool.l2xd_jobs("cut", [str(tmp_path / "inflight.txt")])
    names = [lamac_queue.job_name(x.split()) for x in lines]
    assert len(set(names)) == len(names) and all(n.startswith("sieve_pool_l2xd_cut_") for n in names)
    shards = [int(s) for x in lines if "--l2x-shards" in x for s in x.split("--l2x-shards ")[1].split()[0].split(",")]
    assert shards == [3, 4, 5, 6, 7, 8, 9]
    assert sum("--units 1.2." in x for x in lines) == 6 and sum("3.4.0.181,5.6.0.181" in x for x in lines) == 1


def test_run_l2xd_runs_classes_and_the_seeing_cores_and_drops_a_checkpoint_for_other_work(tmp_path, monkeypatch):
    import json
    import argparse

    monkeypatch.chdir(tmp_path)
    calls = []

    def fake_evaluate(index, core, kept, readback="mark", seed_index=None, memo=None, measure=2):
        calls.append((index, seed_index, memo is not None))
        return {"i": index, "core": str(core), "f1": [], "rb": 0.0, "rbp": True, "rb_sec": 0.1, "hands": {h: {"p": core.driver == "indicator", "t": 1} for h in sx.HANDS}, "sec": 1.0}

    monkeypatch.setattr(sieve_pool, "evaluate", fake_evaluate)
    monkeypatch.setattr(sieve_pool, "report", lambda records: None)
    monkeypatch.setattr(sieve_pool, "blind", lambda core: core.driver != "word")
    space = sieve_pool.Space("l2xd")
    cp = tmp_path / "checkpoints" / "sieve_pool_l2xd_cut_c4_4_70.json"
    cp.parent.mkdir()
    args = argparse.Namespace(kept=",".join(KEPT), space="l2xd", units="4.4.70.87,4.4.0.5", l2x_shards=None, shards=36040, job=None, checkpoint=cp, readback="cut")
    sieve_pool.run_l2xd(args)
    state = json.loads(cp.read_text())
    assert state["finished"] and [len(r["m"]) for r in state["records"]] == [17, 5] and [len(r["v"]) for r in state["records"]] == [1, 1]
    assert sieve_pool.twin_index(space, space.index_of(4, 0, 4)) is None
    assert {s for _, s, m in calls} == {space.index_of(4, 0, 4)} and all(m for _, _, m in calls)
    calls.clear()
    sieve_pool.run_l2xd(args)
    assert not calls and json.loads(cp.read_text())["records"] == state["records"]
    sieve_pool.run_l2xd(argparse.Namespace(**{**vars(args), "units": "4.4.70.72"}))
    assert [len(r["m"]) for r in json.loads(cp.read_text())["records"]] == [2]
    single = tmp_path / "checkpoints" / "sieve_pool_l2xd_cut_s5n1.json"
    calls.clear()
    sieve_pool.run_l2xd(argparse.Namespace(**{**vars(args), "units": None, "l2x_shards": "5", "checkpoint": single}))
    recs = json.loads(single.read_text())["records"]
    cores = [space.core(p) for p in space.shard(5, 36040)]
    twin = {i for i, _ in cores if sieve_pool.twin_index(space, i) is not None}
    assert [r.get("blind", 0) for r in recs] == [int(c.driver != "word" and i not in twin) for i, c in cores]
    assert [i for i, s, m in calls] == [i for i, c in cores if c.driver == "word" and i not in twin] and not any(m or s is not None for _, s, m in calls)


def test_measure_2_records_never_merge_with_measure_1_and_its_jobs_take_nothing(tmp_path, monkeypatch):
    import json

    monkeypatch.chdir(tmp_path)
    (tmp_path / "checkpoints").mkdir()
    old = {"i": 5, "core": "x", "f1": [], "rbp": True, "hands": {h: {"p": True, "t": 1} for h in sx.HANDS}}
    new = dict(old, i=6, mv=2)
    (tmp_path / "checkpoints" / "sieve_pool_l2x_cut_1of10.json").write_text(json.dumps({"finished": True, "records": [old, new]}))
    assert [r["i"] for r in sieve_pool.load_records([])] == [6]
    assert [r["i"] for r in sieve_pool.load_records([], measure=1)] == [5]
    monkeypatch.setattr(sieve_pool, "L2XD_SHARDS", {"cut": 10, "complement": 10})
    monkeypatch.setattr(sieve_pool, "SINGLES_PER_JOB", {"cut": 4, "complement": 1})
    monkeypatch.setattr(sieve_pool, "BLOCKS_PER_JOB", {"cut": 4, "complement": 1})
    monkeypatch.setattr(sieve_pool, "blind_classes", lambda *_: [(1, 2, True), (3, 4, False)])
    lines = sieve_pool.l2xd_jobs("cut", [])
    names = [lamac_queue.job_name(x.split()) for x in lines]
    assert len(set(names)) == len(names) and all(n.startswith("sieve_pool_l2xd2_cut_") for n in names)
    shards = sorted(int(s) for x in lines if "--l2x-shards" in x for s in x.split("--l2x-shards ")[1].split()[0].split(","))
    assert shards == list(range(10))
    units = [u for x in lines if "--units 1.2." in x for u in x.split("--units ")[1].split()[0].split(",")]
    assert sorted(units) == sorted(f"1.2.{lo}.{hi}" for lo, hi in sieve_pool.rule_blocks()) and sum("--units 1.2." in x for x in lines) == 2
