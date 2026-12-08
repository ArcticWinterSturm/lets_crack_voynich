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


def written_at_turns(drawn, shape, word, dial="drawn", turns=range(58, two_discs.PLACES), **wide):
    """(turn, places...) of every turn given whose table writes the word."""
    found = []
    for turn in turns:
        places = drawn.standing(turn, dial, **wide).table(shape).places(word)
        if places:
            found.append((turn, *places))
    return found


def test_the_two_words_of_f66r_54_per_shape_and_per_width_of_the_spoke(drawn):
    """
    I290: qok of qokar (ring 1) and eeody / eody of oteeody (ring 4) over the d and r of the fourth quarter. No
    shape writes both words from spokes alone; the cut by the sign under the spoke never writes qokeeody.
    """
    by_row = two_discs.Shape("head.row", "tail.row")
    by_sign = two_discs.Shape("head.without", "tail.with")

    assert written_at_turns(drawn, by_row, "qokeeody") == [(65, 54)]
    assert written_at_turns(drawn, by_row, "qokeody") == []
    assert written_at_turns(drawn, by_sign, "qokeody") == [(63, 53)]
    for dial in two_discs.DIALS:
        assert written_at_turns(drawn, by_sign, "qokeeody", dial, turns=range(two_discs.PLACES)) == []
    assert written_at_turns(drawn, by_row, "qokeody", slack=0.5) == [(65, 54)], "one spoke, half a place of slack"
    assert written_at_turns(drawn, by_row, "qokeody", slack=0.5, nest="outer") == []
    assert written_at_turns(drawn, by_sign, "qokeeody", "v3", slack=0.5) == [(61, 53, 54)]
    assert (65, 55) in written_at_turns(drawn, by_row, "qokeody", reach=1), "the nest of 7 Dec: qok of a neighbour"
    assert written_at_turns(drawn, by_row, "qokeody", reach=1, count="edge") == []


def test_a_neighbour_of_the_nest_counts_the_row_over_itself_or_one_sign(drawn):
    by_item = {"".join(lying.signs): lying for lying in drawn.standing(0, reach=1).outer[50]}
    by_edge = {"".join(lying.signs): lying for lying in drawn.standing(0, reach=1, count="edge").outer[50]}

    assert by_item["qokar"].off == 1 and (by_item["qokar"].row_before, by_item["qokar"].row_after) == (0, 3)
    assert (by_item["qokar"].piece("head.row"), by_item["qokar"].piece("tail.row")) == ("q", "kar")
    assert (by_edge["qokar"].piece("head.row"), by_edge["qokar"].piece("tail.row")) == ("q", "r")
    assert by_edge["daram"] == by_item["daram"], "the item on the spoke is counted as ever"
    assert by_edge["qokar"].piece("tail.with") == "qokar", "the cut by the sign is not a count on the row"


def test_the_nest_and_the_slack_can_be_on_one_part_of_the_wheel_only(drawn):
    inner = drawn.standing(0, reach=1, nest="inner")
    outer = drawn.standing(0, slack=0.5, nest="outer")

    assert [lying.off for lying in inner.outer[53]] == [0] and [lying.off for lying in inner.inner[4][53]] == [-1, 1]
    assert all(lying.on_spoke for ring in (3, 4) for found in outer.inner[ring] for lying in found)
    assert any(not lying.on_spoke for found in outer.outer for lying in found)
    with pytest.raises(ValueError):
        drawn.standing(0, nest="middle")
    with pytest.raises(ValueError):
        drawn.standing(0, slack=0.75)


def test_a_slid_spoke_meets_the_item_half_a_place_of_the_row_aside(drawn):
    on, before, after = drawn.standing(0, slack=0.5).outer[54]

    assert on.on_spoke and "".join(on.signs) == "qokar" and on.signs[on.under] == "r" and on.piece("head.row") == "qok"
    assert before.slid == -0.5 and "".join(before.signs) == "qokar" and before.signs[before.under] == "a"
    assert before.piece("head.row") == "qo" and not before.on_spoke
    assert after.slid == 0.5 and "".join(after.signs) == "okal" and after.off == 0
    assert drawn.standing(0).outer[54] == (on,)
    assert drawn.standing(0, slack=0.5).on_spoke(54)[1] == on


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


