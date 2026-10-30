import json
import argparse
import dataclasses
from pathlib import Path

import lamac_queue
import sieve_pool
import sieve_axes as sx

DATA = Path(sieve_pool.__file__).parent.parent / "data"
KEPT = ["M1", "M2", "M4"]
# program 0 = in1item (43 cells), program 16 = in1sign (12 cells)
BIG, SMALL = 0, 16


def jobs(monkeypatch, **kw) -> list[str]:
    monkeypatch.setattr(sieve_pool, "L2XD_SHARDS", {"cut": 10, "complement": 10})
    monkeypatch.setattr(sieve_pool, "blind_classes", lambda *_: [(BIG, 2, True), (SMALL, 2, True), (BIG, 5, False)])
    monkeypatch.setattr(sieve_pool, "PER_JOB_M3", {k: (4, 4) for k in sieve_pool.PER_JOB_M3})
    monkeypatch.setattr(sieve_pool, "l2xd_cost", lambda *a: None)
    return sieve_pool.l2xd_jobs("cut", [], **kw)


def units_of(lines: list[str]) -> set[int]:
    return {int(u.split(".")[0]) for x in lines if "--units" in x for u in x.split("--units ")[1].split()[0].split(",")}


def test_measure_3_jobs_name_the_measure_and_the_lines_of_measure_2_stay(monkeypatch):
    monkeypatch.chdir(DATA)
    two = jobs(monkeypatch)
    assert all(x.startswith("sieve_pool: run --space l2xd --readback cut ") and "--measure" not in x for x in two)
    for alphabet, key, family in (("fold", "drawn", "sieve_pool_l2xd3_cut_"), ("fold", "designed", "sieve_pool_l2xd3des_cut_"), ("merge", "designed", "sieve_pool_l2xd3mergedes_cut_")):
        lines = jobs(monkeypatch, alphabet=alphabet, measure=3, key=key)
        names = [lamac_queue.job_name(x.split()) for x in lines]
        assert len(set(names)) == len(names) and all(n.startswith(family) for n in names)
        assert all(x.startswith("sieve_pool: run --space l2xd --measure 3 --readback cut") for x in lines)
        assert all(("--key designed" in x) == (key == "designed") for x in lines)
        assert units_of(lines) == {"fold": {BIG, SMALL} if key == "drawn" else {BIG}, "merge": {SMALL}}[alphabet]
        assert any(f"{BIG}.5.0.181" in x for x in lines) == ((alphabet, key) == ("fold", "drawn"))
        parsed = sieve_pool_args(lines[0])
        assert parsed.measure == 3 and parsed.key == key and parsed.alphabet == alphabet


def sieve_pool_args(line: str) -> argparse.Namespace:
    import sys

    argv = sys.argv
    words = line.split()[1:]
    captured = {}
    try:
        sys.argv = ["sieve_pool.py", *words]
        real = sieve_pool.run_l2xd
        sieve_pool.run_l2xd = lambda a: captured.update(vars(a))
        sieve_pool.main()
    finally:
        sieve_pool.run_l2xd = real
        sys.argv = argv
    return argparse.Namespace(**captured)


def test_a_record_of_measure_3_keeps_lmcer_per_key(monkeypatch):
    monkeypatch.chdir(DATA)
    calls = []

    def fake_readback(device, core, seed, measure=2):
        calls.append(measure)
        return {"amb2": 0.4, "lmcer": 0.1234567, "lmk": [0.3, 0.1234567, 0.2], "lost": 0.0, "letters": 10, "passed": False}

    monkeypatch.setattr(sieve_pool.sx, "judge_readback", fake_readback)
    monkeypatch.setattr(sieve_pool, "floor1_of", lambda core: [])
    space = sieve_pool.Space("l2xd")
    core = dataclasses.replace(space.core_at(space.index_of(BIG, 0, 0)), key="designed")
    rec = sieve_pool.evaluate(7, core, KEPT, readback="cut", measure=3)
    assert calls == [3] and rec["mv"] == 3 and rec["ky"] == "designed" and rec["lm"] == 0.1235 and rec["lmk"] == [0.3, 0.1235, 0.2] and rec["rb"] == 0.4 and not rec["rbp"]
    two = sieve_pool.evaluate(7, dataclasses.replace(core, key="drawn"), KEPT, readback="cut")
    assert calls[-1] == 2 and two["mv"] == 2 and "lm" not in two and "ky" not in two


