"""
The profile legacy against the first wheel machine on a few programs (the gate's floors on a cheap language, the
same comparisons as vm2/gate.py): wave 1 members of one batch and programs of the bounded space with a dynamic ring,
the graph, quarters, an e marker, align, 1|2|3|4; the tables, the forward run and the reading back the same.
"""

import sys
import tempfile
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import wheel_vm as vm
from vm2 import gate
from vm2 import legacy
from vm2 import macros
from box.wheel import readback
from box.plaintext import latin17

pytestmark = pytest.mark.timeout(240)

PICKS = (
    {
        "discs": "12|34",
        "quarters": "none",
        "output": "ring1",
        "count": "i ring",
        "step": "+1 letter",
        "counter": "same",
    },
    {
        "discs": "1|2|34",
        "quarters": "none",
        "output": "ring1",
        "count": "e turn",
        "step": "align word",
        "counter": "opposite",
    },
    {
        "discs": "12|34",
        "quarters": "per letter",
        "output": "ring1",
        "count": "i state",
        "step": "-17 word",
        "counter": "same",
    },
    {
        "discs": "1|2|3|4",
        "quarters": "none",
        "output": "graph",
        "count": "e state",
        "step": "align letter",
        "counter": "glyph",
    },
)
COMMON = {"input": "row", "direction": -1, "piece": "whole", "shape": "ruler", "place16": "copy", "unit": "letter"}


class Flat:
    def p(self, unit: str) -> float:
        return 0.05


@pytest.fixture(scope="module")
def worker():
    rng = np.random.default_rng(4)
    bigram = rng.random((17, 17)) + 0.05
    bigram /= bigram.sum(1, keepdims=True)
    unigram = rng.random(17) + 0.05
    unigram /= unigram.sum()
    lm = latin17.LatinModel(np.log2(unigram), np.log2(bigram), ((1, 0.2), (2, 0.3), (3, 0.3), (5, 0.2)), 1000, 1)
    return readback.World(lm, Flat(), readback.WheelTable.real(), None)


@pytest.fixture(scope="module")
def ready(worker):
    with tempfile.TemporaryDirectory() as tmp:
        oracle = gate.build_oracle(Path(tmp))
        gate.W = gate.Worker(str(oracle), worker)
        yield gate.W


def picks() -> list[int]:
    space = list(vm.human_space())
    found = []
    for pick in PICKS:
        want = COMMON | pick
        found.append(next(k for k, a in enumerate(space) if all(a[x] == y for x, y in want.items())))
    return found


def test_wave1_one_batch_all_floors(ready):
    task = (0, 1, 1), (0, -1, -1)
    for floor in ("tables", "forward", "decode"):
        tally = gate.run_task(gate.Task(floor, "wave1", readback.BATCHES[0].unit, "", "", task))
        assert tally.differences == 0, tally.report()
        assert tally.programs == 24


def test_bounded_space_all_floors(ready):
    ks = tuple(picks())
    for floor in ("tables", "forward", "decode"):
        tally = gate.run_task(gate.Task(floor, "human", "letter", "whole", "ruler", ks))
        assert tally.differences == 0, tally.report()
        assert tally.programs == len(ks)


def test_old_construct_refused_loudly(ready):
    m, _ = ready.machine(ready.page, "letter", vm.human_views("whole", "thread"))
    text = vm.human_program(
        COMMON
        | {
            "discs": "12|34",
            "quarters": "none",
            "output": "ring3",
            "count": "none",
            "step": "none",
            "counter": "same",
            "shape": "thread",
        }
    )
    with pytest.raises(macros.Unsupported, match="static register changes inside a line"):
        legacy.Run(m, text.replace("letter:\n", "letter:\n  set ORIGIN 3\n"))
