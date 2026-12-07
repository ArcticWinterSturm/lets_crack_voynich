import numpy as np
import pytest

from box.battery import edit_digits


def units(word: str) -> tuple[str, ...]:
    return tuple(word.split())


def test_stem_and_edit_of_the_babbling_words():
    assert edit_digits.stem(units("q o k e e d y")) == ("k", "y")
    assert edit_digits.edit(units("q o k e e d y")) == edit_digits.Edit("qo", 2, "dy")
    assert edit_digits.stem(units("o t e y")) == edit_digits.stem(units("o t e e d y")) == ("t", "y")
    assert edit_digits.edit(units("o k e d y")) == edit_digits.Edit("o", 1, "dy")
    assert edit_digits.edit(units("q o k aiin")) == edit_digits.Edit("qo", 0, "aiin")
    assert edit_digits.stem(units("d aiin")) == ("d", "ain")
    assert edit_digits.edit(units("ch e e e e y")).e == edit_digits.E_CAP
    assert edit_digits.edit(units("q o l")) == edit_digits.Edit("", 0, "")


def test_balanced_bins_take_the_most_even_cut_and_keep_the_order_of_e():
    free = dict(edit_digits.balanced_bins({"": 50, "y": 30, "dy": 25, "ain": 5}, 2, ordered=False))
    assert free[""] == free["ain"] != free["y"] == free["dy"]
    kept = dict(edit_digits.balanced_bins({0: 10, 1: 45, 2: 40, 3: 5}, 2, ordered=True))
    assert [kept[value] for value in range(4)] == [0, 0, 1, 1]
    with pytest.raises(ValueError):
        edit_digits.balanced_bins({"": 1}, 2, ordered=False)


def some_edits() -> list[edit_digits.Edit]:
    rng = np.random.default_rng(5)
    prefixes = rng.choice(["", "o", "qo", "y"], 600, p=[0.6, 0.2, 0.15, 0.05])
    endings = rng.choice(["", "y", "dy", "ain", "aiin"], 600, p=[0.35, 0.25, 0.25, 0.1, 0.05])
    return [
        edit_digits.Edit(str(a), int(b), str(c))
        for a, b, c in zip(prefixes, rng.choice(4, 600, p=[0.5, 0.3, 0.15, 0.05]), endings)
    ]


def test_views_give_digits_of_their_states_and_all_states_are_used():
    edits = some_edits()
    found = edit_digits.views(edits)
    assert tuple(found) == edit_digits.VIEWS
    assert [found[name].size for name in edit_digits.VIEWS] == [16, 36, 64, 27, 27, 27, 27, 16, 16, 16]
    for view in found.values():
        assert set(view.digits(edits).tolist()) == set(range(view.states))
        assert view.name in view.rule()


def test_sum_view_is_the_sum_of_the_three_single_views_mod_3():
    edits = some_edits()
    found = edit_digits.views(edits)
    by_hand = sum(found[name].digits(edits) for name in ("k3prefix", "k3e", "k3ending")) % 3
    assert (found["k3sum"].digits(edits) == by_hand).all()


def test_grouped_starts_at_the_phase_in_every_segment_and_counts_what_is_left():
    segments = [np.array([1, 2, 0, 1, 1]), np.array([2]), np.array([0, 1, 2, 2])]
    symbols, left = edit_digits.grouped(segments, 2, 3, 0)
    assert symbols.tolist() == [5, 1, 1, 8] and left == 2
    symbols, left = edit_digits.grouped(segments, 2, 3, 1)
    assert symbols.tolist() == [6, 4, 5] and left == 4
    assert [edit_digits.digits_of(symbol, 2, 3) for symbol in (5, 1, 8)] == [(1, 2), (0, 1), (2, 2)]
    with pytest.raises(ValueError):
        edit_digits.grouped(segments, 2, 3, 2)
