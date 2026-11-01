"""
vm2.views: layer 1's tables (box.wheel.geometry_vm, 12|34) as VM2 views. A pointer on row 2 reading ring 3 at a
rotation writes exactly the item layer 1 says it crosses (a gap kills the path), the halves split at its cut, a run of
neighbouring marks read joined, and the fields are there for TAB.
"""

import sys
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from vm2 import asm
from vm2 import core
from vm2 import views
from box.wheel import geometry_vm

PROGRAM = """
program pointer
reg P state 68
reg T hole 896
reg S hole 2
reg V hole 9
reg q aux
letter:
  ADD q, S, P, #2, 0
  READ V, T, q
  ADD P, P, ONE, #1, 68
"""


@pytest.fixture(scope="module")
def built():
    tables = geometry_vm.build_tables("12|34")
    world, tabs = views.geometry_world(tables)
    return tables, world, tabs, core.Machine(asm.compile_program(asm.parse(PROGRAM)), world)


@pytest.mark.parametrize("rotation, side", [(0, 0), (0, 1), (17, 0), (400, 1)])
def test_pointer_reads_what_layer_1_crosses(built, rotation, side):
    tables, world, _, machine = built
    ids = world.ids()
    signs = [tuple(s[0] for s in it["signs"]) for it in tables.meta["rings"]["3"]["items"]]
    for piece in views.PIECES:
        t = machine.tables[machine.table("letter", [rotation, side, ids[f"r3.{piece}"]])]
        for place in range(68):
            found = tables.lookup(3, (rotation,), place, side)
            e = t[place * 17]
            whole = signs[found["item"]] if found["item"] >= 0 else ()
            want = whole if piece == "whole" else whole[: found["cut"]] if piece == "before" else whole[found["cut"] :]
            if not want:
                assert e["next"] == core.DEAD
                continue
            assert e["next"] == (place + 1) % 68
            assert e["cell"] == rotation * 136 + 2 * place + side
            assert world.piece(int(world.pick_core[world.view_cell_off[e["view"]] + e["cell"]])) == want


def test_fields_are_tables(built):
    tables, _, tabs, _ = built
    assert (tabs["ITEM3"] == tables.arrays["ring3_item"].reshape(-1)).all()
    assert (tabs["CUT4"].reshape(tables.arrays["ring4_cut"].shape)[5] == tables.arrays["ring4_cut"][5]).all()
    assert (tabs["RUNCUT4"] == tables.arrays["ring4_run_cut"].reshape(-1)).all()
    assert "ITEM1" in tabs and np.all(tabs["ITEM1"].reshape(1, 68, 2) == tables.arrays["ring1_item"])


def test_program_0_on_the_drawn_wheel(built):
    """The brief's example: d in quarter 1 (r2:2) -> d in quarter 2 (r2:19) -> thread: r1 sh, r3 dkedar, r4 x."""
    _, world, _, _ = built
    program = asm.parse(
        (Path(__file__).resolve().parents[2] / "scripts" / "vm2" / "examples" / "program0.vm2").read_text()
    )
    machine = core.Machine(asm.compile_program(program), world)
    ids = world.ids()
    got = {}
    for ring in (1, 3, 4):
        table = machine.tables[machine.table("letter", [0, ids[f"r{ring}.whole"], 0, 0])]
        e = table[0 * 17 + 2]
        assert e["next"] == 1
        got[ring] = "".join(world.piece(int(world.pick_core[world.view_cell_off[e["view"]] + e["cell"]])))
    assert got == {1: "sh", 3: "dkedar", 4: "x"}


def test_joined_view_reads_the_run(built):
    """At the drawing, place 19, the thread is on ring 4's item x inside the run efsylkxlr (cut after 7 signs)."""
    tables, world, _, machine = built
    ids = world.ids()
    found = tables.lookup(4, (0,), 19, 0)
    run = "".join(s[0] for s in tables.meta["rings"]["4"]["runs"][found["run"]]["signs"])
    assert run == "efsylkxlr"
    for piece, want in (("whole", run), ("before", run[: found["run_cut"]]), ("after", run[found["run_cut"] :])):
        e = machine.tables[machine.table("letter", [0, 0, ids[f"r4.{piece}.joined"]])][19 * 17]
        assert "".join(world.piece(int(world.pick_core[world.view_cell_off[e["view"]] + e["cell"]]))) == want
    e = machine.tables[machine.table("letter", [0, 0, ids["r4.whole"]])][19 * 17]
    assert "".join(world.piece(int(world.pick_core[world.view_cell_off[e["view"]] + e["cell"]]))) == "x"
