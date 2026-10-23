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

    def fake_readback(device, core, seed):
        reads_back.setdefault(seed, seed % 2 == 0)
        return {"amb2": 0.0 if reads_back[seed] else 0.5, "passed": reads_back[seed], "lost": 0.0}

    def fake_floors(device, core, scribe, hand, kept, rng):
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
