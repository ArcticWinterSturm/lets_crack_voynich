import numpy as np

from box.control import section_nulls


def test_turned_keeps_the_words_of_every_parent_and_their_order():
    rng = np.random.default_rng(1)
    parents = [[30, 12, 25], [40], [8, 8, 8, 8]]
    source = section_nulls.turned(parents, rng)
    assert sorted(source) == list(range(139))
    assert sorted(source[:67]) == list(range(67))
    assert list(source[67:107]) == list(range(67, 107))
    steps = np.diff(source[:67])
    assert (steps == 1).sum() == 65


def test_turn_is_never_the_text_again():
    rng = np.random.default_rng(2)
    for _ in range(50):
        turn = section_nulls.turn_of([20, 20], rng)
        assert section_nulls.purity([20, 20], turn) <= section_nulls.PURE
        assert turn not in (0, 20)
    assert section_nulls.purity([20, 20], 20) == 1.0
    assert section_nulls.purity([20, 20], 10) == 0.5


def test_turn_takes_the_least_pure_when_none_is_low():
    rng = np.random.default_rng(3)
    sizes = [50, 2]
    lowest = min(section_nulls.purity(sizes, turn) for turn in range(1, 52))
    assert lowest > section_nulls.PURE
    assert section_nulls.purity(sizes, section_nulls.turn_of(sizes, rng)) == lowest


def test_one_section_stays():
    assert section_nulls.turn_of([17], np.random.default_rng(4)) == 0


def test_dealt_is_a_new_order_of_the_sections():
    assert sorted(section_nulls.dealt(9, np.random.default_rng(5))) == list(range(9))
