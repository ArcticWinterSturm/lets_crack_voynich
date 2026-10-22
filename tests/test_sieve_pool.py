import lamac_queue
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


def test_targets_travel_with_the_scripts(tmp_path, monkeypatch):
    import sieve_grammar
    import sieve_targets

    monkeypatch.chdir(tmp_path)
    assert sieve_grammar.TARGETS.parent.name == "scripts" and sieve_grammar.TARGETS == sieve_targets.OUT
    assert set(sieve_grammar.load_targets()["targets"]) >= {"M1", "M4", "M27x"}


def test_no_sieve_script_reads_a_stage_file_relative_to_the_working_directory():
    import re
    import sieve_grammar
    from pathlib import Path

    for name in ("sieve_grammar.py", "sieve_readback.py", "sieve_axes.py", "sieve_pool.py"):
        text = (sieve_grammar.HERE / name).read_text()
        assert not re.search(r'Path\("sieve_[^"]*"\)\.read_text', text), name
    for name in ("sieve_check.json", "sieve_check3.json", "sieve_check3_axes.json", "sieve_pilot_survivors.txt", "sieve_seam_survivors.txt"):
        assert (sieve_grammar.HERE / name).exists(), name
