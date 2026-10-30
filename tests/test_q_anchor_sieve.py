"""
q_anchor_sieve: the only q of the wheel is qokar's, wave 1 never writes it, the graph route of the human space never
reaches ring 1, the piece fit, and the sieve keeps exactly the pointer settings whose window reaches qokar.
"""

import pytest
import numpy as np
from box.wheel import readback
from box.plaintext import latin17
from box.wheel import machine_spaces
from analysis.q import q_anchor_sieve as qs


@pytest.fixture(scope="module")
def table():
    return readback.WheelTable.real()


def test_qokar_is_the_only_q(table):
    with_q = [(ring, item.text) for ring, items in table.rings.items() for item in items if any("q" in "".join(r) for u in item.units for r in u.readings)]
    assert with_q == [(1, "qokar")]


def test_wave1_never_writes_q():
    assert all(not k.writes_q for k in qs.wave1_classes())


def test_the_graph_route_stays_off_ring_1():
    axes = {"output": "graph", "count": "none"}
    assert "r1" not in qs.human_rings(axes)
    assert "r1" in qs.human_rings({"output": "graph", "count": "i ring"})
    assert qs.human_rings({"output": "ring1", "count": "none"}) == frozenset({"r1"})


def test_a_piece_fits_on_the_words_q():
    word = (("q", "o", "k", "e", "e", "y"),)
    assert qs.fits(("q", "o", "k"), word) == (True, False)
    assert qs.fits(("q", "o", "k", "ar"), word) == (False, False)
    assert qs.fits(("q",), (("o", "q", "o", "l"),)) == (False, True)


def test_wave2_ring1_standing_reaches_qokar_only_on_rows_52_to_54(table):
    wheel = machine_spaces.Wheel(table)
    batch = machine_spaces.Batch("letter", "thread", "before", "none", "T34", "r1")
    cells = {(s + o) % readback.NPOS for s in range(readback.NPOS) for o in range(latin17.NPLACE) if "q" in wheel.written(batch, 1, s, o)[0]}
    assert cells == {52, 53, 54}
    assert qs.wave2_q_cells(wheel, machine_spaces.Batch("letter", "thread", "before", "none", "T2", "r1")) == 0


def test_the_sieve_keeps_the_window(table):
    wheel = machine_spaces.Wheel(table)
    kin = qs.wave2_kin(wheel, machine_spaces.Batch("letter", "thread", "before", "none", "T34", "r1"), 1)
    sieve = qs.Sieve([kin])
    q_word = (("q", "o", "l"),)
    plain = (("d", "a", "i", "n"),)
    kept = set(np.flatnonzero(sieve.line([plain, q_word, plain], 1)[0]).tolist())
    assert kept == {s for s in range(readback.NPOS) if any((s + o) % readback.NPOS == 52 for o in range(latin17.NPLACE))}
    assert sieve.line([plain, plain], 1)[0].all()


def test_a_cipher_step_moves_by_the_written_word(table):
    wheel = machine_spaces.Wheel(table)
    kin = qs.wave2_kin(wheel, machine_spaces.Batch("letter", "thread", "before", "length", "T34", "r1"), 1)
    sieve = qs.Sieve([kin])
    long_word = (("d", "a", "i", "n", "o", "l", "o", "r", "o", "l"),)
    q_word = (("q", "o", "l"),)
    after = set(np.flatnonzero(sieve.line([long_word, q_word], 1)[0]).tolist())
    at_once = set(np.flatnonzero(sieve.line([q_word], 1)[0]).tolist())
    assert after == {(s - 10) % readback.NPOS for s in at_once}
