import json
import random
import argparse
from pathlib import Path

import pytest

import sieve_pool
import sieve_axes as sx
import sieve_grammar as sg

DATA = Path(sieve_pool.__file__).parent.parent / "data"


def test_measures_2_and_3_keep_their_grid_and_4_scans_the_manuscripts_regime():
    assert sx.f_grid(2) == sx.f_grid(3) == (0.14, 0.23, 0.32, 0.41, 0.5)
    assert sx.f_grid(4) == sg.F_GRID and max(sx.f_grid(4)) >= 0.82


def test_a_check_made_on_another_grid_or_with_other_gates_is_refused(monkeypatch):
    files = {
        "sieve_pool_check_m3": {"measure": 3, "kept": ["M1"], "passed": True},
        "sieve_pool_check_m4": {"measure": 4, "kept": ["M1"], "passed": True, "f_grid": list(sx.f_grid(4)), "skip": [["inside", 0.82], ["inside", 0.89]], "reading": "remotefox"},
    }
    monkeypatch.setattr(sieve_pool.sieve_data, "load", lambda name: files[name])
    assert sieve_pool.kept_conditions(for_run=True, measure=3) == ["M1"]
    assert sieve_pool.kept_conditions(for_run=True, measure=4) == ["M1"]
    files["sieve_pool_check_m4"]["f_grid"] = list(sx.f_grid(3))
    with pytest.raises(SystemExit, match="F grid"):
        sieve_pool.kept_conditions(for_run=True, measure=4)
    files["sieve_pool_check_m4"]["f_grid"] = list(sx.f_grid(4))
    files["sieve_pool_check_m4"]["skip"] = []
    with pytest.raises(SystemExit, match="left out"):
        sieve_pool.kept_conditions(for_run=True, measure=4)
    files["sieve_pool_check_m4"]["skip"] = [["inside", 0.82], ["inside", 0.89]]
    del files["sieve_pool_check_m4"]["reading"]
    with pytest.raises(SystemExit, match="read as 'zl'"):
        sieve_pool.kept_conditions(for_run=True, measure=4)
    files["sieve_pool_check_m4"]["reading"] = "remotefox"
    del files["sieve_pool_check_m4"]["f_grid"]
    with pytest.raises(SystemExit, match="F grid"):
        sieve_pool.kept_conditions(for_run=True, measure=4)


def test_the_scribes_of_measure_4_hold_every_unit_c_and_measure_3_draws_as_before():
    for seed in range(20):
        assert sorted(s.unit for s in sieve_pool.scribes_for(seed, 4, 4)) == sorted(sx.UNITS_OF_C)
        assert sieve_pool.scribes_for(seed, 4, 3) == random.Random(seed).sample(sx.SCRIBES, 4)


def test_measure_4_never_writes_inside_nulls_at_0_82_and_0_89_and_writes_the_rest():
    inside, word = sx.Scribe("letter", "inside"), sx.Scribe("letter", "word")
    assert sieve_pool.scan_fs(4, inside) == (0.14, 0.32, 0.5, 0.7)
    assert sieve_pool.scan_fs(4, word) == sx.f_grid(4)
    assert sieve_pool.scan_fs(3, inside) == sx.f_grid(3)
    assert all(1 / (1 - f) > max(sx.bands()[h]["M22"][1] for h in sx.HANDS) for null, f in sieve_pool.SKIP_CELLS[4]), "a skipped cell cannot reach the band"


def test_a_summary_refuses_a_part_of_another_grid(tmp_path, monkeypatch):
    monkeypatch.chdir(DATA)
    monkeypatch.setattr(sieve_pool, "check_variants", lambda span=False, measure=3: [])
    part = tmp_path / "part.txt"
    part.write_text("RESULT " + json.dumps({"kind": "variant", "j": 0, "i": 0, "core": "x", "mv": 4, "fg": list(sx.f_grid(3)), "packed": ""}) + "\n")
    with pytest.raises(SystemExit, match="grid"):
        sieve_pool.check_summary_m3(argparse.Namespace(files=[str(part)], span=False, measure=4, m2_parts=None))
    old = tmp_path / "old.txt"
    old.write_text("RESULT " + json.dumps({"kind": "variant", "j": 0, "i": 0, "core": "x", "packed": ""}) + "\n")
    with pytest.raises(SystemExit, match="grid"):
        sieve_pool.check_summary_m3(argparse.Namespace(files=[str(old)], span=False, measure=4, m2_parts=None))


def test_a_plant_of_measure_4_has_the_manuscripts_word_length(monkeypatch):
    monkeypatch.chdir(DATA)
    for i in (0, 1, 3):
        fit = sieve_pool.fit_plant(i, 4)
        if fit is None:
            continue
        hand = sx.HANDS[i % 3]
        centre = sieve_pool.check_text(i, 0, 0, 0, measure=4)
        assert sg.inside(centre["M22"], *sx.bands()[hand]["M22"])
        assert sieve_pool.plant_at(i, 4)[1].unit == fit["unit"]
    assert sieve_pool.fit_plant(3, 4) is None, "word unit, inside nulls and a marker: no word of the manuscript's length"
    monkeypatch.setattr(sieve_pool, "fit_plant", lambda i, measure: None if i == 3 else {"unit": "letter"})
    assert {i for i, _ in sieve_pool.check_variants(False, 4)} == set(range(len(sieve_pool.plants()))) - {3}
