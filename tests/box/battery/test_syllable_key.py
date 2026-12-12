import functools

import numpy as np
import pytest

from box.battery import syllable_key
from box.plaintext import folded17

TEXT = "inprincipiocreauitdeuscelumetterramterraautemeratinanisetuacua"


@functools.cache
def small() -> syllable_key.Model:
    """A model of Latin from 200 000 letters, the syllables that cover 0.9."""
    return syllable_key.trained("latin", True, 0.9, 200_000)


def planted(model: syllable_key.Model, count: int, per: int, rng: np.random.Generator):
    """
    `count` syllables of the held-out Latin, each written by one of `per` homophones of its own; a syllable the
    model does not have breaks the chain.
    """
    plain = model.ids(syllable_key.plain("latin", True, count))
    symbols = plain * per + rng.integers(0, per, len(plain))
    whole = syllable_key.Stream((symbols[:, None],), ((len(model.syllables) + 1) * per,))
    known = np.repeat(np.arange(len(model.syllables) + 1) != model.other, per)
    return whole.only([known]), np.repeat(np.arange(len(model.syllables) + 1), per)


@pytest.mark.parametrize("text", [TEXT, "abstractus", "patria", "dns", "a", "strata", ""])
def test_the_syllables_put_together_are_the_text(text):
    assert "".join(syllable_key.cut(text)) == text


def test_the_longest_legal_onset_goes_to_the_next_syllable():
    assert syllable_key.cut("instrumentum") == ["ins", "tru", "men", "tum"]
    assert syllable_key.cut("patria") == ["pa", "tri", "a"]
    assert syllable_key.cut("terra") == ["ter", "ra"]
    assert syllable_key.cut("strata") == ["stra", "ta"]
    assert syllable_key.cut("dns") == ["dns"]


def test_every_syllable_but_a_text_without_vowels_has_one_vowel():
    for syllable in syllable_key.cut(TEXT):
        assert sum(letter in syllable_key.VOWELS for letter in syllable) == 1


def test_a_syllable_is_its_onset_and_its_rhyme():
    assert syllable_key.parts("tru") == ("tr", "u")
    assert syllable_key.parts("ins") == ("", "ins")
    assert syllable_key.parts("dns") == ("dns", "")


def test_word_by_word_no_syllable_runs_over_a_space():
    assert syllable_key.cut_words(["et", "acua"], across=True) == ["e", "ta", "cu", "a"]
    assert syllable_key.cut_words(["et", "acua"], across=False) == ["et", "a", "cu", "a"]


def test_the_model_is_a_distribution_over_its_syllables_and_other():
    model = small()
    kinds = 2.0 ** -(model.uni[model.other] - np.log2(1.0))
    assert len(model.syllables) < 400
    named = np.exp2(model.bi[:, : model.other].astype(np.float64)).sum(axis=1)
    assert np.all(named < 1.0)
    assert np.all(named > 0.5)
    assert kinds > 1.0
    assert model.ids(["ta", "no such"]).tolist() == [model.index["ta"], model.other]


def test_the_lettered_model_sums_to_one_and_has_no_learned_pairs():
    model = small()
    lettered = syllable_key.lettered(model, folded17.trained("latin", folded17.held_out_text("latin"), 200_000))
    size = model.other
    total = np.exp2(lettered.bi[:size, :size].astype(np.float64)).sum(axis=1) + np.exp2(lettered.bi[:size, size])
    assert np.allclose(total, total[0], atol=0.02)
    same_end = [at for at, s in enumerate(model.syllables) if s.endswith("is") and len(s) == 3]
    assert len(same_end) >= 2
    assert np.allclose(lettered.bi[same_end[0], :size], lettered.bi[same_end[1], :size])


def test_the_structured_layout_puts_an_onset_and_a_rhyme_together():
    model = small()
    layout = syllable_key.structured(model)
    onsets, rhymes = layout.names
    assert "" in onsets
    assert "tr" in onsets
    assert {"a", "us", "um"} <= set(rhymes)
    assert model.syllables[layout.table[onsets.index("t"), rhymes.index("um")]] == "tum"
    assert (layout.table == model.other).any()
    for at, syllable in enumerate(model.syllables):
        onset, rhyme = syllable_key.parts(syllable)
        assert layout.table[onsets.index(onset), rhymes.index(rhyme)] == at