def test_records_of_another_key_or_measure_never_merge_and_the_threshold_moves(tmp_path, capsys):
    base = {"f1": [], "rb": 0.5, "hands": {h: {"p": True, "t": 1} for h in sx.HANDS}}
    space = sieve_pool.Space("l2xd")
    core = space.core_at(space.index_of(BIG, 0, 0))
    recs = [
        {**base, "i": 1, "core": str(core), "mv": 2, "rbp": False},
        {**base, "i": 1, "core": str(core), "mv": 3, "lm": 0.08, "lmk": [0.08, 0.3, 0.4], "rbp": True},
        {**base, "i": 1, "core": str(dataclasses.replace(core, key="designed")), "mv": 3, "ky": "designed", "lm": 0.02, "rbp": True},
    ]
    path = tmp_path / "parts.txt"
    path.write_text("".join("RESULT " + json.dumps(r) + "\n" for r in recs))
    assert [r["mv"] for r in sieve_pool.load_records([str(path)])] == [2]
    three = sieve_pool.load_records([str(path)], measure=3)
    assert [r["lm"] for r in three] == [0.08]
    assert [r["lm"] for r in sieve_pool.load_records([str(path)], measure=3, key="designed")] == [0.02]
    sieve_pool.lm_rejudge(three, 0.05)
    assert not three[0]["rbp"] and "re-judged at lmcer <= 0.05" in capsys.readouterr().out


def test_a_checkpoint_of_measure_2_resumes_after_the_deploy_and_measure_3_starts_afresh(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    ran = []

    def fake_evaluate(index, core, kept, readback="mark", seed_index=None, memo=None, measure=None):
        ran.append(measure)
        return {"i": index, "core": str(core), "f1": ["x"], "sec": 0.0, "rb_sec": 0.0}

    monkeypatch.setattr(sieve_pool, "evaluate", fake_evaluate)
    monkeypatch.setattr(sieve_pool, "report", lambda records: None)
    monkeypatch.setattr(sieve_pool, "blind", lambda core: True)
    monkeypatch.setattr(sieve_pool, "twin_index", lambda space, index: None)
    cp = tmp_path / "checkpoints" / "sieve_pool_l2xd2_cut_c0_2_0.json"
    cp.parent.mkdir()
    old = {"space": "l2xd", "units": "0.2.0.3", "kept": KEPT, "mark_only": {}, "readback": "cut", "measure": 2, "records": [{"cls": [0, 2], "a": 0, "si": 2, "v": [{"f1": ["x"]}], "m": [0, 0, 0], "sec": 0.0, "rb_sec": 0.0}], "finished": True}
    cp.write_text(json.dumps(old))
    args = argparse.Namespace(kept=",".join(KEPT), space="l2xd", units="0.2.0.3", l2x_shards=None, shards=36040, job=None, checkpoint=cp, readback="cut", alphabet="fold")
    sieve_pool.run_l2xd(args)
    assert ran == [] and json.loads(cp.read_text())["records"] == old["records"]
    sieve_pool.run_l2xd(argparse.Namespace(**vars(args), measure=3, key="designed"))
    state = json.loads(cp.read_text())
    assert ran == [3, 3, 3] and state["measure"] == 3 and state["key"] == "designed" and state["records"][0]["ky"] == "designed"
    assert all("key designed" in r["core"] for r in sieve_pool.expand(state["records"][0]))


def test_each_measure_reads_its_own_check(monkeypatch):
    files = {"sieve_pool_check": {"measure": 2, "kept": ["M1"], "passed": True}, "sieve_pool_check_m3": {"measure": 3, "kept": ["M1", "M2"], "passed": True}}
    monkeypatch.setattr(sieve_pool.sieve_data, "load", lambda name: files[name])
    assert sieve_pool.kept_conditions(for_run=True) == ["M1"]
    assert sieve_pool.kept_conditions(for_run=True, measure=3) == ["M1", "M2"]
    files["sieve_pool_check_m3"]["passed"] = False
    try:
        sieve_pool.kept_conditions(for_run=True, measure=3)
    except SystemExit as e:
        assert "sieve_pool_check_m3" in str(e)
    else:
        raise AssertionError("a failed check of measure 3 let the run go")


def test_the_check_of_measure_3_covers_every_axis_value_of_every_plant(monkeypatch):
    monkeypatch.chdir(DATA)
    variants = sieve_pool.check_variants()
    seen = {(c.alphabet, c.key) for _, c in variants}
    assert seen == {(a, k) for a in sx.sg.ALPHABET_MODES for k in sx.KEY_MODES}
    assert {i for i, c in variants if (c.alphabet, c.key) == ("fold", "drawn")} == set(range(len(sieve_pool.plants())))
    for i, c in variants:
        assert sieve_pool.axes_apply(c.program, c.alphabet, c.key)
    lines = sieve_pool.check_jobs_m3(8, 20)
    assert len(lines) == -(-len(variants) // 8) and lines[-1].endswith(f":{len(variants)}")


def test_the_check_of_measure_3_drops_a_condition_as_the_check_of_measure_2_does(capsys):
    codes = ["M1", "M2", "M4"]
    per = sieve_pool.CHECK_LANGUAGES * len(sx.f_grid(3))
    every = 0b111
    each_alone_never_jointly = ([0b011, 0b101] + [0] * (per - 2)) * 2 + [every] * per * 18
    recs = {0: {"masks": [every] * per * 20, "draws": 20, "nan": []}, 1: {"masks": each_alone_never_jointly, "draws": 20, "nan": []}}
    assert sieve_pool.kept_m3(recs, [0, 1], codes, codes) == ["M1", "M4"]
    out = capsys.readouterr().out
    assert "DROP" not in out and "dropped M2; joint min now 100%" in out
