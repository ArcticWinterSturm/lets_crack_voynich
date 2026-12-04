"""
Tests of chain_common.py on small made-up units (no manuscript). Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_retez timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_retez/test_chain_common.py -q
"""

from __future__ import annotations

import collections

import numpy as np
import pytest

import chain_common as chains
import edit_common as edit

STEMS = (("k", "y"), ("t", "y"), ("ch", "y"), ("d", "ain"))
E_RUNS = ("-", "1", "2")
ENDINGS = ("y", "dy")
PAGES = 10
LINES = 12
LENGTH = 8


def made_up(order: float, seed: int = 0) -> chains.Words:
    """
    A unit of PAGES pages of LINES lines of LENGTH words; with probability `order` a word repeats the (e, ending) of
    the word before shifted by one e, else it draws both at random.
    """
    rng = np.random.default_rng(seed)
    tokens = []
    line = 0
    for page in range(PAGES):
        for number in range(LINES):
            e = ending = 0
            for place in range(LENGTH):
                stem = STEMS[rng.integers(len(STEMS))]
                if place and rng.random() < order:
                    e = (e + 1) % len(E_RUNS)
                else:
                    e, ending = int(rng.integers(len(E_RUNS))), int(rng.integers(len(ENDINGS)))
                parts = ("-", E_RUNS[e], ENDINGS[ending])
                tokens.append(
                    edit.Token(
                        f"p{page}", page, line, place, LENGTH, number == 0, f"p{page}.{number}", "w", stem, stem, parts
                    )
                )
            line += 1
    return chains.words_of(edit.Corpus("made up", edit.COMPONENTS, tuple(tokens)))


def test_words_of_keeps_the_line_structure() -> None:
    words = made_up(0.0)

    assert len(words.stem) == PAGES * LINES * LENGTH
    assert (words.before[::LENGTH] == -1).all()
    assert words.before[1] == 0
    assert set(words.fold.tolist()) == set(range(chains.FOLDS))
    assert words.tails[words.end_tail[words.labels[2].index("dy")]] == "y"


def test_chain_symbols_are_numbered_by_frequency_and_rare_ones_are_other() -> None:
    words = made_up(0.0)
    parts = words.parts.copy()
    parts[:3, 1] = len(E_RUNS) - 1
    parts[:3, 2] = 0
    rare = words.with_parts("rare", np.vstack([parts, [[0, 0, 0]]])[:-1])
    chain = chains.chain_of(rare, "S1")
    counts = np.bincount(chain.sym)

    assert (np.diff(counts[: chain.size - (chain.labels[-1] == chains.OTHER)]) <= 0).all()
    assert chains.chain_of(words, "S3").size == len(E_RUNS)
    assert chains.chain_of(words, "S5").size == 1


def test_layout_stops_at_the_line_break_and_skips_dropped_words() -> None:
    words = made_up(0.0)
    found = chains.layout(words)

    assert len(found.cur) == PAGES * LINES * (LENGTH - 1)
    assert found.back[0].tolist() == [0, -1, -1]
    assert found.back[2].tolist() == [2, 1, 0]

    keep = np.arange(len(words.stem)) % 2 == 0
    skipped = chains.layout(words, keep)

    assert skipped.cur[0] == 2
    assert skipped.back[0].tolist() == [0, -1, -1]
    assert skipped.seam[0] == 1


def test_runs_take_only_words_after_a_word_of_the_same_stem() -> None:
    words = made_up(0.0)
    found = chains.layout(words, runs=True)

    assert len(found.cur)
    assert (words.stem[found.cur] == words.stem[found.back[:, 0]]).all()
    held = found.back[:, 1] >= 0
    assert (words.stem[found.back[held, 1]] == words.stem[found.cur[held]]).all()


def test_across_layout_joins_consecutive_lines_of_a_page() -> None:
    words = made_up(0.0)
    found = chains.across_layout(words)

    assert len(found.cur) == PAGES * (LINES - 1)
    assert found.cur[0] == LENGTH
    assert found.back[0].tolist() == [LENGTH - 1, LENGTH - 2, LENGTH - 3]
    assert (found.seam == -1).all()

    dealt = chains.across_layout(words, np.random.default_rng(0))

    assert sorted(words.page[dealt.cur].tolist()) == sorted(words.page[found.cur].tolist())
    assert (words.page[dealt.cur] == words.page[dealt.back[:, 0]]).all()


@pytest.mark.parametrize("within", ["page", "line"])
def test_dealt_source_keeps_stem_and_place(within: str) -> None:
    words = made_up(0.5)
    source = chains.dealt_source(words, within, np.random.default_rng(1))
    where = words.page if within == "page" else words.line

    assert sorted(source.tolist()) == list(range(len(source)))
    assert (words.stem[source] == words.stem).all()
    assert (where[source] == where).all()
    assert (source != np.arange(len(source))).any()


