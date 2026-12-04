"""Tests of edit_common.py: the parts of a word, the options of a stem, the plants, the conditions, the estimate."""

from __future__ import annotations

import math
import random

import numpy as np
from scipy import sparse

import edit_common as edit
import stem_common as stems


def corpus_of(lines: list[list[str]], pages: int = 1) -> edit.Corpus:
    """Lines of words given as units separated by spaces inside a word, `|` between words; `pages` copies."""
    tokens = []
    line_number = 0
    for page in range(pages):
        for number, line in enumerate(lines):
            for place, word in enumerate(line):
                units = tuple(word.split())
                tokens.append(
                    edit.token_of(
                        units,
                        "".join(units),
                        f"p{page}",
                        page,
                        line_number,
                        place,
                        len(line),
                        number == 0,
                        f"p{page}.{number}",
                    )
                )
            line_number += 1
    return edit.Corpus("test", edit.COMPONENTS, tuple(tokens))


def test_parts_do_not_overlap() -> None:
    assert edit.parts_of(("q", "o", "k", "e", "e", "d", "y")) == ("qo", "2", "dy")
    assert edit.parts_of(("o", "t", "e", "y")) == ("o", "1", "y")
    assert edit.parts_of(("d", "aiin")) == ("-", "-", "aiin")
    assert edit.parts_of(("ch", "e", "o", "l")) == ("-", "1", "-")
    assert edit.parts_of(("d", "al")) == ("-", "-", "-")


def test_options_keep_the_stem_and_differ() -> None:
    word = ("q", "o", "k", "e", "e", "d", "y")
    found = edit.options(word)
    assert len(found) == 24
    assert {stems.stem(units, edit.LEVEL) for units, _ in found.values()} == {stems.stem(word, edit.LEVEL)}
    assert len({parts for _, parts in found.values()}) == len(found)
    assert all(edit.parts_of(units) == parts for units, parts in found.values())
    assert set(edit.options(("d", "aiin"))) == {(0, 0, 0), (0, 0, 1)}
    assert edit.options(("d", "al")) == {(0, 0, 0): (("d", "al"), ("-", "-", "-"))}


def test_wish_folds_onto_the_grid_of_the_word() -> None:
    found = edit.options(("d", "aiin"))
    assert edit.wanted_option(found, (3, 1, 5)) == (0, 0, 1)
    assert edit.wanted_option(found, (2, 0, 4)) == (0, 0, 0)


def test_option_entropies() -> None:
    found = edit.options(("q", "o", "k", "e", "e", "d", "y"))
    free = edit.option_entropies(found, (0, 0, 0), 1.0)
    assert math.isclose(free["whole"], math.log2(24))
    assert math.isclose(free["prefix"], 2.0)
    assert edit.option_entropies(found, (0, 0, 0), 0.0)["whole"] == 0


def test_plants_keep_stems_and_shape() -> None:
    shape = corpus_of([["q o k e e d y", "d aiin", "o t e y"], ["ch e d y", "d al", "sh e e y"]], pages=6)
    for kind in edit.PLANT_KINDS:
        plant, truth = edit.planted(kind, shape, random.Random(3))
        assert [token.stem for token in plant.tokens] == [token.stem for token in shape.tokens]
        assert [(token.line, token.place) for token in plant.tokens] == [
            (token.line, token.place) for token in shape.tokens
        ]
        assert truth["whole"] >= 0
    _, truth = edit.planted("message", shape, random.Random(3))
    wanted = sum(math.log2(len(edit.options(token.units))) for token in shape.tokens) / len(shape.tokens)
    assert math.isclose(truth["whole"], wanted)
    assert edit.planted("environment", shape, random.Random(3))[1]["whole"] == 0


def test_environment_plant_is_a_function_of_the_place() -> None:
    shape = corpus_of([["q o k e e d y", "q o k e e d y", "q o k e e d y"]], pages=8)
    plant, _ = edit.planted("environment", shape, random.Random(5))
    by_place: dict[int, set] = {}
    for token in plant.tokens:
        by_place.setdefault(token.place, set()).add(token.parts)
    assert all(len(found) == 1 for found in by_place.values())


