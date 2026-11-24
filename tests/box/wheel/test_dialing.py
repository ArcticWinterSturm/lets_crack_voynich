"""box.wheel.dialing: the table against the wheel turned by hand, and line 5 of f66r."""

from __future__ import annotations

import itertools

import numpy as np
import pytest

from box.wheel import cut
from box.wheel import disc
from box.wheel import knife
from box.wheel import dialing

RULES = [cut.Rule(cut.SIGN, under) for under in (cut.BEFORE, cut.AFTER, cut.NEARER, cut.SKIP)]


def marker(ring: int, place: int, text: str = "v") -> knife.Marker:
    (found,) = [one for one in knife.markers(rings=(ring,)) if one.place == place and one.text == text]
    return found


def stood(dial_3: knife.Marker, place_3: int, dial_4: knife.Marker, place_4: int) -> disc.Wheel:
    """The wheel with the dials of rings 3 and 4 turned onto their places by hand."""
    angles = dialing.place_angles()
    wheel = disc.Wheel(dialing.LAYOUT)
    wheel = wheel.rotate(1, (angles[place_3] - dial_3.angle - wheel.turn(3)) % 360)
    return wheel.rotate(2, (angles[place_4] - dial_4.angle - wheel.turn(4)) % 360)


def test_the_row_has_68_places_from_the_o_on_the_line_of_the_beginning():
    angles = dialing.place_angles()

    assert len(angles) == dialing.PLACES
    assert 308 < angles[0] < 311
    assert dialing.turns(None).tolist() == [0.0]


def test_a_dial_set_on_a_place_lies_on_the_middle_of_its_sign():
    dial_3, dial_4 = marker(3, 30), marker(4, 1)

    wheel = stood(dial_3, 53, dial_4, 7)

    assert knife.line(wheel, dial_3) == pytest.approx(dialing.place_angles()[53])
    assert knife.line(wheel, dial_4) == pytest.approx(dialing.place_angles()[7])


def test_the_beak_of_ring_3_on_d_of_quarter_4_cuts_qok_out_of_qokar():
    beak = marker(3, 20)
    blade = knife.Knife(beak, 1)
    skip = cut.Rule(cut.SIGN, cut.SKIP)

    assert dialing.table(blade, cut.BEFORE, skip, beak, None)[53][0] == ("q", "o", "k")
    assert dialing.table(blade, cut.ON, skip, beak, None)[53][0] == ("a",)
    assert dialing.table(blade, cut.WHOLE, skip, beak, None)[53][0] == ("q", "o", "k", "a", "r")


@pytest.mark.parametrize("rule", RULES)
def test_the_table_is_what_lies_under_the_mark_of_the_wheel_turned_by_hand(rule):
    rng = np.random.default_rng(3)
    dial_3, dial_4 = marker(3, 30), marker(4, 1)
    blades = [
        (knife.Knife(marker(3, 18, "x"), 4), dial_3, dial_4),
        (knife.Knife(marker(4, 14, "x"), 3), dial_4, dial_3),
        (knife.Knife(marker(1, 0), 4), None, dial_4),
        (knife.Knife(marker(3, 20), 1), dial_3, None),
    ]

    for blade, marker_dial, ring_dial in blades:
        tables = {kind: dialing.table(blade, kind, rule, marker_dial, ring_dial) for kind in dialing.KINDS}
        for _ in range(25):
            place_3, place_4 = (int(one) for one in rng.integers(dialing.PLACES, size=2))
            crossing = knife.under(stood(dial_3, place_3, dial_4, place_4), blade, cut.SIGN)
            places = {3: place_3, 4: place_4}
            row = places[marker_dial.ring] if marker_dial else 0
            column = places[ring_dial.ring] if ring_dial else 0
            for kind in dialing.KINDS:
                assert tables[kind][row][column] == dialing.piece_of(crossing, kind, rule)


def test_the_fixed_beak_cuts_eeody_with_171_on_o_and_eody_with_it_on_172():
    blade = knife.Knife(marker(1, 0), 4)
    dial = marker(4, 17, "@1171;")
    skip = cut.Rule(cut.SIGN, cut.SKIP)

    got = dialing.reach(blade, cut.AFTER, skip, None, dial)[0]

    assert got[34] == {("e", "e", "o", "d", "y")}
    assert ("e", "o", "d", "y") in got[33]
    assert ("e", "e", "o", "d", "y") in got[33]


