import os
import sys
import json
import shlex
import random
import itertools
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
os.environ.setdefault("VOYNICH_OFFLINE", "1")

import lamac_queue as queue  # noqa: E402

LINE = "solver: --cuts 23 --bench ete --programs wheel_programs_list.jsonl --rung 3a --seed 0"


def test_job_line_names_deterministically():
    assert queue.Job(shlex.split(LINE)).name == "solver_c23_ete_v1_3a_s0"
    assert queue.job_name(shlex.split("solver: --seed 5 --rung 3b --programs wheel_programs_list_v2.jsonl --bench tee --cuts 23+34")) == "solver_c23-34_tee_v2_3b_s5"
    assert queue.job_name(shlex.split("solver: --cuts 23+12 --programs /x/wheel_programs_list.jsonl --tag again")) == "solver_c23-12_ete_v1_3a_s0_again"
    assert queue.job_name(["solver:"]) == "solver_c23_ete_v1_3a_s0"


def test_queue_maps_solver_to_the_script():
    assert queue.SCRIPTS["solver:"] == "lamac_solver.py"
    assert (ROOT / "scripts" / queue.SCRIPTS["solver:"]).exists()


@pytest.fixture(scope="module")
def programs_file(tmp_path_factory):
    """A small recipe list drawn from every program the wheel module knows, one and two branches, cat and or."""
    rng = random.Random(3)
    picked = [p for p in itertools.islice(__import__("wheel_programs").programs(), 0, None, 997)]
    rng.shuffle(picked)
    path = tmp_path_factory.mktemp("lists") / "wheel_programs_list_tiny.jsonl"
    with path.open("w") as f:
        for k, p in enumerate(picked[:300]):
            join = "or" if p.path2 is not None and k % 3 == 0 else "cat"
            f.write(json.dumps({"start": p.start, "path1": list(p.path1), "emit1": p.emit1, "path2": list(p.path2) if p.path2 is not None else None, "emit2": p.emit2, "join": join}) + "\n")
    return path


@pytest.mark.parametrize("cuts", ["23", "23+34"])
def test_pool_masks_match_the_ladders_decomposition(programs_file, cuts, monkeypatch):
    os.chdir(ROOT / "data")
    import lamac_solver as solver
    import lamac_kolo as kolo
    import wheel_programs as wp
    import reverzni_solver as rs

    rs.bench = "ete"
    wheel = wp.Wheel(kolo.load_rings())
    listing = solver.Listing.read(programs_file, 0, random.Random(0))
    lines = random.Random(1).sample(rs.manuscript_lines(), 40)
    words = sorted({w for line in lines for w in line})
    pool = solver.Pool(wheel, listing, cuts, words, lambda: None)
    guide = solver.guide_of(pool, words, 7, lambda: None)
    search = solver.TableSearch(pool, guide, lines)
    turns = rs.turns_of(cuts)
    second = solver.second_cut(cuts)
    index_of = [(d[second] if second else 0) * solver.NT + d[(2, 3)] for d in turns]
    checked = 0
    for k in random.Random(2).sample(range(listing.size), 40):
        q = int(pool.of_listed[k])
        program = listing.program(k)
        masks = rs.piece_masks(wheel, program, turns)
        longest = max((len(p) for p in masks), default=1)
        for w in words:
            ladder = rs.word_turns(w, masks, longest, (1 << len(turns)) - 1)
            want = sum(1 << index_of[i] for i in range(len(turns)) if ladder >> i & 1)
            got = solver.int_of_lanes(search.vector(q)[search.local[w]]) if q >= 0 else 0
            assert got == want, (str(program), w)
            checked += want != 0
    assert checked

    for w in words:
        sample = guide.sample[guide.index[w]]
        assert all(search.vector(int(q))[search.local[w]].any() for q in sample[:20])
        assert len(sample) == min(solver.GUIDE_SAMPLE, guide.counts[guide.index[w]])

    monkeypatch.setattr(solver, "GUIDE_RECIPES", 30)
    capped = solver.guide_of(pool, words, 7, lambda: None)
    assert capped.searched == 30 < pool.n_q
    assert len({int(q) for x in capped.sample for q in x}) <= 30
    for w in words:
        assert all(search.vector(int(q))[search.local[w]].any() for q in capped.sample[capped.index[w]])


