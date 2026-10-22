import lamac_queue
from pathlib import Path
import sieve_axes as sx
import sieve_pool


def test_program_at_follows_the_enumeration():
    listed = list(sx.programs(2)) + list(sx.programs(3))[:300]
    assert [sx.program_at(i, (2, 3)) for i in range(len(listed))] == listed


def test_automata_and_rules_count():
    assert len(sx.automata()) == 4 + 4 * 3 * 3 * 3
    assert len(sx.rules()) == 2 + 5 * 17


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