def test_a_skip_leaves_signs_of_the_piece_out_and_no_sign_outside_it():
    lying = two_discs.Lying(
        4, 32, ("o", "t", "e", "e", "o", "d", "y"), under=4, row_before=5, row_after=4, beaked=(1, 5)
    )

    assert lying.piece("tail.row") == "eody"
    assert lying.piece("tail.row", "o") == "edy" and lying.piece("whole", "o") == "teedy"
    assert lying.piece("tail.row", "first") == "ody" and lying.piece("tail.row", "under") == "edy"
    assert lying.piece("tail.row", "beak") == "eoy", "the t under the other beak is not in the piece"
    assert lying.piece("tail.row", "row", "d") == "eoy" and lying.piece("tail.row", "row", "k") == "eody"
    assert lying.left_out("head.row", "under", "") == {4} and lying.left_out("head.without", "under", "") == set()
    assert two_discs.Lying(4, 0, ("o",), 0, 1, 1).piece("whole", "o") is None, "nothing left is no piece"
    with pytest.raises(ValueError):
        lying.piece("tail.row", "last")
    with pytest.raises(ValueError):
        two_discs.Skip("o", "on2")


def test_the_standing_that_writes_qokeody_writes_qokedy_with_the_o_left_out(drawn):
    """Turn 65, the spoke of v of the fourth quarter: qok of qokar beside it, eody of oteeody; ring 3 has a gap there."""
    standing = drawn.standing(65, reach=1)
    shape = two_discs.Shape("head.row", "tail.row")

    assert standing.on_spoke(55)[3] is None and "".join(standing.on_spoke(55)[4].signs) == "oteeody"
    assert "qokeody" in standing.words_at(55, shape) and "qokedy" not in standing.words_at(55, shape)
    left_out = standing.words_at(55, shape, two_discs.Skip("o"))
    assert "qokedy" in left_out and "qokeody" not in left_out
    assert "qokeedy" in standing.words_at(54, shape, two_discs.Skip("o"))
    assert "qokedy" in standing.words_at(55, shape, two_discs.Skip("o", "off3"))
    assert standing.words_at(55, shape, two_discs.Skip("o", "on3")) == standing.words_at(55, shape)
    assert standing.words_at(55, shape, two_discs.Skip("o", "on4")) == left_out
    assert standing.table(shape, two_discs.Skip("o")).places("qokedy") == (55,)
    assert len(two_discs.skips()) == len(set(two_discs.skips())) == 35


def test_a_sign_lies_under_the_beak_of_another_ring_as_the_discs_stand(drawn):
    standing = drawn.standing(0)

    assert standing.on_spoke(4)[4].signs == ("m",) and standing.on_spoke(4)[4].beaked == (0,), "under v of the row"
    assert (
        standing.on_spoke(0)[1].signs == ("v",) and standing.on_spoke(0)[1].beaked == ()
    ), "its own v is no beak over it"
    turned = drawn.standing(65).on_spoke(54)[4]
    assert "".join(turned.signs) == "oteeody" and turned.beaked == (1,), "v of the row, quarter 4, over its t"


def test_the_nulls_that_move_the_one_item_of_seven_signs():
    drawn = two_discs.Discs.drawn()
    place = drawn.items(4).index(tuple("oteeody"))

    assert all(two_discs.Discs.dealt(seed).items(4).index(tuple("oteeody")) == place for seed in range(6))
    free = [two_discs.Discs.dealt(seed, matched=False) for seed in range(6)]
    assert any(wheel.items(4).index(tuple("oteeody")) != place for wheel in free)
    assert all(collections.Counter(wheel.items(4)) == collections.Counter(drawn.items(4)) for wheel in free)
    matched = two_discs.Discs.dealt(3)
    slipped = two_discs.Discs.dealt(3, slip=True)
    assert slipped.items(4) == matched.items(4) and slipped.items(3) == matched.items(3)
    assert slipped.atoms[3] == matched.atoms[3] and slipped.atoms[1] == matched.atoms[1]
    by = (slipped.atoms[4][place][0].start - matched.atoms[4][place][0].start) % 360
    assert 0 < by < 360 and slipped.dial_angle("v4") == pytest.approx((matched.dial_angle("v4") + by) % 360)
    width = [(span[-1].end - span[0].start) % 360 for span in slipped.atoms[4]]
    assert width == pytest.approx([(span[-1].end - span[0].start) % 360 for span in matched.atoms[4]])