@pytest.mark.parametrize("kind", ["catalogue", "structured"])
def test_the_gain_of_a_move_is_the_difference_of_the_full_scores(kind):
    model = small()
    rng = np.random.default_rng(5)
    layout = syllable_key.catalogue(model) if kind == "catalogue" else syllable_key.structured(model)
    sizes = tuple(12 for _ in layout.values)
    chains = tuple(np.stack([rng.integers(0, size, n) for size in sizes], axis=1) for n in (40, 1, 25))
    stream = syllable_key.Stream(chains, sizes)
    key = [rng.integers(0, values, size) for values, size in zip(layout.values, sizes)]
    walk = syllable_key.Walk(stream, model, layout, key)
    base = syllable_key.score(stream, key, model, layout)
    for g in range(len(sizes)):
        for symbol in (0, 5, 11):
            gains = walk.gains(g, symbol)
            for value in rng.integers(0, layout.values[g], 6):
                moved = [chosen.copy() for chosen in key]
                moved[g][symbol] = value
                full = syllable_key.score(stream, moved, model, layout) - base
                assert gains[value] - gains[key[g][symbol]] == pytest.approx(full, abs=1e-3)


def test_a_stream_cut_to_its_commonest_symbols_breaks_the_chain_there():
    chain = np.array([[0], [1], [2], [0], [0], [2], [1]])
    stream = syllable_key.Stream((chain,), (3,))
    kept = stream.only([np.array([True, True, False])])
    assert [part[:, 0].tolist() for part in kept.chains] == [[0, 1], [0, 0], [1]]
    assert stream.before.tolist() == [-1, 0, 1, 2, 3, 4, 5]
    assert stream.after.tolist() == [1, 2, 3, 4, 5, 6, -1]


def test_a_planted_catalogue_comes_back():
    model = syllable_key.trained("latin", True, 0.9, most=100)
    stream, truth = planted(model, 5000, 2, np.random.default_rng(7))
    layout = syllable_key.catalogue(model)
    budget = syllable_key.Budget(restarts=2, heats=60)
    found = syllable_key.search(stream, model, layout, budget, np.random.default_rng(8))
    symbols = stream.tokens[:, 0]
    assert (found.key[0][symbols] == truth[symbols]).mean() > 0.9
    assert syllable_key.order_gain(stream, found.key, model, layout) > 0.3


def test_a_structured_key_goes_through_a_catalogue_of_its_commonest_pairs():
    model = syllable_key.trained("latin", True, 0.9, most=100)
    layout = syllable_key.structured(model)
    rng = np.random.default_rng(9)
    plain = model.ids(syllable_key.plain("latin", True, 3000))
    plain = plain[plain != model.other]
    onsets, rhymes = np.nonzero(layout.table[..., None] == plain)[:2]
    order = np.argsort(np.nonzero(layout.table[..., None] == plain)[2])
    tokens = np.stack([onsets[order] * 2 + rng.integers(0, 2, len(plain)), rhymes[order]], axis=1)
    stream = syllable_key.Stream((tokens,), (layout.values[0] * 2, layout.values[1]))
    truth = [np.repeat(np.arange(layout.values[0]), 2), np.arange(layout.values[1])]
    assert syllable_key.read(tokens, truth, layout).tolist() == plain.tolist()

    budget = syllable_key.Budget(heats=40, warm_heats=20, top=80)
    found = syllable_key.search(stream, model, layout, budget, rng)
    random_key = [rng.integers(0, values, size) for values, size in zip(layout.values, stream.sizes)]
    assert found.score > syllable_key.score(stream, random_key, model, layout) + 1000
    assert all((key[counts > 0] >= 0).all() for key, counts in zip(found.key, stream.counts))
    assert all((key[counts == 0] == -1).all() for key, counts in zip(found.key, stream.counts))


def test_a_read_chain_gives_no_letters_where_a_symbol_has_no_value():
    model = small()
    layout = syllable_key.catalogue(model)
    key = (np.array([model.index["ta"], -1, model.index["tum"]]),)
    ids = syllable_key.apply(key, np.array([[0], [1], [2]]), model, layout)
    assert ids.tolist() == [model.index["ta"], -1, model.index["tum"]]
    letters = syllable_key.letters_of(ids, model)
    assert [folded17.unfold(chain) for chain in letters] == ["ta", "", "tum"]
