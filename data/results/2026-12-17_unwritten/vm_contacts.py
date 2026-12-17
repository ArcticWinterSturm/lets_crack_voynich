"""VM2 gives the reached cell and retained state. Read the spellings from the same I555 inventory."""

from functools import lru_cache
from pathlib import Path

import numpy as np
from bruteforcers.short_programs.wheel_rules import OPS, OP_TURN
from vm2 import asm, core, program0

FLAGS = tuple(k for name, k in program0.OP_SIGNS)
MOVES = (0, 1, -1, 17, -17, 34)
assert {m % 68 for m in MOVES} == set(OP_TURN)


@lru_cache(None)
def machine():
    n = 68 * 68
    world = core.World(
        names=["contact"],
        view_kind=np.ones(1),
        view_a=np.array([68]),
        view_b=np.array([68]),
        view_cell_off=np.array([0, n]),
        cell_col=np.arange(n),
        pick_core=np.arange(n),
        pick_glyph=np.full(n, -1),
        core_off=np.arange(n + 1),
        core_units=np.arange(n),
        units=[f"{j+1}/{p+1}" for j in range(68) for p in range(68)],
        unit_feat=np.zeros((1, n)),
    )
    program = asm.parse(Path(__file__).with_name("shared.vm2").read_text())
    program.table("MOVE", list(OP_TURN))
    return core.Machine(asm.compile_program(program), world)


@lru_cache(None)
def steps(h, move):
    m = machine()
    op = OP_TURN.index(move % 68)
    info = m.tables[m.table("letter", [h, op])].reshape(68, 17, 4).transpose(0, 2, 1).reshape(68, 68)
    end = info["next"].astype(int)
    s, p = np.ogrid[:68, :68]
    assert np.array_equal(end, (s + p - h + move) % 68)
    assert np.array_equal(info["cell"], 68 * end + p)
    inverse = np.argsort(end, axis=0)
    return end.tolist(), inverse.tolist()


if __name__ == "__main__":
    for h in (18, 31):
        for move in MOVES:
            steps(h, move)
        print("home", h + 1, "step checks", 68 * 68 * len(MOVES), "commands", OPS)
