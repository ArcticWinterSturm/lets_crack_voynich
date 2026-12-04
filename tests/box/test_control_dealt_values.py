"""
box.control.dealt_values: every null keeps the values of a group inside its unit, what is held does not change, a
seed gives the same draw, every draw says how much it moved; and the lesson of I414 on a planted text.
"""

import collections

import numpy as np
import pytest

from box.control import dealt_values

STEMS = 5
HELD_SETS = {
    **dealt_values.HELD,
    "place and seam": ("place", "seam"),
}


def planted(seed: int, pages: int = 6, lines: int = 30, length: int = 8) -> tuple[dealt_values.Words, np.ndarray]:
    """
    A text of random stems where the value of a word is the parity of the stem AFTER it in the line; the last word
    of a line draws its value.
    """
    rng = np.random.default_rng(seed)
    stems, page_of, line_of, paragraph_of = [], [], [], []
    for page in range(pages):
        for line in range(lines):
            size = int(rng.integers(2, length + 1))
            stems += rng.integers(0, STEMS, size).tolist()
            page_of += [page] * size
            line_of += [line] * size
            paragraph_of += [line // 7] * size
    words = dealt_values.Words.of(stems, page_of, line_of, paragraph_of)
    value = np.where(words.after >= 0, words.after % 2, rng.integers(0, 2, len(stems)))
    return words, value


def held_columns(words: dealt_values.Words, held: tuple) -> tuple:
    seam = np.where(words.last, -1, np.concatenate([words.key[1:], [0]]) % 3)
    return tuple(seam if name == "seam" else name for name in held)


def cells(*columns: np.ndarray) -> collections.Counter:
    return collections.Counter(zip(*(column.tolist() for column in columns)))


def agreement_with_after(words: dealt_values.Words, value: np.ndarray) -> float:
    """The share of words whose value is the commonest value of the words with their stem and their stem after."""
    seen = cells(words.key, words.after, value)
    best = collections.defaultdict(int)
    for (key, after, _), count in seen.items():
        best[key, after] = max(best[key, after], count)
    return sum(best.values()) / len(value)


@pytest.mark.parametrize("within", dealt_values.UNITS)
@pytest.mark.parametrize("held", HELD_SETS)
@pytest.mark.parametrize("draw", [dealt_values.dealt, dealt_values.turned])
def test_a_dealing_keeps_the_values_of_every_group_in_its_unit_and_what_is_held(within, held, draw):
    words, value = planted(1)
    columns = held_columns(words, HELD_SETS[held])
    group = dealt_values.groups(words, within, columns)
    found = draw(group, np.random.default_rng(2))
    unit = getattr(words, within)

    assert sorted(found.source.tolist()) == list(range(len(value)))
    assert cells(unit, words.key, found.of(value)) == cells(unit, words.key, value)
    assert cells(group, found.of(value)) == cells(group, value)
    for column in columns:
        column = getattr(words, column) if isinstance(column, str) else column
        assert (column[found.source] == column).all()
    assert (words.key[found.source] == words.key).all()
    assert (unit[found.source] == unit).all()


@pytest.mark.parametrize("draw", [dealt_values.dealt, dealt_values.turned])
def test_a_seed_gives_the_same_draw_and_another_seed_another(draw):
    words, _ = planted(1)
    group = dealt_values.groups(words, held=("after",))

    first, again, other = (draw(group, np.random.default_rng(seed)).source for seed in (3, 3, 4))
    assert (first == again).all()
    assert (first != other).any()


def test_a_draw_says_how_much_it_moved():
    words, value = planted(1)
    loose = dealt_values.groups(words)
    tight = dealt_values.groups(words, held=("before", "after"))
    alone = np.arange(len(value))

    assert dealt_values.dealt(alone, np.random.default_rng(5)).moved == 0.0
    assert dealt_values.movable(alone) == 0.0
    for group in (loose, tight):
        found = dealt_values.dealt(group, np.random.default_rng(5))
        assert found.moved == pytest.approx((found.source != alone).mean())
        assert 0.0 < found.changed(value) <= found.moved <= dealt_values.movable(group) <= 1.0
    assert dealt_values.movable(tight) < dealt_values.movable(loose)


def test_turned_keeps_the_order_of_the_words_of_a_group():
    group = np.array([0, 1, 0, 0, 1, 0, 2])
    found = dealt_values.turned(group, np.random.default_rng(6))

    for number in range(3):
        members = np.flatnonzero(group == number)
        taken = found.source[members].tolist()
        start = members.tolist().index(taken[0])
        assert taken == (members.tolist() * 2)[start : start + len(members)]


def test_shifted_breaks_keep_the_words_the_pages_and_the_lengths_of_the_lines():
    words, _ = planted(1)
    found = dealt_values.shifted_breaks(words, np.random.default_rng(7))
    again = dealt_values.shifted_breaks(words, np.random.default_rng(7))
    shifted = found.over(words)

    assert (shifted.key == words.key).all() and (shifted.page == words.page).all()
    assert (found.line == again.line).all() and (found.paragraph == again.paragraph).all()
    assert (found.line != words.line).any()
    assert 0.0 < found.moved <= 1.0
    assert found.moved == pytest.approx(
        (
            (shifted.first != words.first)
            | (
                dealt_values.opens_of(shifted.paragraph, words.page)
                != dealt_values.opens_of(words.paragraph, words.page)
            )
        ).mean()
    )
    for page in np.unique(words.page):
        on_page = words.page == page
        assert len(set(found.line[on_page].tolist()) & set(found.line[~on_page].tolist())) == 0
        was = sorted(np.bincount(words.line[on_page])[np.unique(words.line[on_page])].tolist())
        now = sorted(np.bincount(found.line[on_page])[np.unique(found.line[on_page])].tolist())
        assert sum(was) == sum(now)
        assert len(now) - len(was) in (0, 1)


def test_groups_refuse_an_unknown_unit_and_an_unknown_held_name():
    words, _ = planted(1)
    with pytest.raises(ValueError, match="dealt within"):
        dealt_values.groups(words, "quire")
    with pytest.raises(ValueError, match="held"):
        dealt_values.groups(words, held=("seam",))


def test_a_value_that_goes_with_the_stem_after_is_reported_by_the_null_holding_only_the_stem_before():
    words, value = planted(8)
    real = agreement_with_after(words, value)
    p = {}
    for name in ("a", "s", "n", "sn"):
        group = dealt_values.groups(words, held=dealt_values.HELD[name])
        rng = np.random.default_rng(9)
        nulls = [agreement_with_after(words, dealt_values.dealt(group, rng).of(value)) for _ in range(99)]
        p[name] = dealt_values.p_value(real, nulls)

    assert p["a"] == 0.01
    assert p["s"] == 0.01
    assert p["n"] == 1.0
    assert p["sn"] == 1.0
