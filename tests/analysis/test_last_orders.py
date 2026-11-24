"""last_orders: a text planted under seen turns stands on the rows place + turn, its true table reads it back, the null keeps a word with its symbols."""

from __future__ import annotations

import collections

import numpy as np
import pytest

from analysis.slovo import last_orders as family
from analysis.slovo import state_more as more
from analysis.slovo import move_reader as one_disc
from analysis.slovo import autokey_orders as orders

PLACES = family.PLACES
RULE = "ends_y.last.line.5"


@pytest.fixture(scope="module")
def text() -> family.Written:
    return family.Written.of("core")


@pytest.fixture(scope="module")
def plant(text: family.Written) -> tuple[one_disc.Lines, np.ndarray, np.ndarray]:
    order = orders.by_key()["a000"]
    turns = more.turns_of(text.words, RULE)
    places = orders.plain_places(order, text.size)
    return family.planted(text.lines, text.kinds, turns, places, np.random.default_rng(0)), turns, places


def test_a_planted_text_has_the_shape_and_the_kinds_of_the_text(text, plant):
    lines, _, _ = plant

    assert [[len(word) for word in line] for line in lines] == [[len(word) for word in line] for line in text.lines]
    for line, own in zip(lines, text.lines):
        for word, own_word in zip(line, own):
            assert [text.kinds[symbol] for symbol in word] == [text.kinds[symbol] for symbol in own_word]


def test_a_planted_symbol_stands_on_one_row_place_plus_turn(text, plant):
    lines, turns, places = plant
    symbols, there = one_disc.padded(lines)
    rows: dict[int, set[int]] = collections.defaultdict(set)
    for symbol, row in zip(symbols[there].tolist(), ((places + turns[there]) % PLACES).tolist()):
        rows[symbol].add(row)

    assert set(np.unique(turns[there]).tolist()) == {0, 5}
    assert all(len(own) == 1 for own in rows.values())


def test_the_true_table_reads_the_planted_places_back(text, plant):
    lines, turns, places = plant
    uni, chain = orders.order_language(orders.by_key()["a000"])
    symbols, there = one_disc.padded(lines)
    counts = np.full((PLACES, len(text.kinds)), family.SMOOTHING)
    np.add.at(counts, ((places + turns[there]) % PLACES, symbols[there]), 1.0)
    table = family.disc_reader.by_kind(counts, text.kinds)
    posterior = family.sweep.read(symbols, there, turns, table, uni, chain, family.NO_AUTOKEY, family.TURNED)[1]

    assert family.letters_back(posterior.argmax(-1), lines, places) > 0.95
    assert family.true_level(lines, text.kinds, turns, places, uni, chain) > -5.2


def test_the_true_table_reads_worse_under_another_order(text, plant):
    lines, turns, places = plant
    right = family.true_level(lines, text.kinds, turns, places, *orders.order_language(orders.by_key()["a000"]))
    vowels_first = next(order for order in orders.orders() if order.axis == "c" and order.language == "latin")
    wrong = family.true_level(lines, text.kinds, turns, places, *orders.order_language(vowels_first))

    assert right > wrong + 0.5


def test_the_null_keeps_a_word_with_its_symbols(text):
    mixed = family.reordered(text, np.random.default_rng(1))
    moved = 0
    for words, lines, own_words, own_lines in zip(mixed.words, mixed.lines, text.words, text.lines):
        held = collections.Counter(zip((word.signs for word in own_words), own_lines))
        assert collections.Counter(zip((word.signs for word in words), lines)) == held
        moved += [word.signs for word in words] != [word.signs for word in own_words]

    assert moved > len(text.lines) // 2
    assert mixed.size == text.size


def test_the_rivals_are_other_orders_of_the_list():
    order = orders.by_key()["a000"]
    rivals = family.rivals_of(order)

    assert len({rival.key for rival in rivals}) == family.RIVALS
    assert order.key not in {rival.key for rival in rivals}


def test_the_size_counts_rules_cuts_and_orders():
    told = family.describe_size()
    count = len(family.FAMILY_FEATURES) * (PLACES - 1) * len(family.CUTS) * len(orders.orders())

    assert f"= {count} members" in told
