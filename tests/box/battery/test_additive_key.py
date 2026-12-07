import numpy as np

from box.battery import many_to_one
from box.battery import additive_key
from box.plaintext import folded17

STEMS = 12
SHIFTS = 7


def model() -> folded17.Model:
    return folded17.trained("latin", folded17.held_out_text("latin"), 200_000)


def written(letters: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, additive_key.Key]:
    """Letters written by a planted key: per letter a random stem and the shift that reaches the letter from it."""
    theta = np.concatenate([rng.integers(0, 17, STEMS), rng.permutation(17)[:SHIFTS]])
    sigma = rng.permutation(17)
    place = np.argsort(sigma)[letters]
    rows = np.zeros((len(letters), 2), dtype=np.int64)
    for at, wanted in enumerate(place):
        stems = rng.permutation(STEMS)
        reach = {
            (int(theta[stem]) + int(theta[STEMS + shift])) % 17: (stem, STEMS + shift)
            for stem in stems
            for shift in range(SHIFTS)
        }
        rows[at] = reach[int(wanted)]
    return rows, additive_key.Key(theta, sigma)


def test_the_planted_key_reads_its_own_text():
    rng = np.random.default_rng(2)
    letters = folded17.plain("latin", 300)
    rows, key = written(letters, rng)
    assert (key.letters(rows) == letters).all()
    stream = additive_key.Stream([rows], np.full(STEMS + SHIFTS, additive_key.FREE))
    assert abs(stream.language_bits(key, model()) - model().bits(letters)) < 1e-9


def test_native_gains_equal_the_full_score_of_every_moved_key():
    rng = np.random.default_rng(3)
    rows, _ = written(folded17.plain("latin", 400), rng)
    stream = additive_key.Stream([rows[:150], rows[150:151], rows[151:]], np.full(STEMS + SHIFTS, additive_key.FREE))
    key = stream.random_key(rng)
    base = stream.score(key, model())
    for param in (0, 5, STEMS, STEMS + SHIFTS - 1):
        for value in range(17):
            theta = key.theta.copy()
            theta[param] = value
            moved = stream.score(additive_key.Key(theta, key.sigma), model())
            assert abs(stream.native_gain(key, model(), 0, param, value) - (moved - base)) < 1e-6
    for i, j in ((0, 1), (3, 16), (8, 9)):
        sigma = key.sigma.copy()
        sigma[[i, j]] = sigma[[j, i]]
        moved = stream.score(additive_key.Key(key.theta, sigma), model())
        assert abs(stream.native_gain(key, model(), 1, i, j) - (moved - base)) < 1e-6


def test_the_native_climb_never_lowers_the_score_and_stays_in_reach():
    rng = np.random.default_rng(5)
    rows, _ = written(folded17.plain("latin", 300), rng)
    spans = np.concatenate([np.full(STEMS, additive_key.FREE), np.full(SHIFTS, 3), [3]])
    stream = additive_key.Stream([rows[:100], rows[100:]], spans)
    key = stream.random_key(rng)
    assert stream.in_reach(key)
    climbed = stream.climb(key, model(), rng, np.zeros(0), 0, 30)
    assert stream.score(climbed, model()) >= stream.score(key, model())
    assert stream.in_reach(climbed)
    assert climbed.theta[-1] == key.theta[-1]
    assert sorted(climbed.sigma) == list(range(17))
    annealed = stream.climb(key, model(), rng, np.geomspace(6.0, 0.3, 20), 20, 30)
    assert stream.in_reach(annealed) and sorted(annealed.sigma) == list(range(17))


def test_an_empty_stream_is_searched_without_a_letter():
    stream = additive_key.Stream([], np.full(5, additive_key.FREE))
    found = additive_key.search(stream, model(), many_to_one.Budget(), np.random.default_rng(1))
    assert found.letters == 0 and len(found.key.theta) == 5


def test_chains_do_not_share_context():
    rng = np.random.default_rng(7)
    letters = folded17.plain("latin", 60)
    rows, key = written(letters, rng)
    whole = additive_key.Stream([rows[:30], rows[30:]], np.full(STEMS + SHIFTS, additive_key.FREE)).language_bits(
        key, model()
    )
    assert abs(whole - model().bits(letters[:30]) - model().bits(letters[30:])) < 1e-9