def test_tabulated_wheel_is_wheel_branch():
    import lamac_solver as solver
    import lamac_kolo as kolo
    import wheel_programs as wp

    wheel = wp.Wheel(kolo.load_rings())
    tables = solver.WheelTables(wheel, (1, 2))
    rng = random.Random(4)
    for start, path, emit in [(2, ("below",), "whole"), (1, ("below", "below"), "proj_below"), (3, ("above", "twin"), "half1"), (4, ("above", "above"), "proj_above"), (2, ("opposite", "above"), "sign")]:
        ids = tables.branch(start, path, emit)
        for _ in range(30):
            t, o, item = rng.randrange(17), rng.randrange(17), rng.randrange(len(wheel.rings[start]))
            text = wheel.branch(start, item, path, emit, {(2, 3): t, (1, 2): o})
            got = ids[o * 17 + t, item]
            assert (tables.raw[got] if got >= 0 else None) == text


def test_tiny_run_writes_a_finished_checkpoint_and_the_plant_holds(programs_file, tmp_path):
    checkpoint = tmp_path / "solver_c23_ete_tiny_3a_s0.json"
    env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"), VOYNICH_OFFLINE="1")
    args = ["--cuts", "23", "--bench", "ete", "--programs", str(programs_file), "--rung", "3a", "--seed", "0", "--lines", "30", "--steps", "20"]
    done = subprocess.run([sys.executable, str(ROOT / "scripts" / "lamac_solver.py"), *args, "--checkpoint", str(checkpoint), "--status-dir", str(tmp_path)], cwd=ROOT / "data", env=env, capture_output=True, text=True, check=False, timeout=600)
    assert done.returncode == 0, done.stderr[-2000:]
    state = json.loads(checkpoint.read_text())
    assert state["finished"]
    assert [r["text"] for r in state["records"]] == ["manuscript", "null words", "null rings", "plant"]
    plant = state["records"][-1]
    assert plant["plant_holds"] and plant["planted_true_lines"] == plant["planted_lines"] > 0
    for r in state["records"]:
        assert {"share", "median", "table", "decision", "seconds"} <= set(r)
        assert r["list"] == "tiny" and r["steps"] == 20
    assert "DECISION 3a" in done.stdout
    status = (tmp_path / f"{checkpoint.stem}.txt").read_text()
    assert status.splitlines()[1].startswith("solver 3a · c23 ete tiny s0 · 100 %")


def test_rewrite_plant_holds_with_the_planted_rows(programs_file, tmp_path):
    checkpoint = tmp_path / "solver_c23-12_ete_tiny_3b_s1.json"
    env = dict(os.environ, PYTHONPATH=str(ROOT / "scripts"), VOYNICH_OFFLINE="1")
    args = ["--cuts", "23+12", "--programs", str(programs_file), "--rung", "3b", "--seed", "1", "--lines", "20", "--steps-3b", "10"]
    done = subprocess.run([sys.executable, str(ROOT / "scripts" / "lamac_solver.py"), *args, "--checkpoint", str(checkpoint), "--status-dir", str(tmp_path)], cwd=ROOT / "data", env=env, capture_output=True, text=True, check=False, timeout=900)
    assert done.returncode == 0, done.stderr[-2000:]
    records = json.loads(checkpoint.read_text())["records"]
    plant = records[-1]
    assert plant["plant_holds"] and plant["turns"] == 289
    assert len(plant["planted_rewrite"]) == 7


def test_overview_lists_a_solver_shard_with_its_decision():
    os.chdir(ROOT / "data")
    import lamac_prehled as prehled

    decision = {"text": "vs null words: alike, vs null rings: above -> not separated from both", "separated": False}
    saved = {"records": [{"text": "manuscript", "decision": decision}, {"text": "plant", "plant_holds": True, "decision": decision}], "finished": True, "done": {}}
    row = prehled.describe("solver_c23-34_tee_v2_3a_s3", saved, 9)
    status = "solver_c23-34_tee_v2_3a_s3 @rpi5  solver 2/4 null words  45%  3.10 tahů/s  zbývá 12 min  běží 20 min  05:20:00\nsolver 3a · c23-34 tee v2 s3 · 45 % · zbývá 12m\nco to znamená: manuscript 60.0% / 3\n"
    prehled.read_progress(row, status)
    assert prehled.is_job_name(row.name) and row.order == 2 and row.pct == 45.0 and row.left == 12.0
    assert prehled.human_name(row.name) == "reverzní solver 3a, řezy 2/3 + 3/4, lavice tee, seznam v2, seed 3"
    assert prehled.solver_lines([row], 300) == ["   reverzní solver 3a, řezy 2/3 + 3/4, lavice tee, seznam v2, seed 3: hotovo · vs null words: alike, vs null rings: above -> not separated from both; zasazená šifra drží"]
