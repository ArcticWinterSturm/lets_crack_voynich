import numpy as np

from box.battery import many_to_one
from box.plaintext import folded17


def homophonic(letters: np.ndarray, per_letter: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    truth = np.repeat(np.arange(folded17.SIZE), per_letter)
    symbols = letters * per_letter + rng.integers(0, per_letter, len(letters))
    return symbols, truth


def test_fold_keeps_seventeen_letters_and_drops_h():
    assert folded17.unfold(folded17.fold("Quod Jhesus vixit, zykw!")) == "cuodiesusuisitsicu"
    assert len(folded17.LETTERS) == 17 and "h" not in folded17.LETTERS and set("aeiou") <= set(folded17.LETTERS)


def test_padded_trigram_scores_a_chain_as_unigram_bigram_trigram():
    model = folded17.trained("latin", folded17.held_out_text("latin"), 200_000)
    chain = folded17.fold("inhoclibro")
    by_hand = model.uni[chain[0]] + model.bi[chain[0], chain[1]]
    by_hand += sum(model.tri[a, b, c] for a, b, c in zip(chain, chain[1:], chain[2:]))
    assert abs(model.bits(chain) - by_hand) < 1e-9


def test_candidates_equal_the_full_score_of_every_moved_key():
    model = folded17.trained("latin", folded17.held_out_text("latin"), 200_000)
    rng = np.random.default_rng(3)
    symbols, _ = homophonic(folded17.plain("latin", 400), 2, rng)
    stream = many_to_one.Stream([symbols[:150], symbols[150:151], symbols[151:]], 34)
    key = rng.integers(0, 17, 34)
    base = stream.score(key, model)
    for symbol in (0, 5, 17, 33):
        gains = stream.candidates(key, symbol, model)
        for letter in range(17):
            moved = key.copy()
            moved[symbol] = letter
            assert abs(stream.score(moved, model) - base - gains[letter]) < 1e-6
            assert abs(stream.native_gain(key, symbol, letter, model) - gains[letter]) < 1e-6


def test_the_native_climb_never_lowers_the_score_and_keeps_unseen_symbols():
    model = folded17.trained("latin", folded17.held_out_text("latin"), 200_000)
    rng = np.random.default_rng(5)
    symbols, _ = homophonic(folded17.plain("latin", 300), 2, rng)
    stream = many_to_one.Stream([symbols[:100], symbols[100:]], 36)
    key = rng.integers(0, 17, 36)
    climbed = stream.climb(key, model, rng, np.zeros(0), 0, 30)
    assert stream.score(climbed, model) >= stream.score(key, model)
    assert climbed[34] == key[34] and climbed[35] == key[35]
    assert all(stream.candidates(climbed, symbol, model).max() < 1e-6 for symbol in range(34))


def test_an_empty_stream_is_searched_without_a_letter():
    model = folded17.trained("latin", folded17.held_out_text("latin"), 200_000)
    found = many_to_one.search(many_to_one.Stream([], 5), model, many_to_one.Budget(), np.random.default_rng(1))
    assert found.letters == 0 and len(found.key) == 5


def test_chains_do_not_share_context():
    model = folded17.trained("latin", folded17.held_out_text("latin"), 200_000)
    letters = folded17.plain("latin", 60)
    key = np.arange(17)
    whole = many_to_one.Stream([letters[:30], letters[30:]], 17).language_bits(key, model)
    assert abs(whole - model.bits(letters[:30]) - model.bits(letters[30:])) < 1e-9


def test_planted_homophones_come_back_and_read_the_held_out_part():
    model = folded17.trained("latin", folded17.held_out_text("latin"), 200_000)
    rng = np.random.default_rng(1)
    letters = folded17.plain("latin", 2600)
    symbols, truth = homophonic(letters, 2, rng)
    found = many_to_one.search(many_to_one.Stream([symbols[:2000]], 34), model, many_to_one.Budget(restarts=2), rng)
    assert (found.key == truth).mean() > 0.9
    read = many_to_one.apply(found.key, [symbols[2000:]])
    assert (read[0] == letters[2000:]).mean() > 0.9
    assert many_to_one.order_gain(read, model) > 0.4
    shuffled = many_to_one.apply(found.key, [rng.permutation(symbols[2000:])])
    assert many_to_one.order_gain(shuffled, model) < 0.1


def test_apply_leaves_out_symbols_the_key_does_not_have():
    read = many_to_one.apply(np.array([4, 2]), [np.array([0, -1, 1, -1])])
    assert read[0].tolist() == [4, 2]
