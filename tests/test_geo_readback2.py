"""
geo_readback2: the writer and the reader agree (every piece the machine writes is a core of its cell), a batch of
keys reads as each key alone, the mechanisms of 2b (place 16, the i count), the merged geometries read alike, a
plant is found and read back, and every job line runs geo_readback2 under its own name.
"""

import json
import shlex
import pytest
import random
import lamac_queue
import numpy as np
from pathlib import Path
from box.wheel import readback
from box.plaintext import latin17
from box.score import search_result
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback as gr
from bruteforcers.geo_readback import geo_readback2 as g2


@pytest.fixture(scope="module")
def world():
    return readback.World.build()


@pytest.fixture(scope="module")
def page():
    return readback.Page.of_f66r()


def test_i_count_from_the_state():
    assert machine_spaces.i_count(("d", "aiin"), "state", 0) == ("d", "ain")
    assert machine_spaces.i_count(("d", "aiin"), "state", 4) == ("d", "aiin")
    assert machine_spaces.i_count(("aiir", "o"), "state", 2) == ("aiiir", "o")
    assert machine_spaces.i_count(("d", "aiin"), "drawn", 0) == ("d", "aiin")
    assert machine_spaces.i_count(("ar",), "state", 0) == ("ar",)


def test_the_beak_passes_place_16_once_a_quarter(world):
    wheel = machine_spaces.Wheel(world.real)
    assert (wheel.passes("quarter", 1) == 1).all()
    one = wheel.passes("one", 1)
    assert one[machine_spaces.PLACE16 - 1].sum() == machine_spaces.NPLACE and one[machine_spaces.PLACE16].sum() == 0


def test_the_beak_shape_is_not_built_where_both_beaks_turn_together():
    assert machine_spaces.degenerate(machine_spaces.Batch("letter", "beak", "whole", "none", "T2", "r3"))
    assert not machine_spaces.degenerate(machine_spaces.Batch("letter", "beak", "whole", "none", "T34", "r3"))
    assert not any(b.shape == "beak" and machine_spaces.degenerate(b) for b in machine_spaces.space_batches("2a"))


@pytest.mark.parametrize("batch", [
    machine_spaces.Batch("letter", "thread", "after", "none", "T234", "r1"),
    machine_spaces.Batch("letter", "beak", "whole", "one", "T234", "r3", r1beak=195),
    machine_spaces.Batch("verbose", "ruler", "after", "none", "T234", "alt13", r1beak=332),
    machine_spaces.Batch("verbose", "ruler", "before", "one", "T4", "alt31"),
    machine_spaces.Batch("letter", "beak", "whole", "none", "T3", "r3"),
    machine_spaces.Batch("letter", "thread", "after", "none", "T34", "r3", "e", "letter", "drawn"),
    machine_spaces.Batch("letter", "thread", "whole", "one", "T2", "r3", "bench", "ring4", "state"),
    machine_spaces.Batch("letter", "thread", "after", "none", "T34", "r3", "arrow", "ring4", "drawn"),
])
def test_every_piece_written_is_a_core_of_its_cell(world, batch):
    wheel = machine_spaces.Wheel(world.real)
    rng = random.Random(1)
    for ring in sorted({batch.ring(0), batch.ring(1)}):
        cells = wheel.cells(batch, ring, search_result.TOL)
        for _ in range(200):
            sigma, offset = rng.randrange(machine_spaces.NPOS), rng.randrange(machine_spaces.NPLACE)
            piece, arrow = wheel.written(batch, ring, sigma, offset)
            cell = sigma * machine_spaces.NPLACE + offset
            cores = {cells.cores[k] for k in cells.index[cell] if k < len(cells.cores)}
            assert piece in cores
            assert arrow == bool(cells.arrow[cell])


