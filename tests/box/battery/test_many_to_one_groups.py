import hashlib
from pathlib import Path

import numpy as np

from box.battery import many_to_one
from box.battery import many_to_one_groups
from box.battery import many_to_one_native_lib
from box.plaintext import folded17

OLD_SOURCE = Path(many_to_one.__file__).with_name("many_to_one_native.c")
OLD_SOURCE_SHA256 = "43ce015c42a83c2c5ecc7e2da99f435eda6140f248a4872f6fc76b85ffd0140b"
PER_LETTER = 2
HALF = folded17.SIZE * PER_LETTER


def latin() -> folded17.Model:
    return folded17.trained("latin", folded17.held_out_text("latin"), 200_000)


def two_halves(letters: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Letters written in turn by a homophone of the first half and by one of the second half."""
    symbols = letters * PER_LETTER + rng.integers(0, PER_LETTER, len(letters))
    symbols[1::2] += HALF
    return symbols


def test_the_old_source_is_the_one_finished_runs_carry_the_print_of():
    assert hashlib.sha256(OLD_SOURCE.read_bytes()).hexdigest() == OLD_SOURCE_SHA256
    assert many_to_one_native_lib.SOURCE_SHA256 == OLD_SOURCE_SHA256


def test_one_group_is_many_to_one_to_the_last_digit():
    model = latin()
    rng = np.random.default_rng(3)
    letters = folded17.plain("latin", 900)
    symbols = letters * PER_LETTER + rng.integers(0, PER_LETTER, len(letters))
    chains = [symbols[:400], symbols[400:]]
    old = many_to_one.Stream(chains, HALF)
    new = many_to_one_groups.Stream(chains, HALF, np.zeros(HALF, dtype=np.int64))
    key = rng.integers(0, 17, HALF)
    assert new.score(key, model) == old.score(key, model)
    for symbol in (0, 7, 33):
        for letter in range(17):
            assert new.native_gain(key, symbol, letter, model) == old.native_gain(key, symbol, letter, model)

    budget = many_to_one.Budget(restarts=2, heats=20, kicks=2)
    found_old = many_to_one.search(old, model, budget, np.random.default_rng(11))
    found_new = many_to_one.search(new, model, budget, np.random.default_rng(11))
    assert found_new.key.tolist() == found_old.key.tolist()
    assert found_new.score == found_old.score


def test_the_native_gain_of_two_groups_equals_the_full_score_of_the_moved_key():
    model = latin()
    rng = np.random.default_rng(4)
    symbols = two_halves(folded17.plain("latin", 500), rng)
    groups = np.repeat([0, 1], HALF)
    stream = many_to_one_groups.Stream([symbols[:200], symbols[200:]], 2 * HALF, groups)
    key = rng.integers(0, 17, 2 * HALF)
    for symbol in (0, 5, HALF, 2 * HALF - 1):
        gains = stream.candidates(key, symbol, model)
        for letter in range(17):
            assert abs(stream.native_gain(key, symbol, letter, model) - gains[letter]) < 1e-6

    climbed = stream.climb(key, model, rng, np.zeros(0), 0, 30)
    assert stream.score(climbed, model) >= stream.score(key, model)


def test_the_channel_per_group_does_not_pay_for_a_letter_shared_by_both_halves():
    rng = np.random.default_rng(6)
    symbols = two_halves(folded17.plain("latin", 2000), rng)
    truth = np.tile(np.repeat(np.arange(17), PER_LETTER), 2)
    pooled = many_to_one.Stream([symbols], 2 * HALF)
    apart = many_to_one_groups.Stream([symbols], 2 * HALF, np.repeat([0, 1], HALF))
    assert apart.channel_bits(truth) - pooled.channel_bits(truth) > 0.9 * len(symbols)


def test_two_planted_maps_come_back_and_read_the_held_out_part():
    model = latin()
    rng = np.random.default_rng(1)
    letters = folded17.plain("latin", 4600)
    symbols = two_halves(letters, rng)
    truth = np.tile(np.repeat(np.arange(17), PER_LETTER), 2)
    stream = many_to_one_groups.Stream([symbols[:4000]], 2 * HALF, np.repeat([0, 1], HALF))
    found = many_to_one.search(stream, model, many_to_one.Budget(restarts=2), rng)
    assert (found.key == truth).mean() > 0.9
    read = many_to_one.apply(found.key, [symbols[4000:]])
    assert (read[0] == letters[4000:]).mean() > 0.9


def test_top_runs_cut_the_chains_at_symbols_left_out():
    number = np.array([0, -1, 1, 2])
    runs = many_to_one_groups.top_runs([np.array([0, 2, 1, 3, 3, 1]), np.array([1, 1])], number)
    assert [run.tolist() for run in runs] == [[0, 1], [2, 2]]


def test_the_staged_search_finds_two_planted_maps_with_a_long_tail_of_rare_symbols():
    model = latin()
    rng = np.random.default_rng(2)
    letters = folded17.plain("latin", 5000)
    tail = 12
    rare = rng.random(len(letters)) < 0.3
    symbols = np.where(
        rare,
        HALF + letters * tail + rng.integers(0, tail, len(letters)),
        letters * PER_LETTER + rng.integers(0, PER_LETTER, len(letters)),
    )
    side = HALF + folded17.SIZE * tail
    symbols[1::2] += side
    truth = np.tile(np.concatenate([np.repeat(np.arange(17), PER_LETTER), np.repeat(np.arange(17), tail)]), 2)
    groups = np.repeat([0, 1], side)
    budget = many_to_one.Budget(restarts=4, heats=200, moves=40, hot=300.0, cold=0.1, kicks=2)
    found = many_to_one_groups.staged_search([symbols[:4400]], 2 * side, groups, model, budget, rng)
    stream = many_to_one_groups.Stream([symbols[:4400]], 2 * side, groups)
    assert found.score >= stream.score(truth, model)
    read = many_to_one.apply(found.key, [symbols[4400:]])
    assert (read[0] == letters[4400:]).mean() > 0.8
