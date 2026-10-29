import os
import sys
import random
from pathlib import Path

import pytest

pytestmark = pytest.mark.integration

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


@pytest.fixture(scope="module")
def ladder(solver):
    rs, wheel, *_ = solver
    listed = rs.listed_programs(300, random.Random(5))
    plants = rs.planted_texts(wheel, listed, 5)
    universe = sorted({w for p in plants.values() for line in p.lines for w in line})
    pool = rs.RecipePool(wheel, listed, rs.substrings(universe))
    truths = {"plant 2": [(pool.of_listed[r], t) for r, t in zip(plants["2"].recipes, plants["2"].turns)]}
    ex = rs.explain(pool, universe, {"plant 2": plants["2"].lines}, truths, 64)
    return rs, wheel, plants, pool, ex


def test_rung_two_planted_lines_keep_their_recipe_and_turn(ladder):
    rs, wheel, plants, pool, ex = ladder
    assert ex.stats["plant 2"].truth.all()


@pytest.mark.parametrize("name", ["3a", "3b"])
def test_planted_table_explains_its_own_cipher_at_the_true_turn(ladder, name):
    rs, wheel, plants, pool, ex = ladder
    plant = plants[name]
    tix = rs.text_index(plant.lines, ex.index)
    search = rs.TableSearch(pool, ex, tix)
    W = search.word_masks([pool.of_listed[r] for r in plant.recipes], plant.rules)
    lm = rs.np.bitwise_and.reduceat(W[tix.tok], tix.starts)
    kept = sum(int(m) >> t & 1 for m, t in zip(lm, plant.turns))
    assert kept >= 0.95 * len(plant.lines)


def test_annealing_recovers_a_planted_table_on_a_small_pool(solver):
    rs, wheel, *_ = solver
    listed = rs.listed_programs(30, random.Random(6))
    plant = rs.planted_texts(wheel, listed, 6)["3a"]
    plant.lines, plant.turns = plant.lines[:15], plant.turns[:15]
    universe = sorted({w for line in plant.lines for w in line})
    pool = rs.RecipePool(wheel, listed, rs.substrings(universe))
    ex = rs.explain(pool, universe, {}, {}, 64)
    search = rs.TableSearch(pool, ex, rs.text_index(plant.lines, ex.index))
    found = search.anneal(1500, random.Random(1), False)
    assert found.score[0] == len(plant.lines)


def test_rung_four_vocabulary_covers_the_planted_text(ladder):
    rs, wheel, plants, *_ = ladder
    masks = rs.branch_vocabulary(wheel)
    longest = max(len(p) for p in masks)
    words = {w for line in plants["3a"].lines + plants["2"].lines for w in line}
    assert all(rs.word_turns(w, masks, longest, (1 << rs.NT) - 1) for w in words)


def test_rewrite_rows(solver):
    rs, *_ = solver
    word = ("q", "o", "k", "e", "d", "y")
    assert rs.rewrite(word, (("glyph", "k", "d"), ("glyph", "d", "k"))) == ("q", "o", "d", "e", "k", "y")
    assert rs.rewrite(word, (("reverse", "word", ""),)) == word[::-1]
    assert rs.rewrite(word, (("reverse", "core", ""),)) == ("q", "o", "k", "e", "d", "y")
    assert rs.rewrite(word, (("ending", ("e", "d", "y"), ("e", "y")),)) == ("q", "o", "k", "e", "y")
    assert rs.rewrite(word, (("swap", "beginning", "ending"),)) == ("e", "d", "y", "k", "q", "o")


@pytest.mark.parametrize(("order", "ckh", "cph"), [("glyph", ("ckh",), ("cph",)), ("ete", ("e", "k", "e"), ("e", "p", "e")), ("eet", ("e", "e", "k"), ("e", "e", "p")), ("tee", ("k", "e", "e"), ("p", "e", "e"))])
def test_bench_gallows_expand_in_the_chosen_order(solver, monkeypatch, order, ckh, cph):
    rs, *_ = solver
    monkeypatch.setattr(rs, "bench", order)
    assert rs.expanded(("q", "o", "ckh", "y")) == ("q", "o", *ckh, "y")
    assert rs.merged_glyphs("ocfhy") == ("o", *cph, "y")
    assert rs.merged_glyphs("chol") == ("ch", "o", "l")


@pytest.mark.parametrize("order", ["ete", "eet", "tee"])
def test_expanded_manuscript_has_no_bench_gallows(solver, monkeypatch, order):
    rs, *_ = solver
    monkeypatch.setattr(rs, "bench", order)
    lines = rs.manuscript_lines()
    assert len(lines) == 2328
    assert not {g for line in lines for w in line for g in w} & {"ckh", "cth", "cph", "cfh"}