def test_place_16_writes_e_before_the_piece(world):
    wheel = machine_spaces.Wheel(world.real)
    plain = machine_spaces.Batch("letter", "thread", "after", "none", "T34", "r3")
    marked = machine_spaces.Batch("letter", "thread", "after", "none", "T34", "r3", "bench", "letter", "drawn")
    for sigma in range(machine_spaces.NPOS):
        offset = (machine_spaces.PLACE16 - sigma) % machine_spaces.NPLACE
        assert wheel.written(marked, 3, sigma, offset)[0] == ("e", "e") + wheel.written(plain, 3, sigma, offset)[0]
        assert wheel.written(marked, 3, sigma, (offset + 1) % machine_spaces.NPLACE)[0] == wheel.written(plain, 3, sigma, (offset + 1) % machine_spaces.NPLACE)[0]


def test_a_batch_reads_as_each_key_alone(world, page):
    reader = g2.Reader(world)
    wheel = machine_spaces.Wheel(world.real)
    batch = machine_spaces.Batch("letter", "thread", "after", "one", "T2", "alt13")
    members = [m for m in machine_spaces.space_members("2a", "T2") if m.origin in (0, 5)][:8] + [m for m in machine_spaces.space_members("2a", "T2") if m.setting == "block"][:2]
    together, read = reader.run(page, wheel, batch, members)
    alone = np.array([reader.run(page, wheel, batch, [m])[0][0] for m in members])
    assert np.allclose(together, alone, rtol=1e-4, atol=0.05)


@pytest.mark.parametrize("geometry", ["T4", "T2"])
def test_merged_geometries_read_alike(world, geometry):
    wheel = machine_spaces.Wheel(world.real)
    kept = next(b for b, also in machine_spaces.equivalents("2a").items() if geometry in also[1:] or (b.geometry == geometry and len(also) > 1))
    merged = machine_spaces.Batch(kept.unit, kept.shape, kept.piece, kept.step, next(g for g in machine_spaces.equivalents("2a")[kept] if g != kept.geometry), kept.output)
    for ring in sorted({kept.ring(0), kept.ring(1)}):
        a, b = wheel.cells(kept, ring, search_result.TOL), wheel.cells(merged, ring, search_result.TOL)
        assert a.cores == b.cores and np.array_equal(a.index, b.index)
    assert kept.sense == merged.sense


@pytest.mark.parametrize("name", ["plantA1", "plantB2"])
def test_a_plant_is_found_among_its_keys_and_read_back(world, page, name):
    space = "2a" if name.startswith("plantA") else "2b"
    machine = g2.PLANTS[space][name]
    text, truth = g2.make_text(name, space, page, world)
    reader = g2.Reader(world)
    wheel = machine_spaces.Wheel(world.real)
    members = list(machine_spaces.space_members(space, machine.batch.geometry))
    total, read = reader.run(text, wheel, machine.batch, members)
    k = members.index(machine.member)
    assert total[k] >= total.max() - 20
    assert read[k].mean() > 0.9
    assert latin17.letters_back(g2.decode(text, reader, wheel, machine), truth.plain) > 0.2


def test_every_job_line_runs_geo_readback2_under_its_own_name():
    data = Path(__file__).resolve().parent.parent / "data"
    lines = (data / "geo_readback2_controls_jobs.txt").read_text().splitlines() + (data / "geo_readback2_manuscript_jobs.txt").read_text().splitlines()
    names = []
    for line in lines:
        job = shlex.split(line)
        assert lamac_queue.SCRIPTS[job[0]] == "bruteforcers/geo_readback/geo_readback2.py"
        assert job[1] in ("run", "power", "sieve", "beside")
        names.append(lamac_queue.job_name(job))
        assert names[-1] == job[job.index("--job") + 1]
    assert len(names) == len(set(names))
    runs = sum(1 for line in lines if " run " in line)
    timm = sum(g2.parts_for(space, text) * (1 + sum(n for _, n in g2.draws_of(text))) for space in machine_spaces.SPACES for text in g2.TIMMS)
    verdict = sum(g2.parts_for(space, text) * (1 + sum(n for _, n in g2.draws_of(text))) for space in g2.VERDICT_SPACES for text in (*g2.PLANTS["2a"], "manuscript"))
    assert runs == timm + verdict
    assert all(name.startswith("geo_readback2b_") for name in names)