@pytest.mark.parametrize("rule", RULES)
def test_a_dial_anywhere_on_its_sign_reaches_what_its_middle_cuts(rule):
    dial_3, dial_4 = marker(3, 30), marker(4, 1)
    blades = [(knife.Knife(marker(3, 18, "x"), 4), dial_3, dial_4), (knife.Knife(marker(1, 0), 4), None, dial_4), (knife.Knife(marker(3, 20), 1), dial_3, None)]

    for blade, marker_dial, ring_dial in blades:
        for kind in dialing.KINDS:
            exact = dialing.table(blade, kind, rule, marker_dial, ring_dial)
            wide = dialing.reach(blade, kind, rule, marker_dial, ring_dial)
            for row, reached in zip(exact, wide):
                for piece, pieces in zip(row, reached):
                    assert piece is None or piece in pieces


def test_a_table_takes_no_choice_and_no_dial_of_another_disc():
    beak_3, beak_4 = marker(3, 20), marker(4, 1)
    blade = knife.Knife(beak_3, 4)

    with pytest.raises(ValueError):
        dialing.table(blade, cut.BEFORE, cut.Rule(cut.SIGN, cut.BOTH), beak_3, beak_4)
    with pytest.raises(ValueError):
        dialing.table(blade, cut.BEFORE, cut.Rule(cut.SIGN, cut.SKIP), beak_4, beak_3)
    with pytest.raises(ValueError):
        dialing.table(blade, "middle", cut.Rule(cut.SIGN, cut.SKIP), beak_3, beak_4)


def test_a_count_takes_so_many_signs_of_the_item_wherever_the_line_lies_in_it():
    beak = marker(3, 20)
    blade = knife.Knife(beak, 1)
    skip = cut.Rule(cut.SIGN, cut.SKIP)

    for place in (52, 53, 54):
        assert dialing.table(blade, "first3", skip, beak, None)[place][0] == ("q", "o", "k")
        assert dialing.table(blade, "last2", skip, beak, None)[place][0] == ("a", "r")
        assert dialing.table(blade, "droplast2", skip, beak, None)[place][0] == ("q", "o", "k")
        assert dialing.table(blade, "first6", skip, beak, None)[place][0] == ("q", "o", "k", "a", "r")
        assert dialing.table(blade, "dropfirst5", skip, beak, None)[place][0] is None


def test_a_count_on_the_row_writes_qokeeody_and_qokeody_at_one_turn():
    beak, hold = marker(3, 20), marker(4, 33, "x")
    skip = cut.Rule(cut.SIGN, cut.SKIP)
    head = dialing.row_count_table(knife.Knife(beak, 1), dialing.FIRST_ROW, skip, beak, None, nearest=True)
    tail = dialing.row_count_table(knife.Knife(beak, 4), dialing.LAST_ROW, skip, beak, hold, nearest=True)
    k4 = 57

    assert [head[place][0] for place in (52, 53, 54)] == [("q",), ("q", "o"), ("q", "o", "k")]
    assert tail[51][k4] == ("e", "e", "o", "d", "y")
    assert tail[52][k4] == ("e", "o", "d", "y")


def test_a_count_on_the_row_counts_the_signs_under_the_item_from_both_ends():
    beak, hold = marker(4, 1), marker(3, 30)
    skip = cut.Rule(cut.SIGN, cut.SKIP)
    blade = knife.Knife(beak, 3)
    whole = dialing.table(blade, cut.WHOLE, skip, beak, hold, nearest=True)
    first = dialing.row_count_table(blade, dialing.FIRST_ROW, skip, beak, hold, nearest=True)
    last = dialing.row_count_table(blade, dialing.LAST_ROW, skip, beak, hold, nearest=True)

    for a, b, c in zip(*(itertools.chain.from_iterable(rows) for rows in (whole, first, last))):
        assert a[: len(b)] == b and a[len(a) - len(c) :] == c
    with pytest.raises(ValueError):
        dialing.row_count_table(blade, dialing.HEAD, skip, beak, hold)


def test_head_and_tail_cut_by_the_sign_under_the_line_and_nearest_fills_the_gaps():
    beak = next(m for m in knife.markers() if m.ring == 4 and m.text == "v")
    hold = next(m for m in knife.markers() if m.ring == 3 and m.text == "v" and m.item == "v")
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    whole = dialing.table(knife.Knife(beak, 3), cut.WHOLE, rule, beak, hold)
    head = dialing.table(knife.Knife(beak, 3), dialing.HEAD, rule, beak, hold)
    tail = dialing.table(knife.Knife(beak, 3), dialing.TAIL, rule, beak, hold)
    near = dialing.table(knife.Knife(beak, 3), dialing.HEAD, rule, beak, hold, nearest=True)

    for a, b, c in zip(*(itertools.chain.from_iterable(rows) for rows in (whole, head, tail))):
        assert (a is None) == (b is None) == (c is None)
        if a is not None:
            assert a[: len(b)] == b and a[len(a) - len(c) :] == c and len(b) + len(c) == len(a) + 1
    assert all(piece is not None for row in near for piece in row)
    assert any(piece is None for row in head for piece in row)
