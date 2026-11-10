"""
vm2.views: layer 1's tables (box.wheel.geometry_vm, 12|34) as VM2 views. A pointer on row 2 reading ring 3 at a
rotation writes exactly the item layer 1 says it crosses (a gap kills the path), the halves split at its cut, a run of
neighbouring marks read joined, the fields are there for TAB, and the views that say what happens to the sign under
the line read what box.wheel.cut cuts under that rule.
"""

import sys
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from vm2 import asm
from vm2 import core
from vm2 import views
from box.wheel import cut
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


RULE_PROGRAM = PROGRAM.replace("reg V hole 9", "reg V hole 30")


@pytest.fixture(scope="module")
def every_rule():
    tables = geometry_vm.build_tables("12|34")
    world, tabs = views.geometry_world(tables, pieces=views.pieces_under(cut.BOTH))
    return tables, world, tabs, core.Machine(asm.compile_program(asm.parse(RULE_PROGRAM)), world)


@pytest.mark.parametrize("under", (cut.BEFORE, cut.AFTER, cut.SKIP, cut.BOTH))
@pytest.mark.parametrize("ring", (3, 4))
def test_the_views_of_a_rule_read_what_cut_cuts_under_it(every_rule, under, ring):
    """
    Every place of the row, both sides, the drawing and two turns of the inner disc: the pieces the views of a rule
    read (the sign under the line with the piece, or without it) are the pieces of cut.split under that rule. A view
    also reads a piece that is the whole item as the piece before or after the line; cut calls that one whole.
    """
    tables, world, _, machine = every_rule
    ids = world.ids()
    row = geometry_vm.wheel_items()[geometry_vm.POINTER_RING]
    rule = cut.Rule(cut.SIGN, under)
    for rotation in (0, 17, 400):
        turn = float(tables.arrays[f"ring{ring}_turn"][rotation])
        for side in (0, 1):
            read = {piece: machine.tables[machine.table("letter", [rotation, side, ids[f"r{ring}.{piece}"]])] for piece in views.pieces_under(under)}
            for place in range(68):
                angle = (geometry_vm.point_of(row[place], 0.5) - turn + 180 * side) % 360
                (crossing,) = cut.cross(ring, angle, cut.SIGN)
                got = {kind.split(".")[0]: set() for kind in read}
                for kind, table in read.items():
                    entry = table[place * 17]
                    if entry["next"] != core.DEAD:
                        got[kind.split(".")[0]].add("".join(world.piece(int(world.pick_core[world.view_cell_off[entry["view"]] + entry["cell"]]))))
                got["before"] -= got["whole"]
                got["after"] -= got["whole"]
                expected = {"whole": set(), "before": set(), "after": set()}
                if crossing.item is not None:
                    for piece in cut.pieces(crossing, rule):
                        expected[piece.kind].add(piece.text)
                assert got == expected, f"ring {ring} rotation {rotation} side {side} place {place}"


def test_the_facts_of_the_cut_are_tables_for_a_program(every_rule):
    tables, _, tabs, _ = every_rule
    for ring in (1, 3, 4):
        assert (tabs[f"FIRST{ring}"] == tables.arrays[f"ring{ring}_first"].reshape(-1)).all()
        assert (tabs[f"LAST{ring}"] == tables.arrays[f"ring{ring}_last"].reshape(-1)).all()
        on = tabs[f"LAST{ring}"] - tabs[f"FIRST{ring}"]
        assert set(on.tolist()) == {0, 1} and ((on == 1) == (tabs[f"THROUGH{ring}"] >= 0)).all()
    assert (tabs["RUNFIRST4"] == tables.arrays["ring4_run_first"].reshape(-1)).all()


def test_nearer_is_the_cut_of_tables_built_with_it(every_rule):
    tables = every_rule[0]
    assert views.pieces_under(cut.NEARER, tables) == views.PIECES
    with pytest.raises(ValueError):
        views.pieces_under(cut.NEARER)
    with pytest.raises(ValueError):
        views.geometry_world(tables, pieces=("whole", "before.sometimes"))