def test_the_job_files_of_phases_b2_and_c2_run_every_text_of_2aq_under_new_names():
    import shlex
    import lamac_queue

    data = Path(__file__).resolve().parent.parent / "data"
    b2 = (data / "geo_readback2_phaseB2_jobs.txt").read_text().splitlines()
    c2 = (data / "geo_readback2_phaseC2_jobs.txt").read_text().splitlines()
    names = [lamac_queue.job_name(shlex.split(line)) for line in b2 + c2]
    assert len(names) == len(set(names)) and all(name.startswith("geo_readback2b2_") for name in names)
    expected = {text: g2.parts_for("2aq", text) * (1 + sum(n for _, n in g2.draws_of(text))) for text in g2.texts_of("2aq")}
    assert len(b2) == sum(n for text, n in expected.items() if text != "manuscript")
    assert len(c2) == expected["manuscript"] + 1 and c2[-1].endswith("--job geo_readback2b2_beside_q")


def test_the_rerun_of_b2_and_c2_is_the_first_run_under_names_of_its_own():
    data = Path(__file__).resolve().parent.parent / "data"
    for first, rerun in (("phaseB2", "rerun_controls"), ("phaseC2", "rerun_manuscript")):
        old = (data / f"geo_readback2_{first}_jobs.txt").read_text()
        new = (data / f"geo_readback2_{rerun}_jobs.txt").read_text()
        assert new == old.replace("--job geo_readback2b2_", "--job geo_readback2c_")
        names = [lamac_queue.job_name(shlex.split(line)) for line in new.splitlines()]
        assert len(names) == len(set(names)) and all(name.startswith("geo_readback2c_") for name in names)


def test_the_exact_reading_of_beside_finds_a_machine_that_wrote_the_words(world):
    wheel = machine_spaces.Wheel(world.real)
    batch = machine_spaces.Batch("letter", "thread", "after", "one", "T34", "r3", "e", "letter", "drawn")
    member = machine_spaces.Member("line", "place", "next", 1, 0)
    base = gr.f76r3_page()
    free = g2.FreeStart(base.lines, base.line_row, base.row_sign, base.blocks)
    words = machine_spaces.write(g2.FixedPage(9, 0, 4), wheel, machine_spaces.Machine(batch, member), [(3, 7), (0, 14, 2), (11,), (5, 5)])
    page = g2.FreeStart([[frozenset({w}) for w in words]], [0], ["o"], [[0]])
    exact = g2.Reader(world, foreign=0.0)
    uniform = g2.Model(np.full(machine_spaces.NPLACE, 1 / machine_spaces.NPLACE, dtype=np.float32), np.full((machine_spaces.NPLACE, machine_spaces.NPLACE), 1 / machine_spaces.NPLACE, dtype=np.float32), ((1, 1.0),))
    found, _ = exact.run(page, wheel, batch, [member], uniform, slips=False, free=True)
    assert np.isfinite(found[0])
    other, _ = exact.run(free, wheel, batch, [member], uniform, slips=False, free=True)
    assert other.shape == (1,)


def write_record(path, registration):
    path.write_text(json.dumps({"mode": "sieve", "space": "2a", "registration": registration, "finished": True, "writers": []}))
    return path


def test_the_floor_reads_the_jobs_under_their_registration(tmp_path):
    from bruteforcers.geo_readback import geo_readback2_floor as floor

    with pytest.raises(ValueError, match="2 registrations"):
        floor.index_files([str(write_record(tmp_path / "a.json", "x")), str(write_record(tmp_path / "b.json", "y"))])
    assert "Timm at the null (margin share" not in floor.RULE.prediction and "five seeds" in floor.RULE.changes
    assert {c.name for c in floor.RULE.checks} >= {"plants above their floor + 50", "plants read back"}
    assert "the floor is per machine" in floor.RULE.changes


