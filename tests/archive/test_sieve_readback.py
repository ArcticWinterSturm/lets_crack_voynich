import random

import numpy as np

import sieve_grammar as sg
import sieve_readback as rb
import line_start_state as ls


def test_prefix_machine_reads_back_and_garbled_does_not():
    wh = sg.wheel()
    m = sg.Machine(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "group")
    clean = rb.readback(sg.Device(wh, m.program), m, "latin", 1, pages=2)
    garbled = rb.readback(rb.Garbled(wh, m.program), m, "latin", 1, pages=2)
    assert clean["amb2"] == 0 and clean["words"] == 0
    assert garbled["amb2"] > 0.3


def test_reader_sees_a_segmentation_ambiguity():
    class Fake:
        cells = [[(0, 0)], [(0, 1)], [(0, 2)]]

        def piece(self, pos, turn):
            return {0: ("o",), 1: ("l",), 2: ("o", "l")}[pos[1]]

    reader = rb.Reader(Fake(), {0, 1, 2})
    w = rb.Written(("o", "l"), 0, 0, [(0, 1), (1, 1)])
    amb, bits, many = reader.read(w)
    assert many and amb[None] == 1 and bits == 1.0


def test_bn_merge_joins_the_i_chain_before_n():
    assert ls.bn_merge(("ain",)) == ls.bn_merge(("aiin",)) == ls.bn_merge(("aiiin",))
    assert ls.bn_merge(("o", "i", "n")) == ls.bn_merge(("o", "n")) == ("o", "in")
    assert ls.bn_merge(("air",)) == ("air",)


def test_mi_of_independent_and_identical():
    assert ls.mi(np.ones((3, 4))) < 1e-12
    assert abs(ls.mi(np.eye(4)) - 2.0) < 1e-9


def test_page_null_holds_a_page_setting():
    rng = random.Random(1)
    lines = []
    for page in range(40):
        x = rng.choice("abcd")
        for _ in range(12):
            lines.append(ls.Line(x, [("q", "z"), ("y",), (x.upper(),), (x.upper(),)], False, str(page)))
    m = ls.measure(lines, rng, draws=20)
    assert m["first3"]["seam"][1] > 3
    assert abs(m["first3"]["page"][0]) < 1e-9
