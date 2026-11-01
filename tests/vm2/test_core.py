"""
vm2.core on a toy world (one grid view, the layer-1 kind): the letter table is what the program says for every
(state, letter), a CHOOSE is a dimension of the table, the forward run writes through it, the slow loop (trace)
lands where the table does and records every instruction, the pointer's clock macro.
"""

import sys
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from vm2 import asm
from vm2 import core
from vm2 import macros

PROGRAM = """
program grid
reg P state 4
reg K hole 2
reg q aux
letter:
  ADD q, P, letter, #1, 4
  BR q == #3, bad
  READ K, P, q
  ADD P, P, ONE, #1, 4
  BR ZERO == #0, end
bad:
  FAIL
end:
word:
  CHOOSE q, 2
  PUT q
"""


@pytest.fixture(scope="module")
def world():
    n = 2 * 16
    return core.World(
        names=["a", "b"],
        view_kind=np.ones(2),
        view_a=np.full(2, 4),
        view_b=np.full(2, 4),
        view_cell_off=np.array([0, 16, 32]),
        cell_col=np.arange(n) % 16,
        pick_core=np.arange(n) % 3,
        pick_glyph=np.full(n, -1),
        core_off=np.array([0, 1, 3, 4]),
        core_units=np.array([0, 1, 2, 0]),
        units=["x", "y", "z"],
        unit_feat=np.zeros((1, 3)),
    )


@pytest.fixture(scope="module")
def machine(world):
    return core.Machine(asm.compile_program(asm.parse(PROGRAM), nl=4), world)


def test_letter_table(machine):
    t = machine.tables[machine.table("letter", [1])]
    for s in range(4):
        for letter in range(4):
            e = t[s * 4 + letter]
            q = (s + letter) % 4
            if q == 3:
                assert e["next"] == core.DEAD
                continue
            assert (e["next"], e["view"], e["cell"]) == ((s + 1) % 4, 1, s * 4 + q)
    assert machine.table("letter", [1]) == machine.table("letter", [1])
    assert machine.table("letter", [0]) != machine.table("letter", [1])


def test_choose_is_a_dimension_of_the_table(machine):
    t = machine.tables[machine.table("word", [0])].reshape(16, 2)
    assert (t["nput"] == 1).all()
    assert (t["put"][:, 0, 0] == 0).all() and (t["put"][:, 1, 0] == 1).all()
    assert (t["next"][:, 0] == np.repeat(np.arange(4), 4)).all()


def test_forward_writes_through_the_table(machine):
    text = core.Text(np.zeros(2, dtype=np.int32), np.array([True, False]), np.array([[0]]))
    written = core.forward(machine, text, [0, 1, 0], word_end=[2, 3], word_choice=[1, 0])
    # P 0 l 0 -> cell 0 (core 0: x); P 1 l 1 -> cell 6 (core 0: x); put 1 (y); P 2 l 0 -> cell 10 (core 1: y z); put 0 (x)
    assert written.words == [(0, 0, 1), (1, 2, 0)]
    assert written.taken == [2, 1]
    with pytest.raises(core.Unwritable):
        core.forward(machine, text, [3, 0], word_end=[1, 2])


def test_trace_lands_where_the_table_does(machine):
    nxt, records, _ = machine.exec_trace("letter", [1], None, 2, 1, 0)
    assert nxt == -1
    assert [int(r["pc"]) for r in records] == [0, 1, 5]
    nxt, records, got = machine.exec_trace("letter", [1], None, 2, 0, 0)
    entry = machine.tables[machine.table("letter", [1])][2 * 4 + 0]
    assert (nxt, got[0], got[1]) == (int(entry["next"]), int(entry["view"]), int(entry["cell"]))
    assert [int(r["pc"]) for r in records] == [0, 1, 2, 3, 4]


def test_tick_steps_the_pointer():
    p = asm.Program(name="clock")
    p.reg("P", "state", 68)
    p.reg("k", "aux")
    b = p["letter"]
    b.read("ZERO", "P", "P")
    macros.tick(b, 1, sense=-1)
    p["word"].mov("k", 2)
    macros.tick(p["word"], "k")
    text = p.text()
    assert "ADD P, P, ONE, #-1, 68" in text
    assert "ADD P, P, k, #1, 68" in text
    asm.compile_program(asm.parse(text))
