import numpy as np
import pytest

from box.battery import models
from box.battery import decrypt
from box.plaintext import latin17


def test_the_solver_returns_latin_written_by_a_substitution():
    reading, truth = decrypt.latin_plant(0)
    solution = decrypt.solve(reading)
    assert decrypt.letters_back(reading, solution, truth) >= 0.95


def test_the_battery_finds_the_plant_and_not_the_noise():
    reading, _ = decrypt.latin_plant(1)
    found = decrypt.measure(reading, null_draws=3)
    assert found.measured["C_latin"].z > 5
    assert found.measured["d2"].gain > 0.3
    assert found.measured["E_covered"].gain > 0.2
    rng = np.random.default_rng(7)
    noise = decrypt.Reading([[tuple(int(x) for x in rng.integers(0, 17, len(w))) for w in s] for s in reading.sections])
    null = decrypt.measure(noise, null_draws=3)
    assert null.measured["C_latin"].gain < 0.5
    assert null.measured["d2"].gain < 0.15


def test_the_reference_alphabet_reads_latin_laid_from_its_start():
    """
    Latin laid on the row from place 4 (class k at place k + 4): test A lays Latin from start 4, and the language
    by z against the nulls is Latin (the raw ratio is not: a small sharp model wins it, I258).
    """
    lang = models.languages17()
    reading = decrypt.Reading([[tuple((x + 4) % 17 for x in w) for w in decrypt.latin_words(500)]])
    values, ways = decrypt.languages(reading)
    assert int(ways[0, lang.index("latin")]) == 4
    found = decrypt.measure(reading, null_draws=6, restarts=1, kicks=0)
    assert found.best_language == "latin"


def test_isomorphs_and_repeats():
    assert decrypt.isomorph((5, 2, 2, 9)) == (0, 1, 1, 2)
    assert decrypt.repeats((5, 2, 2, 9)) == (2, 1, 1)


def test_split_forms_prefers_forms():
    bits = {"et": -5.0, "in": -5.0, "hoc": -8.0}
    value, words = decrypt.split_forms("inhocet", bits)
    assert words == ["in", "hoc", "et"]
    assert value == pytest.approx(-18.0)


def test_dealt_keeps_lengths_slips_and_places():
    reading = decrypt.Reading([[(1, 2, 3), None, (4, 4)], [(5,)]])
    dealt = reading.dealt(np.random.default_rng(0))
    assert [None if w is None else len(w) for w in dealt.sections[0]] == [3, None, 2]
    assert sorted(x for w in dealt.sections[0] if w for x in w) == [1, 2, 3, 4, 4]
    assert dealt.sections[1] == [(5,)]


def test_words_dealt_whole_keep_every_word_and_every_slip():
    reading = decrypt.Reading([[(1, 2), None, (3,), (4, 5, 6)], [(7,), (8, 9), (10, 11)]])
    null = reading.null("words", np.random.default_rng(1))

    for words, dealt in zip(reading.sections, null.sections):
        assert [w is None for w in words] == [w is None for w in dealt]
        assert sorted(w for w in words if w) == sorted(w for w in dealt if w)
    assert null.sections != reading.sections
    with pytest.raises(ValueError):
        reading.null("atoms", np.random.default_rng(1))


def test_inside_keeps_every_word_as_a_heap_of_places_where_it_stands():
    reading = decrypt.Reading([[(1, 2, 3, 4, 5, 6), None, (7, 8), ()], [(9, 9, 10, 11, 12)]])
    null = reading.null("inside", np.random.default_rng(0))

    for words, shuffled in zip(reading.sections, null.sections):
        assert [w if w is None else sorted(w) for w in words] == [w if w is None else sorted(w) for w in shuffled]
    assert null.sections != reading.sections


def test_chain_keeps_lengths_and_slips_and_draws_only_pairs_the_reading_has():
    plant, _ = decrypt.latin_plant(2)
    reading = decrypt.Reading([[*plant.sections[0][:10], None, *plant.sections[0][10:]], *plant.sections[1:]])
    firsts, inside, across = reading.pair_tables()
    null = reading.null("chain", np.random.default_rng(3))
    drawn_firsts, drawn_inside, drawn_across = null.pair_tables()

    for words, drawn in zip(reading.sections, null.sections):
        assert [w if w is None else len(w) for w in words] == [w if w is None else len(w) for w in drawn]
    assert len(firsts) == len(drawn_firsts) == 4 and set(drawn_firsts) <= set(firsts)
    assert all(set(after) <= set(inside[place]) for place, after in drawn_inside.items() if place in inside)
    assert all(set(after) <= set(across[place]) for place, after in drawn_across.items() if place in across)
    assert null.sections != reading.sections


def test_the_nulls_inside_and_chain_break_the_latin_words_that_words_dealt_whole_keep():
    """
    Latin word by word (a word of the reading is a Latin word): the share of its words that are Latin forms stays
    under the null `words` (that null cannot see such a cipher) and falls under `inside` and `chain`.
    """
    forms = {tuple(latin17.fold(form)) for form in models.latin().forms}
    reading = decrypt.Reading([decrypt.latin_words(3000)])

    def share_of_forms(one: decrypt.Reading) -> float:
        words = [w for w in one.words() if len(w) >= 4]
        return sum(w in forms for w in words) / len(words)

    rng = np.random.default_rng(4)
    own = share_of_forms(reading)
    assert own > 0.6
    assert share_of_forms(reading.null("words", rng)) == own
    assert share_of_forms(reading.null("inside", rng)) < own / 3
    assert share_of_forms(reading.null("chain", rng)) < own / 2


def test_the_battery_measures_against_every_null():
    reading = decrypt.Reading([decrypt.latin_words(200)])

    for null in decrypt.NULLS:
        found = decrypt.measure(reading, null_draws=2, restarts=1, kicks=0, shifts=False, null=null)
        assert len(found.measured["E_covered"].nulls) == 2


def test_latin_in_its_order_stands_over_its_words_dealt_whole_and_shuffled_latin_does_not():
    reading, _ = decrypt.latin_plant(1)
    found = decrypt.measure(reading, null_draws=3, null="words").measured["C_latin"]
    mixed = decrypt.measure(reading.dealt_words(np.random.default_rng(5)), null_draws=3, null="words").measured["C_latin"]

    assert found.gain > 0.05
    assert mixed.gain < found.gain / 2


def test_one_key_for_every_section_leaves_the_starts_of_the_row_alone():
    reading, _ = decrypt.latin_plant(1, shifts=(0, 0, 0))
    solution = decrypt.solve(reading, restarts=1, kicks=2, shifts=False)

    assert solution.shifts.tolist() == [0, 0, 0]
