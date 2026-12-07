"""
anchor_run.py: the rule of the verdict and the cells.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-07_kotva/test_anchor_run.py -q
"""

from __future__ import annotations

import anchor_run
import anchor_common as anchor


def parts(c: float, e: float, line_c: float = -4.8, adjust_e: float = 0.30) -> dict[str, dict]:
    def null(c_top: float, e_top: float) -> dict:
        spread = [k / 1000 for k in range(anchor.DRAWS)]
        return {"order": [-1.0 - s for s in spread], "c": [c_top - s for s in spread], "e": [e_top - s for s in spread]}

    return {"text": {"order": -0.3, "c": c, "e": e}, "line": null(line_c, 0.30), "adjust": null(-4.8, adjust_e)}


def test_read_needs_c_and_e_above_every_draw_of_both_nulls() -> None:
    found = anchor_run.verdict_of(parts(-4.2, 0.40), "x")
    assert found["read"] and found["c_read"] and found["over_line"]
    assert found["above"]["c line"] == anchor.DRAWS


def test_one_draw_above_the_text_is_enough_to_refuse() -> None:
    found = anchor_run.verdict_of(parts(-4.2, 0.4005, adjust_e=0.401), "x")
    assert not found["read"] and found["c_read"] and found["over_line"]
    assert found["above"]["e adjust"] == anchor.DRAWS - 1
    assert not anchor_run.verdict_of(parts(-4.2, 0.40, line_c=-4.1), "x")["c_read"]


def test_no_verdict_before_both_nulls_are_in() -> None:
    only_line = {key: value for key, value in parts(-4.2, 0.40).items() if key != "adjust"}
    found = anchor_run.verdict_of(only_line, "x")
    assert "read" not in found and found["over_line"]


def test_a_given_anchor_needs_the_null_of_the_row_as_well() -> None:
    name = anchor_run.Cell("hand 2", 12, anchor.Axis("sum", "near", False, "tall"), "latin").name
    assert anchor_run.main_nulls(name) == ("line", "adjust", "r2_order")
    assert "read" not in anchor_run.verdict_of(parts(-4.2, 0.40), name)
    whole = parts(-4.2, 0.40)
    whole["r2_order"] = whole["line"]
    assert anchor_run.verdict_of(whole, name)["read"]
    lost = parts(-4.2, 0.40, line_c=-4.1)
    del lost["adjust"]
    assert anchor_run.verdict_of(lost, name)["read"] is False


def test_cells_of_the_probe() -> None:
    probe = anchor_run.plant_cells("probe")
    assert len(probe) == 23 * 2 + 8 + 6 * 5
    assert len({cell.name for cell in probe}) == len(probe)
    assert all(cell.plant and cell.language == "latin" for cell in probe)
    assert anchor_run.parts_of(probe[0], "probe") == ("text", "line")
    assert anchor_run.parts_of(probe[0], "gate") == ("text", "line", "adjust")
    assert anchor_run.parts_of(probe[-1], "gate") == ("text", "line", "adjust", "r2_order")
