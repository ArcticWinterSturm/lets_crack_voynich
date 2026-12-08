"""
Tests of staged_common.py and inventory.py.

Run from the repo:
    W=workbench/b0; PYTHONPATH=scripts:$W/2026-12-08_hledani timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W/2026-12-08_hledani/test_staged_common.py -q
"""

from __future__ import annotations

import numpy as np
import pytest

import inventory
import staged_common as staged
from box.battery import many_to_one
from box.battery import additive_key
from box.plaintext import folded17

BUDGET = many_to_one.Budget(restarts=2, heats=20, moves=10, kicks=1, sweeps=5)
FULL = many_to_one.Budget(restarts=4, heats=100, moves=40, kicks=4)
STAGES = additive_key.Stages(fits=2000, polish=2)


@pytest.fixture(scope="module")
def model() -> folded17.Model:
    return folded17.trained("latin", folded17.held_out_text("latin"))


def planted_chains(homophones: int = 3, length: int = 1500) -> tuple[list[np.ndarray], np.ndarray, np.ndarray]:
    """Latin letters written by `homophones` symbols a letter: the chains, the key and the letters."""
    rng = np.random.default_rng(5)
    letters = folded17.plain("latin", length)
    key = np.repeat(np.arange(staged.LETTERS), homophones)
    symbols = letters * homophones + rng.integers(0, homophones, len(letters))
    return [symbols[: length // 2], symbols[length // 2 :]], key, letters


def test_old_search_is_the_finished_one(model: folded17.Model) -> None:
    chains, key, _ = planted_chains()
    stream = many_to_one.Stream(chains, len(key))
    plain = many_to_one.search(stream, model, BUDGET, np.random.default_rng(1))
    with staged.searching("old") as record:
        inside = many_to_one.search(stream, model, BUDGET, np.random.default_rng(1))
        assert len(record) == 1

    assert (plain.key == inside.key).all()
    assert plain.score == inside.score


def test_names_are_put_back() -> None:
    with pytest.raises(RuntimeError), staged.searching("staged"):
        assert many_to_one.search is staged.free_search
        raise RuntimeError("inside")

    assert many_to_one.search is staged.OLD_FREE
    assert additive_key.search is staged.OLD_ADDITIVE
    with pytest.raises(ValueError), staged.searching("warm"):
        pass


def test_second_seed_changes_only_the_search(model: folded17.Model) -> None:
    chains, key, _ = planted_chains()
    stream = many_to_one.Stream(chains, len(key))
    found = []
    for seed in (1, 2, 2):
        with staged.searching("old", seed):
            found.append(many_to_one.search(stream, model, BUDGET, np.random.default_rng(1)))

    assert (found[1].key == found[2].key).all()
    assert (found[0].key != found[1].key).any()


def test_chains_of_gives_the_chains_back() -> None:
    chains, key, _ = planted_chains()
    stream = many_to_one.Stream(chains, len(key))
    back = staged.chains_of(stream.symbols, stream.size)
    assert len(back) == len(chains)
    assert all((one == other).all() for one, other in zip(back, chains))


def test_score_is_the_streams_score_without_the_constant(model: folded17.Model) -> None:
    chains, key, _ = planted_chains()
    stream = many_to_one.Stream(chains, len(key))
    constant = float(many_to_one.xlog(stream.counts).sum())
    own = staged.score_of(stream, key, model) * stream.letters
    assert own == pytest.approx(stream.score(key, model) - constant)


def test_planted_key_of_a_free_stream(model: folded17.Model) -> None:
    chains, key, letters = planted_chains()
    stream = many_to_one.Stream(chains, len(key))
    wrong = np.random.default_rng(2).integers(0, staged.LETTERS, len(key))
    planted = staged.planted_score(
        staged.Searched(stream, many_to_one.Found(wrong, 0.0, stream.letters)), letters, model
    )
    assert planted.consistent == 1.0
    assert planted.planted > planted.found
    assert planted.as_planted < 0.3
    assert staged.planted_score(staged.Searched(stream, many_to_one.Found(key, 0.0, 1)), letters[:-1], model) is None


def test_staged_search_finds_a_planted_key(model: folded17.Model) -> None:
    chains, key, letters = planted_chains()
    stream = many_to_one.Stream(chains, len(key))
    with staged.searching("staged") as record:
        many_to_one.search(stream, model, BUDGET, np.random.default_rng(3))
        planted = staged.best_planted(record, letters, model)

    assert planted.as_planted > 0.9
    assert planted.found >= planted.planted - 1e-9


def additive_stream() -> tuple[additive_key.Stream, np.ndarray]:
    """Latin letters written by an additive key of 17 stems and 3 shifts; the stream and the letters."""
    rng = np.random.default_rng(7)
    letters = folded17.plain("latin", 1200)
    shift = rng.integers(0, 3, len(letters))
    theta = np.concatenate([np.arange(staged.LETTERS), [0, 5, 11]])
    stem = (letters - theta[staged.LETTERS + shift]) % staged.LETTERS
    rows = np.column_stack([stem, staged.LETTERS + shift])
    spans = np.full(staged.LETTERS + 3, additive_key.FREE)
    return additive_key.Stream([rows[:600], rows[600:]], spans), letters


@pytest.mark.parametrize("kind", staged.KINDS)
def test_additive_searches_find_a_planted_key(model: folded17.Model, kind: str) -> None:
    stream, letters = additive_stream()
    with staged.searching(kind) as record:
        additive_key.search(stream, model, FULL, np.random.default_rng(4), STAGES)
        assert len(record) == 1
        planted = staged.best_planted(record, letters, model)

    assert planted.consistent == 1.0
    if kind != "old":
        assert planted.as_planted > 0.85


def test_inventory_reads_a_plant_by_all_its_nulls() -> None:
    text = {"cell": "hand 2 12 pages | x", "learned_letters": 10, "held_letters": 9, "c": -4.0, "e": 0.5, "back": 0.5}
    over = {"line": {"c": [-4.5] * 20, "e": [0.4] * 20}}
    assert inventory.parted_plant("I422", "plant.jsonl", text, over).read
    under = over | {"adjust": {"c": [-4.5] * 19 + [-3.9], "e": [0.4] * 20}}
    plant = inventory.parted_plant("I422", "plant.jsonl", text, under)
    assert not plant.read
    assert plant.cause() == "key not found"
    assert plant.stretch() == "hand 2 12 pages"