def write_run(path, registration, found):
    record = {"mode": "run", "space": "2aq", "text": "plantA1", "shard": 0, "shards": 4, "registration": registration, "finished": True, "searches": {}}
    path.write_text(json.dumps(record | ({} if found is None else {"sources": found})))
    return str(path)


def test_the_floor_refuses_checkpoints_of_phases_b_c_read_under_other_sources(tmp_path):
    from bruteforcers.geo_readback import geo_readback2_floor as floor
    from box import sources

    phase_a = str(write_record(tmp_path / "a.json", "x"))
    floor.index_files([phase_a, write_run(tmp_path / "b.json", "y", sources.fingerprint())])
    with pytest.raises(ValueError, match="other sources \\(none recorded\\)"):
        floor.index_files([phase_a, write_run(tmp_path / "c.json", "y", None)])
    nine = sources.fingerprint(sources.Alphabet(sh_bench=True, ch_bench=True, sh_letters=sources.alphabet.SH_BEFORE_26OCT))
    with pytest.raises(ValueError, match="sh bench s\\|r\\|d, "):
        floor.index_files([phase_a, write_run(tmp_path / "d.json", "y", nine)])
    (tmp_path / "geo_readback2c_2aq_power_00.json").write_text(json.dumps({"mode": "power", "space": "2aq", "registration": "51951d0b", "finished": True, "plants": []}))
    with pytest.raises(ValueError, match="geo_readback2c_2aq_power_00.json: a checkpoint read under other sources \\(none recorded\\)"):
        floor.index_files([phase_a, str(tmp_path / "geo_readback2c_2aq_power_00.json")])


def floor_measure_with_winner(floor, truth, winner):
    n = g2.space_size("2aq")
    real = np.zeros(n)
    real[g2.machine_index("2aq", winner)] = 500.0
    found = {"real": real, "read": np.zeros(n), "wheel": np.random.default_rng(2).normal(0, 1, (3, n))}
    return floor.measure((found, truth, 0.0, "2aq", 0.3), None)


def test_the_floor_takes_a_thread_winner_of_a_ruler_plant_but_not_a_beak_winner_of_a_thread_plant():
    import dataclasses
    from bruteforcers.geo_readback import geo_readback2_floor as floor

    names = [c.name for c in floor.RULE.checks]
    assert floor.UNIT_CHECK not in names and floor.SHAPE_CHECK.name in names and len(names) == len(g2.RULE.checks)
    assert g2.RULE.changes in floor.RULE.changes and "was unwinnable for ruler" in floor.RULE.changes
    key = "same but unit, ruler as thread"
    ruler = g2.PLANTS["2a"]["plantA2"]
    as_thread = dataclasses.replace(ruler, batch=dataclasses.replace(ruler.batch, shape="thread"))
    elsewhere = dataclasses.replace(ruler, batch=dataclasses.replace(ruler.batch, shape="thread", geometry="T34"))
    out = floor_measure_with_winner(floor, ruler, as_thread)
    assert out["same but unit"] == 0 and out[key] == 1
    assert floor_measure_with_winner(floor, ruler, elsewhere)[key] == 0
    out = floor_measure_with_winner(floor, as_thread, ruler)
    assert out["same but unit"] == 0 and out[key] == 1
    thread = g2.PLANTS["2a"]["plantA1"]
    beak = dataclasses.replace(thread, batch=dataclasses.replace(thread.batch, shape="beak"))
    out = floor_measure_with_winner(floor, thread, beak)
    assert out["same but unit"] == 0 and out[key] == 0