def test_a_planted_key_comes_back_and_reads_pairs_it_never_saw():
    rng = np.random.default_rng(1)
    letters = folded17.plain("latin", 2600)
    rows, _ = written(letters, rng)
    stream = additive_key.Stream([rows[:2000]], np.full(STEMS + SHIFTS, additive_key.FREE))
    found = additive_key.search(stream, model(), many_to_one.Budget(restarts=2), rng)
    read = additive_key.apply(found.key, [rows[2000:]])[0]
    assert (read == letters[2000:]).mean() > 0.9
    seen = {tuple(row) for row in rows[:2000]}
    fresh = np.array([tuple(row) not in seen for row in rows[2000:]])
    assert not fresh.any() or (read[fresh] == letters[2000:][fresh]).mean() > 0.9


def test_apply_marks_words_with_an_unseen_parameter():
    key = additive_key.Key(np.array([4, 2, 1]), np.arange(17)[::-1].copy())
    read = additive_key.apply(key, [np.array([[0, 1], [0, -1], [2, 2]]), np.zeros((0, 2), dtype=np.int64)])
    assert read[0].tolist() == [10, -1, 14] and len(read[1]) == 0


def test_the_fit_carries_the_letters_of_a_planted_key_to_every_word():
    rng = np.random.default_rng(4)
    rows, key = written(folded17.plain("latin", 1500), rng)
    stream = additive_key.Stream([rows], np.full(STEMS + SHIFTS, additive_key.FREE))
    wanted = stream.class_letters(key)
    fit = additive_key.fitted(stream, wanted, rng, 5000, 1)[0]
    assert additive_key.agreement(stream, fit, wanted) == stream.letters
    assert (stream.class_letters(fit) == wanted).all()
    hidden = wanted.copy()
    hidden[::3] = -1
    assert additive_key.agreement(stream, fit, hidden) == stream.counts[hidden >= 0].sum()


def test_free_letters_of_the_most_frequent_classes_only():
    rng = np.random.default_rng(6)
    rows, _ = written(folded17.plain("latin", 600), rng)
    stream = additive_key.Stream([rows[:300], rows[300:]], np.full(STEMS + SHIFTS, additive_key.FREE))
    wanted = additive_key.free_letters(stream, model(), many_to_one.Budget(restarts=1, heats=10), rng, 20)
    assert (wanted >= 0).sum() == 20
    assert stream.counts[wanted >= 0].min() >= stream.counts[wanted < 0].max()
    everything = additive_key.free_letters(stream, model(), many_to_one.Budget(restarts=1, heats=10), rng, None)
    assert (everything >= 0).all()


def test_frozen_parameters_and_the_alphabet_stay_where_they_are():
    rng = np.random.default_rng(8)
    rows, _ = written(folded17.plain("latin", 300), rng)
    stream = additive_key.Stream([rows], np.full(STEMS + SHIFTS, additive_key.FREE))
    key = stream.random_key(rng)
    frozen = np.arange(STEMS + SHIFTS) >= STEMS
    climbed = stream.climb(key, model(), rng, np.geomspace(6.0, 0.3, 10), 20, 30, frozen=frozen, swaps=False)
    assert (climbed.theta[frozen] == key.theta[frozen]).all()
    assert (climbed.sigma == key.sigma).all()
    assert (climbed.theta[~frozen] != key.theta[~frozen]).any()
    assert stream.score(climbed, model()) > stream.score(key, model())


def test_fixed_parameters_are_given_and_the_rest_comes_back():
    rng = np.random.default_rng(9)
    letters = folded17.plain("latin", 2600)
    rows, key = written(letters, rng)
    fixed = np.concatenate([key.theta[:STEMS], np.full(SHIFTS, -1)])
    stream = additive_key.Stream([rows[:2000]], np.full(STEMS + SHIFTS, additive_key.FREE), fixed)
    start = stream.random_key(rng)
    assert (start.theta[:STEMS] == key.theta[:STEMS]).all() and stream.in_reach(start)
    found = additive_key.search(stream, model(), many_to_one.Budget(restarts=2), rng, additive_key.Stages(fits=2000))
    assert (found.key.theta[:STEMS] == key.theta[:STEMS]).all()
    read = additive_key.apply(found.key, [rows[2000:]])[0]
    assert (read == letters[2000:]).mean() > 0.9