def test_held_dealing_keeps_place_and_seam() -> None:
    words = made_up(0.5)
    source = chains.dealt_source(words, "page", np.random.default_rng(1), held=True)

    assert (words.stem[source] == words.stem).all()
    assert (words.place[source] == words.place).all()
    assert (words.before[source] >= 0).tolist() == (words.before >= 0).tolist()
    assert (source != np.arange(len(source))).any()


def test_dealt_source_refuses_another_span() -> None:
    with pytest.raises(ValueError):
        chains.dealt_source(made_up(0.0), "book", np.random.default_rng(0))


def test_drawn_source_stays_in_the_stem() -> None:
    words = made_up(0.0)
    source = chains.drawn_source(words, np.random.default_rng(2))

    assert (words.stem[source] == words.stem).all()


def test_window_gain_sees_order_and_not_its_dealing() -> None:
    words = made_up(0.6)
    chain = chains.chain_of(words, "S1")
    found = chains.layout(words)
    ordered = chains.window_gains(words, chain, found)
    rng = np.random.default_rng(3)
    nulls = [
        chains.window_gains(words, chain, found, chains.dealt_source(words, "page", rng))["window 3"] for _ in range(5)
    ]

    assert ordered["symbols"] == len(found.cur)
    assert ordered["window 1"] > 0.3
    assert ordered["window 3"] > max(nulls) + 0.3
    assert ordered["beyond 3"] > 0.2
    assert chains.p_value(ordered["window 3"], nulls) == pytest.approx(1 / 6)


def test_repetition_alone_is_not_beyond() -> None:
    words = made_up(0.0, seed=4)
    parts = words.parts.copy()
    rng = np.random.default_rng(5)
    for at in range(1, len(parts)):
        if words.before[at] >= 0 and rng.random() < 0.5:
            parts[at, 1:] = parts[at - 1, 1:]
    repeated = words.with_parts("repeated", parts)
    found = chains.window_gains(repeated, chains.chain_of(repeated, "S1"), chains.layout(repeated))

    assert found["same 3"] > 0.3
    assert abs(found["beyond 3"]) < 0.1


def test_memoryless_text_has_no_gain() -> None:
    words = made_up(0.0, seed=6)
    found = chains.window_gains(words, chains.chain_of(words, "S1"), chains.layout(words))

    assert abs(found["window 1"]) < 0.03
    assert found["window 3"] < 0.03


def test_digits_of_a_letter() -> None:
    letters = chains.latin_letters(["aaa", "bb", "c", "vj"])

    assert letters[-2:] == [chains.LATIN.index("u"), chains.LATIN.index("i")]
    assert chains.message_digits([5, 5, 5, 7, 7, 9])[:3] == [0, 0, 0]
    assert chains.message_digits([5, 5, 5, 7, 7, 9])[9:12] == [0, 0, 1]
    assert chains.message_digits([5, 5, 5, 7, 7, 9])[-3:] == [0, 0, 2]
    assert set(chains.reduced_digits(list(range(23)) * 3)) == {0, 1, 2}


def test_planted_message_writes_the_digit_from_what_the_stem_takes() -> None:
    words = made_up(0.0, seed=7)
    table, carries = chains.digit_values(words)
    digits = [int(x) for x in np.random.default_rng(8).integers(0, 3, len(words.stem))]
    plant = chains.planted(words, digits, np.random.default_rng(9), errors=0.0)
    endings = len(words.labels[2])
    written = plant.parts[:, 1] * endings + plant.parts[:, 2]

    assert carries.all()
    assert (written == table[words.stem, digits]).all()
    assert (plant.stem == words.stem).all()
    seen = collections.Counter(zip(words.stem.tolist(), (words.parts[:, 1] * endings + words.parts[:, 2]).tolist()))
    assert all((stem, value) in seen for stem, value in zip(plant.stem.tolist(), written.tolist()))


def test_planted_needs_enough_digits() -> None:
    with pytest.raises(ValueError):
        chains.planted(made_up(0.0), [0, 1, 2], np.random.default_rng(0))


def test_memoryless_plant_keeps_the_values_of_every_stem() -> None:
    words = made_up(0.3)
    plant = chains.planted(words, [], np.random.default_rng(1))
    before = {(stem, *row) for stem, row in zip(words.stem.tolist(), map(tuple, words.parts.tolist()))}

    assert {(stem, *row) for stem, row in zip(plant.stem.tolist(), map(tuple, plant.parts.tolist()))} <= before
    assert chains.conditional_entropy(plant.stem, chains.chain_of(plant, "S1").sym) > 2.0