def test_page_group_sees_only_earlier_lines() -> None:
    corpus = corpus_of([["q o k e d y", "q o k e d y"], ["q o k e d y", "o k e y"]])
    found = edit.page_group(corpus).toarray()
    width = found.shape[1] // 4
    assert (found[:2, width - 1 :: width] == 1).all()
    assert (found[2:, width - 1] == 0).all()
    changed = corpus_of([["q o k e d y", "q o k e d y"], ["q o k e d y", "o t e y"]])
    assert (edit.page_group(changed).toarray()[2] == found[2]).all()


def test_babble_mask() -> None:
    corpus = corpus_of([["q o k e e d y", "q o k e d y", "d aiin"], ["o k y", "ch e d y"]])
    assert edit.babble_mask(corpus).tolist() == [False, True, False, False, False]


def test_splits_of_a_language() -> None:
    assert edit.suffix_split("medicaminum", edit.LATIN_SUFFIXES) == ("medicamin", "um")
    assert edit.suffix_split("laudibus", edit.LATIN_SUFFIXES) == ("laud", "ibus")
    assert edit.suffix_split("et", edit.LATIN_SUFFIXES) == ("et", "")
    assert edit.cut_split("liber") == ("lib", "er")
    assert edit.cut_split("tam") == ("ta", "m")
    assert edit.cut_split("de") == ("de", "")


def test_language_corpus_takes_the_shape() -> None:
    shape = corpus_of([["d al", "d al"], ["d al"]])
    found = edit.language_corpus("latin", ["liber", "de", "laudibus", "more"], shape, edit.cut_split)
    assert [token.parts for token in found.tokens] == [("er",), ("-",), ("us",)]
    assert [token.line for token in found.tokens] == [0, 0, 1]


def test_held_out_returns_a_rule_and_a_coin() -> None:
    rng = np.random.default_rng(1)
    n = 3000
    feature = rng.integers(0, 4, n)
    x = sparse.csr_matrix((np.ones(n), (np.arange(n), feature)), shape=(n, 4))
    fold = np.arange(n) % edit.FOLDS
    ruled, _ = edit.held_out(x, feature % 2, fold, 2)
    assert -np.log2(ruled[np.arange(n), feature % 2]).mean() < 0.1
    coin = rng.integers(0, 2, n)
    tossed, _ = edit.held_out(x, coin, fold, 2)
    assert abs(-np.log2(tossed[np.arange(n), coin]).mean() - 1.0) < 0.03


def test_cascade_chain_sums_to_the_whole() -> None:
    shape = corpus_of([["q o k e e d y", "d aiin", "o t e y"], ["ch e d y", "q o t e d y", "sh e e y"]], pages=30)
    plant, truth = edit.planted("message", shape, random.Random(2))
    found = edit.cascade(plant, sets=("stem",), chain=("stem",))
    assert set(found.loss) == {
        ("prefix", "stem"),
        ("e", "stem"),
        ("ending", "stem"),
        ("e | prefix", "stem"),
        ("ending | prefix, e", "stem"),
    }
    assert abs(found.bits("whole", "stem") - truth["whole"]) < 0.6
    assert len(found.fold_shares("whole", "stem")) == edit.FOLDS


def test_a_condition_never_adds_bits() -> None:
    shape = corpus_of([["q o k e e d y", "d aiin", "o t e y"], ["ch e d y", "q o t e d y", "sh e e y"]], pages=30)
    plant, _ = edit.planted("message", shape, random.Random(2))
    found = edit.cascade(plant, sets=("stem", "+page", "+previous"), chain=())
    assert edit.smaller_sets("+place") == ("+place", "stem", "none")
    assert edit.smaller_sets("stem & seam") == ("stem & seam", "stem")
    for component in edit.COMPONENTS:
        assert found.used[component, "+page"] in ("+page", "stem")
        if found.used[component, "+page"] == "stem":
            assert (found.loss[component, "+page"] == found.loss[component, "stem"]).all()
