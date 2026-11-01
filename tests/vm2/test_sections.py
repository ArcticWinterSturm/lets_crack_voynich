"""
vm2.core.sections (layer 3) against brute force on a toy world: every path of a section enumerated (letters, spans,
choices, the slip, the WORD block), its best value and the best path's letters and states, and the log2 sum over
every path, must be what the native Viterbi and forward give. Sections reset the state (a second section reads as
if it were alone).
"""

import sys
import math
import random
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from vm2 import asm
from vm2 import core

PROGRAM = """
program toy
reg P state 4
reg K hole 2
reg q aux
reg c aux
letter:
  ADD q, P, letter, #1, 4
  BR q == #3, bad
  CHOOSE c, 2
  READ K, P, q
  ADD P, P, c, #1, 4
  ADD P, P, ONE, #1, 4
  BR ZERO == #0, end
bad:
  FAIL
end:
word:
  CHOOSE c, 2
  ADD P, P, c, #2, 4
"""
NL = 4
SPANS = ((0, 1), (1, 2), (0, 2), (2, 3), (1, 3))


def world() -> core.World:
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


def lattice(rng: random.Random, n_words: int, slip: bool) -> core.Lattice:
    types = [(2, SPANS[:3]), (3, SPANS)]
    span_off, span_a, span_b, span_row = [0], [], [], []
    for _, spans in types:
        for a, b in sorted(spans):
            span_a.append(a)
            span_b.append(b)
            span_row.append(len(span_row))
        span_off.append(len(span_a))
    rows = len(span_row)
    logW = np.array([rng.uniform(-4, 0) if rng.random() < 0.7 else -np.inf for _ in range(2 * rows * 16)])
    return core.Lattice(
        log_start=np.log2(np.array([0.4, 0.3, 0.2, 0.1])),
        log_bigram=np.log2(np.array([[rng.uniform(0.1, 1) for _ in range(NL)] for _ in range(NL)])).reshape(-1),
        slip_cost=-6.0,
        word_type=np.array([rng.randrange(2) for _ in range(n_words)]),
        type_len=np.array([n for n, _ in types]),
        span_off=np.array(span_off),
        span_a=np.array(span_a),
        span_b=np.array(span_b),
        span_row=np.array(span_row),
        row_views=np.full(rows, 3),
        view_ncols=np.full(2, 16),
        view_w_off=np.array([0, rows * 16]),
        logW=logW,
        slip_k=np.array([1 if slip else 0, 0]),
        way_off=np.array([0, 1, 2]),
        way_end=np.array([2, 3]),
        way_ntail=np.zeros(2),
        way_tail=np.zeros((2, asm.MAXPUT)),
        way_inputs=[[()], [()]],
    )


def paths(m: core.Machine, lat: core.Lattice, words: range, holes):
    """Every path over the words: (value, letters per word or None for a slip, state after every word)."""
    letter = m.tables[m.table("letter", holes)]
    word = m.tables[m.table("word", holes, ())]
    W = lat.logW.reshape(2, -1, 16)
    big = lat.log_bigram.reshape(NL, NL)
    nch = m.compiled.nch("letter")

    def letters(t, s, prev, node, value, got):
        ty = int(lat.word_type[t])
        n = int(lat.type_len[ty])
        if node == n:
            yield s, prev, value, got
            return
        for sp in range(lat.span_off[ty], lat.span_off[ty + 1]):
            if lat.span_a[sp] != node:
                continue
            row = int(lat.span_row[sp])
            for l in range(NL):
                for ch in range(nch):
                    e = letter[(s * NL + l) * nch + ch]
                    if e["next"] == core.DEAD:
                        continue
                    w = W[int(e["view"]), row, int(e["col"])]
                    if not w > -np.inf:
                        continue
                    yield from letters(t, int(e["next"]), l, int(lat.span_b[sp]), value + big[prev, l] + w, got + (l,))

    def after_word(s, prev, value):
        for ch in range(2):
            e = word[(s * NL + prev) * 2 + ch]
            yield int(e["next"]), value

    def walk(k, s, prev, value, read, states):
        if k == len(words):
            yield value, read, states
            return
        t = words[k]
        ty = int(lat.word_type[t])
        for s1, p1, v1, got in letters(t, s, prev, 0, value, ()):
            for s2, v2 in after_word(s1, p1, v1):
                yield from walk(k + 1, s2, p1, v2, read + (got,), states + (s2,))
        if lat.slip_k[ty] == 1:
            for l in range(NL):
                for ch in range(nch):
                    e = letter[(s * NL + l) * nch + ch]
                    if e["next"] == core.DEAD:
                        continue
                    for s2, v2 in after_word(int(e["next"]), l, value + big[prev, l] + lat.slip_cost):
                        yield from walk(k + 1, s2, l, v2, read + (None,), states + (s2,))

    for l in range(NL):
        yield from walk(0, 0, l, float(lat.log_start[l]), (), ())


