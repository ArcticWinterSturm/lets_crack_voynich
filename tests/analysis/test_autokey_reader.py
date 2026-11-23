"""autokey_reader: the sums against every path counted out, the starts, the language on the row, a planted text read back."""

from __future__ import annotations

import itertools

import numpy as np
import pytest

from analysis.slovo import autokey_reader as reader

PLACES = reader.PLACES


def test_the_sums_are_those_of_every_path_counted_out():
    rng = np.random.default_rng(3)
    lines = [[(0, 2), (1,)], [(3, 0)]]
    k = 5
    tables = rng.dirichlet(np.ones(4), (2, PLACES))
    uni = rng.dirichlet(np.ones(PLACES))
    chain = rng.dirichlet(np.ones(PLACES), PLACES)
    rows = reader.rows_of(k)

    value, counts, posterior = reader.forward_backward(reader.Text.of(lines), tables, rows, uni, chain, posterior=True)

    for start in range(2):
        total, expected = 0.0, np.zeros((PLACES, 4))
        line_values = []
        for line in reader.flat_symbols(lines):
            weights = {}
            for path in itertools.product(range(PLACES), repeat=len(line)):
                weight = uni[path[0]] * tables[start, path[0], line[0]]
                for at in range(1, len(line)):
                    weight *= chain[path[at - 1], path[at]] * tables[start, rows[path[at - 1], path[at]], line[at]]
                weights[path] = weight
            whole = sum(weights.values())
            line_values.append(np.log2(whole))
            for path, weight in weights.items():
                expected[path[0], line[0]] += weight / whole
                for at in range(1, len(line)):
                    expected[rows[path[at - 1], path[at]], line[at]] += weight / whole
        total = sum(line_values)
        assert value[start] == pytest.approx(total, abs=1e-4)
        assert counts[start] == pytest.approx(expected, abs=1e-5)
    assert posterior[:, 0, :3].sum(2) == pytest.approx(np.ones((2, 3)), abs=1e-5)


def test_the_starts_reach_a_level_with_the_chance_asked():
    assert reader.starts_needed(9 / 28) == 8
    assert reader.starts_needed(2 / 18) == 26
    assert reader.starts_needed(1.0) == 1
    assert (1 - 2 / 18) ** reader.starts_needed(2 / 18) <= 1 - reader.SURE


def test_a_language_lies_on_its_places_and_none_on_the_others():
    uni = np.array([1.0, 2.0, 3.0])
    pairs = np.array([[1.0, 1.0, 2.0], [3.0, 1.0, 0.0], [1.0, 1.0, 1.0]])

    first, chain = reader.places_language(uni, pairs, np.array([4, 0, 9]))

    assert first[[4, 0, 9]] == pytest.approx([1 / 6, 2 / 6, 3 / 6])
    assert first.sum() == pytest.approx(1.0)
    assert chain[0, 4] == pytest.approx(0.75) and chain[0, 9] == 0.0
    assert chain.sum(1) == pytest.approx(np.ones(PLACES))
    assert chain[:, [1, 2, 3]].sum() == 0.0


def test_a_planted_text_has_its_shape_and_one_row_a_symbol():
    lines = [[(0, 1), (2,)], [(3, 4, 5)]] * 20
    kinds = np.zeros(PLACES * 2, dtype=np.int64)
    places = np.random.default_rng(0).integers(PLACES, size=6 * 20)

    plant = reader.planted(lines, kinds, places, 3, np.random.default_rng(1))
    table = reader.true_table(plant, places, len(kinds), 3)

    assert [[len(word) for word in line] for line in plant] == [[len(word) for word in line] for line in lines]
    assert ((table > 0.5).sum(0) <= 1).all()


def test_the_words_of_a_line_change_order_and_stay_whole():
    lines = [[(0,), (1, 2), (3,)], [(4,), (5,)]]

    mixed = reader.shuffled(lines, np.random.default_rng(2))

    assert [sorted(line) for line in mixed] == [sorted(line) for line in lines]


def test_the_true_table_reads_a_planted_text_back():
    lines, kinds = reader.text_of("four", "core")
    size = sum(len(word) for line in lines for word in line)
    places = reader.latin17_places(size)
    plant = reader.planted(lines, kinds, places, 5, np.random.default_rng(4))
    uni, chain = reader.latin17_language()
    truth = reader.true_table(plant, places, len(kinds), 5)

    _, _, posterior = reader.forward_backward(
        reader.Text.of(plant), truth[None], reader.rows_of(5), uni, chain, posterior=True
    )

    assert (np.concatenate(reader.flat(posterior[0].argmax(-1), plant)) == places).mean() > 0.9
