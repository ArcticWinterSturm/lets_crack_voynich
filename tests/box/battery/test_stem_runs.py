import numpy as np
import pytest

from box.battery import stem_runs
from box.battery import edit_digits


def stem_of(word: str) -> tuple[str, ...]:
    return edit_digits.stem(tuple(word.split()))


def test_row_places_follow_the_row_of_ring_two_and_p_stands_with_f():
    places = stem_runs.row_places()
    assert [places[sign] for sign in ("o", "l", "d", "r", "k", "t", "y", "e")] == [0, 1, 2, 3, 6, 10, 14, 15]
    assert places["p"] == places["f"] == 8
    assert "ch" not in places and "aiin" not in places


def test_anchor_rules_pick_the_tall_the_first_and_the_last_sign_of_the_stem():
    babble = stem_of("q o k e e d y")
    assert babble == ("k", "y")
    assert stem_runs.anchor(babble, "tall") == stem_runs.anchor(babble, "first") == 6
    assert stem_runs.anchor(babble, "last") == 14
    late_tall = stem_of("l k e e d y")
    assert stem_runs.anchor(late_tall, "tall") == 6
    assert stem_runs.anchor(late_tall, "first") == 1
    assert stem_runs.anchor(stem_of("ch e d y"), "tall") == 14
    with pytest.raises(ValueError):
        stem_runs.anchor(babble, "middle")


def test_a_stem_with_no_sign_of_the_row_is_bare():
    assert stem_runs.anchor(("ch", "al"), "tall") == stem_runs.BARE
    assert stem_runs.anchor(("ar",), "last") == stem_runs.BARE


def test_runs_cut_at_a_new_anchor_at_a_bare_word_and_at_the_longest_length():
    anchors = [6, 6, 6, 10, stem_runs.BARE, stem_runs.BARE, 6]
    assert stem_runs.runs(anchors) == [(0, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
    assert stem_runs.runs([6] * 5, longest=2) == [(0, 2), (2, 4), (4, 5)]
    assert stem_runs.runs([]) == []
    with pytest.raises(ValueError):
        stem_runs.runs([6], longest=0)


def test_shares_count_pairs_inside_segments_only():
    segments = [[6, 6, 10], [10, 10], [stem_runs.BARE, stem_runs.BARE]]
    assert stem_runs.same_share(segments) == pytest.approx(2 / 4)
    shares = stem_runs.length_shares(segments, 3)
    assert shares == pytest.approx(np.array([3, 4, 0]) / 7)
    assert stem_runs.length_shares([[6] * 5], 3) == pytest.approx([0, 0, 1])