def test_the_floor_is_taken_off_each_machine_in_the_wheel_family_only():
    rng = np.random.default_rng(0)
    n = g2.space_layout("2b")[1][0] + g2.space_layout("2b")[1][1]
    real = np.zeros(n)
    real[3] = 500.0
    found = {"real": real, "read": np.zeros(n), "wheel": rng.normal(0, 1, (5, n)), "signs": rng.normal(0, 1, (5, n))}
    floor = np.zeros(n)
    floor[3] = 480.0
    plain = g2.measure((found, None, np.zeros(n), "2b", None), None)
    floored = g2.measure((found, None, floor, "2b", None), None)
    assert plain["G wheel"] > 490 and floored["G wheel"] < 30
    assert floored["G signs"] == plain["G signs"] and floored["G raw"] == plain["G raw"]
    assert floored["above floor"] == floored["excess"] - g2.MARGIN


def test_a_reading_needs_the_best_machine_to_explain_some_of_the_page():
    n = g2.space_layout("2b")[1][0] + g2.space_layout("2b")[1][1]
    rng = np.random.default_rng(1)
    real = np.zeros(n)
    real[5] = 900.0
    found = {"real": real, "read": np.zeros(n), "wheel": rng.normal(0, 1, (5, n))}
    assert g2.measure((found, None, 0.0, "2b", None), None)["candidate"] == 0
    found["read"][5] = 0.2
    out = g2.measure((found, None, 0.0, "2b", None), None)
    assert out["candidate"] == 1 and out["above floor"] > 0
    assert g2.RULE.holds == "candidate >= 1"


def test_parts_are_dealt_by_work_and_cover_every_batch_once():
    for space in machine_spaces.SPACES:
        n = g2.parts_for(space, "manuscript") + 2
        parts = g2.assignment(space, n)
        assert sorted(k for part in parts for k in part) == list(range(len(machine_spaces.space_batches(space))))
        loads = [sum(g2.batch_cost(space, machine_spaces.space_batches(space)[k]) for k in part) for part in parts]
        assert max(loads) < 1.1 * min(loads)
    assert "NONE" not in machine_spaces.SPACE_GEOMETRIES["2a"]


def test_ring_1_has_three_beaks_and_they_start_the_page_where_ring_1_points():
    angles = machine_spaces.r1beak_angles()
    assert [round(angles[b]) for b in machine_spaces.R1BEAKS] == [309, 333, 196]
    assert [machine_spaces.start_of(machine_spaces.Batch("letter", "thread", "after", "none", "T234", "r1", r1beak=b)) for b in machine_spaces.R1BEAKS] == [0, 5, 46]
    assert machine_spaces.start_of(machine_spaces.Batch("letter", "thread", "after", "none", "T34", "r3")) == 0
    beaks = {b.r1beak for b in machine_spaces.space_batches("2a") if b.geometry == "T234"}
    assert beaks == set(machine_spaces.R1BEAKS) and {b.r1beak for b in machine_spaces.space_batches("2a") if b.geometry != "T234"} == {308}


def test_another_beak_of_ring_1_moves_the_start_of_the_key(world, page):
    plain = machine_spaces.Batch("letter", "thread", "after", "none", "T234", "r1")
    other = machine_spaces.Batch("letter", "thread", "after", "none", "T234", "r1", r1beak=195)
    member = machine_spaces.Member("line", "place", "reset", 1, 0)
    a, b = machine_spaces.events(page, world.real, plain, member), machine_spaces.events(page, world.real, other, member)
    shown = a[0] >= 0
    assert (b[0][shown] == (a[0][shown] + 46) % machine_spaces.NPOS).all() and (b[0][~shown] == -1).all()
    wheel = machine_spaces.Wheel(world.real)
    assert wheel.written(plain, 1, 0, 3) != wheel.written(other, 1, 0, 3) or wheel.written(plain, 1, 7, 3) != wheel.written(other, 1, 7, 3)


