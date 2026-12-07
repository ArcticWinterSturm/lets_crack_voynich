import functools

import numpy as np

from box.battery import many_to_one
from box.battery import section_key
from box.battery import additive_key
from box.plaintext import folded17

LETTERS = folded17.SIZE


@functools.cache
def latin() -> folded17.Model:
    return folded17.trained("latin", folded17.held_out_text("latin"))


def test_language_bits_is_the_model_over_runs_plus_the_price_of_unread():
    model = latin()
    plain = folded17.plain("latin", 60)
    broken = np.concatenate([plain[:20], [-1], plain[20:21], [-1, -1], plain[21:]])
    wanted = model.bits(plain[:20]) + model.bits(plain[20:21]) + model.bits(plain[21:]) + 3 * section_key.UNREAD
    assert abs(section_key.language_bits(broken, model) - wanted) < 1e-9
    assert section_key.language_bits(np.zeros(0, dtype=np.int64), model) == 0.0
    assert abs(section_key.language_bits(plain[:1], model) - model.bits(plain[:1])) < 1e-9


def test_settled_finds_the_shifts_of_sections_under_a_frozen_key():
    model = latin()
    rng = np.random.default_rng(1)
    sigma = rng.permutation(LETTERS)
    place_of = np.argsort(sigma)
    sizes = [40, 35, 60, 30, 45, 50]
    truth = rng.integers(0, LETTERS, len(sizes))
    plain = folded17.plain("latin", sum(sizes))
    group = np.repeat(np.arange(len(sizes)), sizes)
    written = (place_of[plain] - truth[group]) % LETTERS
    chain = np.stack([sigma[(written + shift) % LETTERS] for shift in range(LETTERS)])
    found = section_key.settled([chain[:, :135], chain[:, 135:]], [group[:135], group[135:]], len(sizes), model)
    assert list(found) == list(truth)


def test_settled_does_not_take_the_setting_that_reads_least():
    model = latin()
    plain = folded17.plain("latin", 40)
    chain = np.stack([plain, np.full(40, -1)])
    assert list(section_key.settled([chain], [np.zeros(40, dtype=np.int64)], 1, model)) == [0]


def test_aligned_finds_the_turns_of_one_distribution():
    rng = np.random.default_rng(2)
    share = rng.dirichlet(np.ones(LETTERS) * 0.6)
    truth = rng.integers(0, LETTERS, 12)
    truth[0] = 0
    counts = np.array([np.roll(rng.multinomial(300 if k == 0 else 60, share), -turn) for k, turn in enumerate(truth)])
    assert list(section_key.aligned(counts)) == list(truth)


def test_polished_does_not_lower_the_score_and_keeps_given_values():
    model = latin()
    rng = np.random.default_rng(3)
    rows = np.stack([rng.integers(0, 5, 400), rng.integers(5, 12, 400)], axis=1)
    fixed = np.array([0, 3, 6, 9, 12] + [-1] * 7)
    stream = additive_key.Stream([rows], np.full(12, additive_key.FREE), fixed)
    start = stream.random_key(rng)
    budget = many_to_one.Budget(restarts=1, heats=5, moves=5, hot=3.0, cold=0.3, kicks=3, kick=2, sweeps=10)
    found = section_key.polished(stream, start, model, budget, rng)
    assert found.score >= stream.score(start, model) - 1e-6
    assert list(found.key.theta[:5]) == [0, 3, 6, 9, 12]
