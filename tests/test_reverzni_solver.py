import os
import sys
import random
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
os.environ.setdefault("VOYNICH_OFFLINE", "1")


@pytest.fixture(scope="module")
def solver():
    os.chdir(ROOT / "data")
    import corpus
    import lamac_sito
    import reverzni_solver
    import lamac_kolo as kolo
    import wheel_programs as wp

    return reverzni_solver, wp.Wheel(kolo.load_rings()), lamac_sito, corpus


def everything_of(turns):
    return (1 << len(turns)) - 1


def test_emitted_word_decomposes_at_its_turn(solver):
    rs, wheel, sito, corpus = solver
    program = sito.parse_program("k3 prev above proj_below")
    turns = rs.turns_of("23")
    masks = rs.piece_masks(wheel, program, turns)
    longest = max(len(p) for p in masks)
    for k in (0, 5, 11):
        pieces = [wheel.run(program, item, turns[k]) for item in (2, 7, 9, 15)]
        word = corpus.glyphs_of("".join(p for p in pieces if p), True)
        assert rs.word_turns(word, masks, longest, everything_of(turns)) >> k & 1


@pytest.mark.parametrize("code", ["k2 below proj_below", "k3 prev above proj_below", "k2 below below whole + below facing half2"])
def test_planted_lines_keep_their_true_turn(solver, code):
    rs, wheel, sito, _ = solver
    program = sito.parse_program(code)
    lines, truth = rs.planted_lines(wheel, program, 4, n_words=400, seed=3)
    turns = rs.turns_of("23")
    masks = rs.piece_masks(wheel, program, turns)
    longest = max(len(p) for p in masks)
    everything = everything_of(turns)
    assert lines
    for line, true_turn in zip(lines, truth):
        acc = everything
        for w in line:
            acc &= rs.word_turns(w, masks, longest, everything)
        assert acc >> true_turn & 1


def test_random_glyph_strings_mostly_do_not_decompose(solver):
    rs, wheel, sito, _ = solver
    program = sito.parse_program("k3 prev above proj_below")
    turns = rs.turns_of("23")
    masks = rs.piece_masks(wheel, program, turns)
    longest = max(len(p) for p in masks)
    rng = random.Random(1)
    alphabet = ["o", "e", "ch", "d", "y", "a", "k", "l", "r", "s", "q", "n", "i", "p", "ckh", "m", "x"]
    words = [tuple(rng.choice(alphabet) for _ in range(8)) for _ in range(300)]
    explained = sum(rs.word_turns(w, masks, longest, everything_of(turns)) != 0 for w in words)
    assert explained < 30


def test_turns_of_cut_variants(solver):
    rs, *_ = solver
    assert len(rs.turns_of("23")) == 17
    assert len(rs.turns_of("23+12")) == 289
    assert rs.turns_of("23+34")[18] == {(2, 3): 1, (3, 4): 1}


def test_word_null_keeps_words_and_line_lengths(solver):
    rs, *_ = solver
    lines = [[("a",), ("b",)], [("c",)], [("d",), ("e",), ("f",)]]
    out = rs.shuffled_words(lines, random.Random(0))
    assert [len(line) for line in out] == [2, 1, 3]
    assert sorted(w for line in out for w in line) == sorted(w for line in lines for w in line)