@pytest.mark.parametrize("seed", [1, 2, 3, 4, 5, 6])
def test_best_and_sum_against_brute_force(seed):
    rng = random.Random(seed)
    m = core.Machine(asm.compile_program(asm.parse(PROGRAM), nl=NL), world())
    n_words = 4
    lat = lattice(rng, n_words, slip=seed % 2 == 0)
    holes = [seed % 2]
    seg = np.array([True, False, True, False])
    text = core.Text(np.zeros(n_words, dtype=np.int32), seg, np.array([holes]))
    best = core.sections(m, lat, text, "best")
    total = core.sections(m, lat, text, "sum")
    for first, last in ((0, 2), (2, 4)):
        found = list(paths(m, lat, range(first, last), holes))
        top = max(v for v, _, _ in found)
        assert best.section_value[first] == pytest.approx(top, abs=1e-9)
        assert best.top[last - 1] == pytest.approx(top, abs=1e-9)
        winners = [(read, states) for v, read, states in found if v >= top - 1e-9]
        got = tuple(best.letters[first:last])
        states = tuple(int(x) for x in best.states[first:last, 1])
        assert (got, states) in winners
        expect = math.log2(sum(2.0**v for v, _, _ in found))
        assert total.section_value[first] == pytest.approx(expect, abs=1e-9)
        assert total.top[last - 1] == pytest.approx(expect, abs=1e-9)


def test_best_path_values_climb_along_the_section():
    rng = random.Random(9)
    m = core.Machine(asm.compile_program(asm.parse(PROGRAM), nl=NL), world())
    lat = lattice(rng, 6, slip=True)
    text = core.Text(np.zeros(6, dtype=np.int32), np.array([True] + [False] * 5), np.array([[1]]))
    best = core.sections(m, lat, text, "best")
    for t, read in enumerate(best.letters):
        if read is None:
            continue
        assert best.value[t][-1] <= best.top[t] + 1e-9
        for s0, s1, a, b, ch in best.path[t]:
            assert 0 <= a < b
    assert best.top[-1] == pytest.approx(best.section_value[0])


def test_kept_trails_and_the_second_pass_agree(monkeypatch):
    """The best path from the trails kept in one pass and from a second pass over the section are the same."""
    rng = random.Random(11)
    m = core.Machine(asm.compile_program(asm.parse(PROGRAM), nl=NL), world())
    lat = lattice(rng, 8, slip=True)
    text = core.Text(np.zeros(8, dtype=np.int32), np.array([True, False, False, True, False, False, False, False]), np.array([[1]]))
    kept = core.sections(m, lat, text, "best")
    monkeypatch.setattr(core, "KEEP_BYTES", 0)
    twice = core.sections(m, lat, text, "best")
    assert kept.letters == twice.letters and kept.path == twice.path
    assert np.array_equal(kept.states, twice.states) and np.allclose(kept.top, twice.top)
    assert np.allclose(kept.section_value, twice.section_value)
