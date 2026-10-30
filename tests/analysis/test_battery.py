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
