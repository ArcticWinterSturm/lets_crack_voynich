import types

import pytest

from box import result
from analysis import run_all

PILOT = {
    "seam_table_canon",
    "q_origin",
    "wheel_coverage_bound",
    "wheel_atlas_page_turn",
    "seam_without_state",
    "qo_after_y_pages",
    "word_start_beaks",
    "bench_neighbours",
    "minim_agreement",
    "i_state_mark",
}


def test_the_battery_finds_every_analysis_with_run_and_a_cost():
    found = {module.__name__.rsplit(".", 1)[1]: module for module in run_all.analyses(None, fast=False)}
    assert PILOT <= set(found)
    assert all(module.COST in result.COSTS and callable(module.run) for module in found.values())


def test_fast_leaves_the_heavy_out():
    fast = {module.__name__.rsplit(".", 1)[1] for module in run_all.analyses(None, fast=True)}
    assert "word_start_beaks" not in fast and "seam_table_canon" in fast


def test_merged_keeps_the_earlier_and_replaces_the_fresh():
    def made(name: str, value: float) -> result.Result:
        return result.Result(name, name, "?", "", (result.Number("x", value),), "", result.Check(None, ""), "popis")

    kept = run_all.merged([made("a", 1), made("b", 1)], [made("b", 2), made("c", 2)])
    assert [(r.name, r.numbers[0].value) for r in kept] == [("a", 1), ("b", 2), ("c", 2)]


def test_an_analysis_blind_to_the_alphabet_is_left_out_under_another_profile():
    blind = types.ModuleType("analysis.x.blind")
    blind.ALPHABET_AWARE = False
    aware = types.ModuleType("analysis.x.aware")
    assert run_all.left_out([blind, aware], "canon") == []
    assert run_all.left_out([blind, aware], "rs_hook") == [blind]


def test_alphabet_aware_must_be_a_bool():
    odd = types.ModuleType("analysis.x.odd")
    odd.ALPHABET_AWARE = "no"
    with pytest.raises(ValueError):
        result.alphabet_aware(odd)


def test_the_pilot_analyses_that_read_eva_say_so():
    found = {run_all.name_of(module): module for module in run_all.analyses(None, fast=False)}
    assert not result.alphabet_aware(found["bench_neighbours"]) and not result.alphabet_aware(found["minim_agreement"])
    assert result.alphabet_aware(found["seam_table_canon"])
