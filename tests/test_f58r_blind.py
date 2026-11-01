"""
The blind reading of f58r (scripts/bruteforcers/f58r_blind): the lattice of every reading against the profile legacy's
one reading and against every reading spelled out, the null, the program edits, the size of the space.
"""

import sys
import random
import itertools
from pathlib import Path
from collections import Counter

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import wheel_vm as vm
from vm2 import core
from vm2 import legacy
from box.wheel import readback
from box.plaintext import latin17
from bruteforcers.f58r_blind import space
from bruteforcers.f58r_blind import search
from bruteforcers.f58r_blind import readings
from bruteforcers.f58r_blind import paragraph

pytestmark = pytest.mark.timeout(240)

UNIT_P = 0.05
AXES = (
    {"count": "i ring", "step": "+1 letter", "output": "ring1"},
    {"count": "e turn", "step": "align word", "output": "ring1"},
    {"count": "none", "step": "+17 word", "output": "ring1"},
)
COMMON = {
    "discs": "12|34",
    "input": "row",
    "quarters": "none",
    "direction": 1,
    "counter": "same",
    "piece": "whole",
    "shape": "thread",
    "place16": "copy",
    "unit": "letter",
}


class Flat:
    def p(self, unit: str) -> float:
        return UNIT_P


@pytest.fixture(scope="module")
def world():
    rng = np.random.default_rng(4)
    bigram = rng.random((17, 17)) + 0.05
    bigram /= bigram.sum(1, keepdims=True)
    unigram = rng.random(17) + 0.05
    unigram /= unigram.sum()
    lm = latin17.LatinModel(np.log2(unigram), np.log2(bigram), ((1, 0.2), (2, 0.3), (3, 0.3), (5, 0.2)), 1000, 1)
    return readback.World(lm, Flat(), readback.WheelTable.real(), None)


@pytest.fixture(scope="module")
def lines():
    return paragraph.words("f58r", 0)[:3]


def program_text(pick: dict) -> str:
    return vm.human_program(COMMON | pick)


def decode(machine: vm.Machine, text: str, lattice_of) -> core.Decoded:
    run = legacy.Run(machine, text)
    keys = machine.keys(page_in=[3, 0, 0, 0])
    setting = np.array([[5, 0, 0, 0] for _ in machine.page.lines], dtype=np.int32)
    shape = lattice_of(run)
    lattice = shape.under(machine._log_unigram, machine._log_bigram) if isinstance(shape, readings.Shape) else shape
    return core.decode(run.vm, lattice, run.text(keys, setting, True))


@pytest.mark.parametrize("pick", AXES)
def test_one_reading_is_legacy_bit_for_bit(world, lines, pick):
    page = paragraph.page_of(
        [[frozenset([readback.Page.canonical(frozenset(w.readings()))]) for w in line] for line in lines]
    )
    machine = vm.Machine(world, page, world.real, "letter", vm.human_views("whole", "thread"))
    spans = readings.spans_of(machine)
    old = decode(machine, program_text(pick), lambda run: run.lattice)
    new = decode(machine, program_text(pick), lambda run: readings.shape(spans, machine, run.image))
    assert np.array_equal(old.top, new.top)
    assert old.letters == new.letters


def test_every_reading_is_the_best_reading_spelled_out(world):
    words = [
        frozenset({("d", "e", "e", "o", "l"), ("e", "d", "e", "o", "l"), ("e", "e", "d", "o", "l")}),
        frozenset({("o", "t", "a", "r"), ("o", "t", "a", "s")}),
        frozenset({("d", "al")}),
    ]
    text = program_text(AXES[2])
    page = paragraph.page_of([words])
    machine = vm.Machine(world, page, world.real, "letter", vm.human_views("whole", "thread"))
    got = decode(machine, text, lambda run: readings.shape(readings.spans_of(machine), machine, run.image))
    total = [np.log2(len(w) * UNIT_P ** len(next(iter(w)))) for w in words]
    best = -np.inf
    for combo in itertools.product(*(sorted(w) for w in words)):
        one = paragraph.page_of([[frozenset([r]) for r in combo]])
        m = vm.Machine(world, one, world.real, "letter", vm.human_views("whole", "thread"))
        spelled = decode(m, text, lambda run: run.lattice)
        explained = [w is not None for w in spelled.letters]
        value = spelled.top[-1] + sum(
            len(r) * np.log2(UNIT_P) - t
            for r, t, e in zip(combo, total, explained)
            if e and len(r) and t != len(r) * np.log2(UNIT_P)
        )
        best = max(best, value)
    assert got.top[-1] == pytest.approx(best, abs=1e-6)


def test_null_deals_atoms_and_keeps_the_shape(lines):
    null = paragraph.null_page(lines, random.Random(3))
    text_atoms = Counter(a for line in lines for w in line for a in paragraph.atoms_of(w))
    assert [len(x) for x in null.lines] == [len(line) for line in lines]
    readings_text = sum(len(w.readings()) for line in lines for w in line)
    assert readings_text > len([w for line in lines for w in line])
    assert sum(text_atoms.values()) == sum(len(paragraph.atoms_of(w)) for line in lines for w in line)
    assert null.words != paragraph.text_page(lines).words


def test_flow_moves_the_line_block_into_the_page():
    text = program_text(AXES[0])
    flow = space.flow_text(text)
    assert "line:" not in flow
    page = flow[flow.index("page:") : flow.index("letter:")]
    assert "set B search 0" in page and "reset cursor" in page


def test_program0_edits_apply():
    text = space.program0_text(1, 18)
    assert "reg V hole 18 " in text and "#-1, 17" in text


def test_space_sizes():
    assert len(space.human_programs()) == 61812
    assert len(space.wave1_programs()) == 864
    assert len(space.program0_programs()) == 144
    assert search.legacy_setting(space.human_programs()[0], 17 * 68 - 1) == (16, 67, 0)