def test_the_q_subspace_holds_the_machines_that_write_q():
    assert g2.space_size("2aq") == 307152
    assert all(machine_spaces.writes_q(b) for b in machine_spaces.space_batches("2aq")[:: 97])
    assert not any(machine_spaces.writes_q(b) for b in machine_spaces.space_batches("2b")[:: 211])
    assert (g2.base_index("2aq") < g2.space_size("2a")).all() and len(set(g2.base_index("2aq").tolist())) == g2.space_size("2aq")
    k = 1234
    assert g2.machine_at("2aq", k) == g2.machine_at("2a", int(g2.base_index("2aq")[k]))


def test_the_scribe_of_a_plant_never_makes_a_q(world):
    import random as _random

    from box import control

    spec = control.PlantSpec(phi=0.0, errors=0.5, foreign=0.5)
    rng = _random.Random(3)
    for word in [("o", "k", "e", "y"), ("q", "o", "k", "ar"), ("d", "aiin")] * 40:
        assert g2.scribe_without_q(word, world.book, spec, rng).count("q") <= word.count("q")


def test_a_plant_of_a_q_writer_reads_back_under_the_anchor(world, page):
    machine = g2.PLANTS["2a"]["plantA3"]
    text, truth = g2.make_text("plantA3", "2aq", page, world)
    assert [readback.Page.canonical(w)[0] == "q" for w in text.words] == ["q" in readback.Page.canonical(w) for w in page.words]
    reader = g2.Reader(world, anchor=True)
    wheel = machine_spaces.Wheel(world.real)
    members = list(machine_spaces.space_members("2aq", machine.batch.geometry))
    total, read = reader.run(text, wheel, machine.batch, members)
    k = members.index(machine.member)
    assert np.isfinite(total).all() and total[k] >= total.max() - 20
    assert latin17.letters_back(g2.decode(text, reader, wheel, machine), truth.plain) > 0.2
    assert 0 < machine_spaces.q_states(wheel, machine.batch).sum() < machine_spaces.NPOS


def test_the_jump_lands_where_the_line_picks_qokar_and_stays_there(world):
    wheel = machine_spaces.Wheel(world.real)
    batch = g2.PLANTS["2a"]["plantA2"].batch
    states = machine_spaces.q_states(wheel, batch)
    target = machine_spaces.jump_target(wheel, batch)
    assert states[target].all() and (target[states] == np.flatnonzero(states)).all()
    assert machine_spaces.jump_target(wheel, machine_spaces.space_batches("2a")[0]) is None or machine_spaces.writes_q(machine_spaces.space_batches("2a")[0])


def test_the_anchor_leaves_a_text_without_q_bit_for_bit(world, page):
    no_q = page.with_lines([[w for w in line if not any("q" in r for r in w)] for line in page.lines])
    wheel = machine_spaces.Wheel(world.real)
    for machine in g2.PLANTS["2a"].values():
        members = list(machine_spaces.space_members("2aq", machine.batch.geometry))[:24]
        a, _ = g2.Reader(world, anchor=True).run(no_q, wheel, machine.batch, members)
        b, _ = g2.Reader(world).run(no_q, wheel, machine.batch, members)
        assert a.tobytes() == b.tobytes()


def test_a_q_inside_a_word_is_a_jump_there_not_a_unit(world, page):
    machine = g2.PLANTS["2a"]["plantA2"]
    lines = [list(line) for line in page.lines]
    lines[0][1] = frozenset({("o", "o", "q", "e", "d")})
    lines[1][0] = frozenset({("q",)})
    odd = page.with_lines(lines)
    wheel = machine_spaces.Wheel(world.real)
    reader = g2.Reader(world, anchor=True)
    total, _ = reader.run(odd, wheel, machine.batch, [machine.member])
    assert np.isfinite(total).all()
    decoded = g2.decode(odd, reader, wheel, machine)
    assert decoded[len(page.lines[0])] in (None, ())
    stripped, jumps = machine_spaces.anchored(odd)
    assert jumps[1] and jumps[len(page.lines[0])] and stripped.words[len(page.lines[0])] == frozenset({()})
    verbose = g2.PLANTS["2a"]["plantA3"]
    assert np.isfinite(reader.run(odd, wheel, verbose.batch, [verbose.member])[0]).all()
    assert g2.decode(odd, reader, wheel, verbose)[len(page.lines[0])] in (None, ())


