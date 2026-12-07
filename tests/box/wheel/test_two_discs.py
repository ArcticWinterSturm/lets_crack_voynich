"""
box.wheel.two_discs: the inner disc set on a sign of the row, what lies on every spoke, the cipher and its reader.
"""

import sys
import collections
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))

from box.wheel import cut
from box.wheel import two_discs


@pytest.fixture(scope="module")
def drawn() -> two_discs.Discs:
    return two_discs.Discs.drawn()


def test_the_drawn_wheel_lies_on_its_spokes_as_the_table_of_the_wheel_says(drawn):
    standing = drawn.standing(0)

    assert standing.degrees == 0.0
    assert standing.row[53] == "d"
    qokar = standing.on_spoke(53)[1]
    assert "".join(qokar.signs) == "qokar" and qokar.signs[qokar.under] == "a"
    assert (qokar.row_before, qokar.row_after) == (
        2,
        2,
    ), "of the row, l d r lie under qokar: l d up to the spoke, d r from it"
    assert standing.on_spoke(53)[4] is None, "the spoke of d q4 falls between otodal and sheky on ring 4"
    oteeody = standing.on_spoke(61)[4]
    assert "".join(oteeody.signs) == "oteeody" and oteeody.signs[oteeody.under] == "d"
    assert standing.on_spoke(0)[3].piece("head.with") == "da" and standing.on_spoke(0)[3].piece("tail.without") == "iin"


def test_a_piece_is_cut_by_the_count_on_the_row_or_by_the_sign_under_the_spoke():
    lying = two_discs.Lying(1, 39, ("q", "o", "k", "a", "r"), under=3, row_before=2, row_after=2)

    assert lying.piece("whole") == "qokar"
    assert (lying.piece("head.row"), lying.piece("tail.row")) == ("qo", "ar")
    assert (lying.piece("head.with"), lying.piece("tail.with")) == ("qoka", "ar")
    assert (lying.piece("head.without"), lying.piece("tail.without")) == ("qok", "r")
    edge = two_discs.Lying(4, 2, ("l",), under=0, row_before=0, row_after=1)
    assert edge.piece("head.row") == "l", "the count on the row copies at least one sign"
    assert edge.piece("head.without") is None and edge.piece("tail.without") is None
    with pytest.raises(ValueError):
        lying.piece("middle")


def test_one_standing_writes_the_line_of_f66r_that_one_position_of_the_wheel_spells(drawn):
    """I290: qok of qokar (ring 1) and eeody / eody of oteeody (ring 4) over the d and r of the fourth quarter."""
    wanted = {"qokeeody", "qokeody"}
    found = collections.defaultdict(set)
    for turn in range(two_discs.PLACES):
        standing = drawn.standing(turn)
        for shape in (two_discs.Shape("head.without", "tail.with", 4), two_discs.Shape("head.row", "tail.row", 4)):
            for word in wanted & standing.table(shape).vocabulary():
                found[word].add((turn, standing.table(shape).places(word)))

    assert set(found) == wanted
    assert all(place in (53, 54) for hits in found.values() for _, places in hits for place in places)
    assert all(61 <= turn <= 66 for hits in found.values() for turn, _ in hits)


def test_the_table_writes_and_reads_back_the_same_letter(drawn):
    table = drawn.standing(12, "v3").table(two_discs.Shape("whole", "whole", 3))

    for letter in range(two_discs.LETTERS):
        for quarter in range(two_discs.QUARTERS):
            for word in table.write(letter, quarter):
                assert letter in table.read(word)
    assert table.read("no such word") == frozenset()
    assert table.ambiguous() == {word for word in table.vocabulary() if len(table.read(word)) > 1}
    assert table.writable() <= frozenset(range(two_discs.LETTERS))


def test_the_sign_of_the_row_as_the_stem_reads_back_as_its_own_letter(drawn):
    table = drawn.standing(5).table(two_discs.Shape("sign", "none"))

    assert table.write(6, 0) == {"k"} and table.read("k") == {6}
    assert table.read("f") == table.read("p") == {8}, "f in quarters 1 and 2, p in 3 and 4: one place of the row"


def test_a_nest_adds_the_neighbouring_items_and_a_gap_meets_nothing_without_it(drawn):
    bare = drawn.standing(0)
    nest = drawn.standing(0, reach=1)

    assert bare.inner[4][53] == ()
    assert ["".join(lying.signs) for lying in nest.inner[4][53]] == ["otodal", "sheky"]
    assert [lying.off for lying in nest.outer[53]] == [0, -1, 1]
    assert ["".join(lying.signs) for lying in nest.outer[53]] == ["qokar", "daram", "okal"]
    after = nest.outer[53][2]
    assert after.under == 0 and after.piece("tail.with") == "okal" and after.piece("head.with") == "o"
    for shape in (two_discs.Shape("whole", "whole", 3), two_discs.Shape("head.row", "tail.row")):
        for place in range(two_discs.PLACES):
            assert bare.words_at(place, shape) <= nest.words_at(place, shape)


def test_the_dial_is_a_mark_of_the_inner_disc_set_on_the_middle_of_a_sign(drawn):
    assert drawn.dial_angle("drawn") == pytest.approx(drawn.place_angles[0])
    assert 292.4 < drawn.dial_angle("v3") < 295.6 and 305.2 < drawn.dial_angle("v4") < 309.1
    standing = drawn.standing(17, "v4")
    assert standing.degrees == pytest.approx((drawn.place_angles[17] - drawn.dial_angle("v4")) % 360)
    with pytest.raises(ValueError):
        drawn.dial_angle("v1")
    with pytest.raises(ValueError):
        drawn.standing(68)


def test_the_matched_wheel_keeps_the_items_and_the_row_and_moves_them():
    drawn = two_discs.Discs.drawn()
    dealt = two_discs.Discs.dealt(3)

    assert dealt.row == drawn.row
    for ring in (1, 3, 4):
        assert collections.Counter(dealt.items(ring)) == collections.Counter(drawn.items(ring))
        assert [len(item) for item in dealt.items(ring)] == [len(item) for item in drawn.items(ring)]
    assert any(dealt.items(ring) != drawn.items(ring) for ring in (1, 3, 4))
    assert dealt.dial_angle("v3") == drawn.dial_angle("v3"), "the items with a mark stay where they are drawn"
    assert two_discs.Discs.dealt(3).items(1) == dealt.items(1) and two_discs.Discs.dealt(4).items(1) != dealt.items(1)
    assert cut.items.cache_info().currsize, "the drawn wheel is still the wheel of the process"


def test_the_shapes_are_all_different_and_none_copies_nothing():
    found = two_discs.shapes()

    assert len(found) == len(set(found)) == 9 * 22 - 1
    with pytest.raises(ValueError):
        two_discs.Shape("none", "none")
    with pytest.raises(ValueError):
        two_discs.Shape("whole", "whole", 2)
