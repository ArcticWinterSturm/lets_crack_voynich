import random
import dataclasses

import numpy as np

import sieve_grammar as sg
import sieve_readback as rb
import marker_position as mp

PROGRAM = sg.Program((2, "sign"), (), (1, "spoke"))


def first_line(marker: str, mode: str, driver: str = "word") -> list[tuple[str, ...]]:
    m = sg.Machine(PROGRAM, driver, 1, "group", marker=marker, marker_mode=mode)
    pages, _ = sg.generate(sg.Device(sg.wheel(), m.program), m, "latin", 0.0, random.Random(1), errors=0)
    return pages[0][0]


def test_pseudorandom_word_first_marker_is_a_row_sign_in_front_of_every_word():
    assert all(w[0] in sg.ROW_SIGNS for w in first_line("word_first", "pseudorandom"))


def test_state_marker_copies_the_row_sign_of_the_turn():
    line = first_line("word_last", "state", driver="none")
    assert {w[-1] for w in line} == {sg.row_sign(0)[0]}


def test_reader_strips_a_state_marker():
    m = sg.Machine(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "group")
    d = sg.Device(sg.wheel(), m.program)
    for marker in ("line_first", "word_last"):
        r = rb.readback(d, dataclasses.replace(m, marker=marker), "latin", 1, pages=2)
        assert r["amb2"] == 0


def synthetic(copy: bool) -> list[mp.Page]:
    """X either copies the previous word's last symbol (state) or is free; the rest of the word follows X."""
    rng = random.Random(3)
    pages = []
    for _ in range(30):
        lines = []
        for _ in range(10):
            words, last = [], rng.choice("abc")
            for _ in range(8):
                x = last if copy else rng.choice("abc")
                end = rng.choice("abc")
                words.append((x, x.upper(), rng.choice("pq"), end))
                last = end
            lines.append(mp.Line(words, False))
        pages.append(lines)
    return pages


def test_free_marker_reads_pseudorandom_and_copied_one_driven():
    rng = np.random.default_rng(1)
    assert mp.measure(synthetic(copy=False), "word_first", rng, draws=30)["verdict"] == "pseudorandom"
    assert mp.measure(synthetic(copy=True), "word_first", rng, draws=30)["verdict"] == "driven"