def test_dealt_wheels_are_the_draws_on_which_the_batch_picks_qokar(world):
    real = machine_spaces.Wheel(world.real)
    dealt = g2.DealtWheels(real)
    batch = g2.PLANTS["2a"]["plantA1"].batch
    draws = dealt.draws(batch, 4)
    assert draws == sorted(draws) and len(set(draws)) == 4
    assert all(machine_spaces.q_states(dealt.wheel(j), batch).any() for j in draws)
    skipped = [j for j in range(1, draws[-1]) if j not in draws]
    assert not any(machine_spaces.q_states(machine_spaces.Wheel(readback.null_draw("wheel", None, real.table, j)[1]), batch).any() for j in skipped)
    assert g2.DealtWheels(real).draws(batch, 2) == draws[:2]


B2C2_COMMIT = "d4cbfa0d"


@pytest.fixture(scope="module")
def b2c2(tmp_path_factory, geo_readback_before_1b, flat_modules):
    """geo_readback2 as phases B2 and C2 ran it (d4cbfa0d), imported beside the current one."""
    import sys
    import subprocess
    import importlib.util

    repo = Path(__file__).resolve().parent.parent
    source = subprocess.run(["git", "show", f"{B2C2_COMMIT}:scripts/geo_readback2.py"], cwd=repo, capture_output=True, text=True, check=True).stdout
    path = tmp_path_factory.mktemp("b2c2") / "geo_readback2_b2c2.py"
    path.write_text(source)
    spec = importlib.util.spec_from_file_location("geo_readback2_b2c2", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    with flat_modules(geo_readback=geo_readback_before_1b):
        spec.loader.exec_module(module)
    yield module
    del sys.modules[spec.name]


def test_the_machines_of_b2_and_c2_read_as_at_d4cbfa0d(world, page, b2c2):
    assert b2c2.CHANGES in g2.CHANGES and len(g2.CHANGES) > len(b2c2.CHANGES)
    old_text, _ = b2c2.make_text("plantA3", "2aq", page, world)
    new_text, _ = g2.make_text("plantA3", "2aq", page, world)
    assert old_text.words == new_text.words
    old_machine, new_machine = b2c2.PLANTS["2a"]["plantA3"], g2.PLANTS["2a"]["plantA3"]
    old_members = list(b2c2.space_members("2aq", old_machine.batch.geometry))[:4]
    new_members = list(machine_spaces.space_members("2aq", new_machine.batch.geometry))[:4]
    a = b2c2.Reader(world, anchor=True).run(new_text, b2c2.Wheel(world.real), old_machine.batch, old_members)
    b = g2.Reader(world, anchor=True).run(new_text, machine_spaces.Wheel(world.real), new_machine.batch, new_members)
    assert a[0].tobytes() == b[0].tobytes() and a[1].tobytes() == b[1].tobytes()


@pytest.mark.integration
def test_a_run_of_b2_and_c2_writes_the_checkpoint_of_d4cbfa0d_but_for_the_registration(b2c2, tmp_path, monkeypatch):
    import argparse

    records = []
    for module, name in ((b2c2, "old.json"), (g2, "new.json")):
        monkeypatch.setattr(module, "language_top", lambda *args, **kwargs: [])
        args = argparse.Namespace(space="2aq", text="plantA1", searches=["wheel:1"], shard=0, shards=1, limit=1, tol=search_result.TOL, checkpoint=str(tmp_path / name), job=None, readings="legacy")
        module.run(args)
        records.append(json.loads((tmp_path / name).read_text()))
    old, new = records
    assert old["registration"] != new["registration"] and new.pop("readings") == "legacy" and "sources" not in old
    new.pop("sources")
    for record in records:
        del record["registration"]
        for search in record["searches"].values():
            del search["seconds"]
    assert old == new


def test_the_classes_of_2aq_are_dealt_to_the_power_parts_in_turn_and_phase_a_as_it_ran():
    n = len(g2.power_classes("2aq"))
    parts = [list(g2.power_slice("2aq", shard, 7)) for shard in range(7)]
    assert sorted(c for part in parts for c in part) == list(range(n))
    assert max(map(len, parts)) - min(map(len, parts)) <= 1
    m = len(g2.power_classes("2a"))
    assert list(g2.power_slice("2a", 3, 10)) == list(range(m * 3 // 10, m * 4 // 10))


def test_the_floor_reads_the_anchored_power_as_a_phase_of_its_own(tmp_path):
    from bruteforcers.geo_readback import geo_readback2_floor as floor
    from box import sources

    def power_record(name, space, registration):
        path = tmp_path / name
        found = {"sources": sources.fingerprint()} if space in machine_spaces.SUBSPACES else {}
        path.write_text(json.dumps({"mode": "power", "space": space, "registration": registration, "finished": True, "plants": [{"class": 0, "machine": 0}]} | found))
        return str(path)

    _, power_records, _, _ = floor.index_files([power_record("a.json", "2a", "x"), power_record("b.json", "2aq", "y"), str(write_record(tmp_path / "s.json", "x"))])
    assert len(power_records["2a"]) == 1 and len(power_records["2aq"]) == 1
    shared = tmp_path / "run.json"
    shared.write_text(json.dumps({"space": "2aq", "text": "manuscript", "shard": 0, "shards": 1, "registration": "y", "sources": sources.fingerprint(), "finished": True, "searches": {"real": {}}}))
    searches, _, _, _ = floor.index_files([power_record("e.json", "2aq", "y"), str(shared)])
    assert ("2aq", "manuscript") in searches
    with pytest.raises(ValueError, match="phase A2 checkpoints of 2 registrations"):
        floor.index_files([power_record("c.json", "2aq", "y"), power_record("d.json", "2aq", "z")])
    assert "hoď tam tu sílu pod" in floor.RULE.changes and floor.POWER_CHANGES in floor.RULE.changes


def test_the_job_file_of_the_anchored_power_runs_every_class_of_2aq_under_new_names(tmp_path, monkeypatch):
    data = Path(__file__).resolve().parent.parent / "data"
    lines = (data / g2.POWER_ANCHOR_JOBS).read_text().splitlines()
    names = [lamac_queue.job_name(shlex.split(line)) for line in lines]
    assert len(lines) == g2.power_parts("2aq") and len(set(names)) == len(names)
    assert all(name == f"geo_readback2c_2aq_power_{k:02d}" for k, name in enumerate(names))
    assert all(f"--shards {len(lines)}" in line and " power --space 2aq " in line for line in lines)
    monkeypatch.chdir(tmp_path)
    g2.jobs3(None)
    assert (tmp_path / g2.POWER_ANCHOR_JOBS).read_text().splitlines() == lines


@pytest.mark.integration
def test_a_power_plant_of_2aq_is_written_and_read_under_the_anchor(tmp_path):
    import argparse

    args = argparse.Namespace(space="2aq", shard=1, shards=g2.power_parts("2aq"), limit=1, tol=search_result.TOL, checkpoint=str(tmp_path / "p.json"), job=None, readings="legacy")
    g2.power(args)
    record = json.loads((tmp_path / "p.json").read_text())
    plant = record["plants"][0]
    assert record["finished"] and plant["class"] == 1 and len(plant["draws"]) == 10
    batch = g2.machine_at("2aq", plant["machine"]).batch
    assert g2.power_class(batch) == g2.power_classes("2aq")[1] and plant["excess"] > 0 and plant["read back"] > 0.1
