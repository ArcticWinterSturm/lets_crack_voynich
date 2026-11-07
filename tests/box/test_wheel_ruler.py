"""
box.sources.wheel.glyphs (the measured angle of every glyph and unit) and box.wheel (discs that turn by angles, the
ruler, the thread, words spelled by the pieces of one line).
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from box import wheel
from box.sources import wheel as data
from box.wheel import compose
from box.sources.alphabet import BENCH_BEFORE_7NOV


def test_glyphs_rise_inside_every_item_and_fill_it():
    for ring, found in data.glyph_rings().items():
        for item in found:
            if item.layout == "ray":
                radii = [glyph.inner for glyph in item.glyphs]
                assert radii == sorted(radii), item.text
                continue
            offsets = [(glyph.start - item.start) % 360 for glyph in item.glyphs]
            assert offsets == sorted(offsets), item.text
            assert all(abs(a.end - b.start) < 1e-6 for a, b in zip(item.glyphs, item.glyphs[1:])), item.text
            assert all(0 < (glyph.end - glyph.start) % 360 < 30 for glyph in item.glyphs), item.text


def test_glyphs_keep_the_items_and_ends_of_the_rings():
    rings = data.rings()
    for ring in data.RINGS:
        assert [(item.text, item.start, item.end) for item in data.glyphs(ring)] == [(item.text, item.start, item.end) for item in rings[ring]]


def test_units_cover_their_glyphs_in_order():
    item = next(item for item in data.glyphs(3) if item.text == "chedaiin")
    assert [unit.eva for unit in item.units] == ["ch", "e", "d", "aiin"]
    assert [unit.readings[0] for unit in item.units] == [("ch",), ("e",), ("d",), ("aiin",)]
    old = next(item for item in data.glyphs(3, BENCH_BEFORE_7NOV) if item.text == "chedaiin")
    assert old.units[0].readings == (("e", "e"),)
    assert item.units[0].start == item.start and item.units[-1].end == item.end


def test_dairal_stands_over_v_of_ring_1_and_ends_before_the_end_of_saly():
    (dairal,) = data.glyphs(data.OUTSIDE_RING)
    assert dairal.text == "dairal"
    assert 308.0 <= dairal.start <= 311.0
    assert 311.6 < dairal.end < 321.0


def test_layouts_are_contiguous_runs_of_rings_with_dairal_outside_and_the_centre_inside():
    assert len(wheel.LAYOUTS) == 8
    assert wheel.Wheel("12|34").groups == ((5, 1, 2), (3, 4, 0))
    assert wheel.Wheel("1234").groups == ((5, 1, 2, 3, 4, 0),)
    with pytest.raises(ValueError):
        wheel.Wheel("13|24")


def test_the_ruler_at_202_3_crosses_okeey_and_on_the_other_side_okey():
    ruler = wheel.Wheel().ruler(202.3)
    front = next(cut for cut in ruler.front if cut.ring == 1)
    back = next(cut for cut in ruler.back if cut.ring == 1)
    assert front.item.text == "okeey" and [unit.eva for unit in front.on] == ["o"] and not front.before
    assert back.item.text == "okey" and abs(back.angle - 22.3) < 1e-9


def test_the_thread_has_one_side():
    thread = wheel.Wheel().thread(202.3)
    assert not thread.back and [cut.item.text for cut in thread.front if cut.ring == 1] == ["okeey"]


def test_a_line_in_the_middle_of_an_item_splits_it_into_halves():
    cut = next(cut for cut in wheel.Wheel().at(207.0) if cut.ring == 1)
    assert [unit.eva for unit in cut.before] == ["o", "k", "e"]
    assert [unit.eva for unit in cut.on] == ["e"]
    assert {tuple(unit.eva for unit in before) for before, _ in cut.halves()} == {("o", "k", "e"), ("o", "k", "e", "e")}


def test_rotate_turns_the_inner_disc_by_any_angle_and_leaves_the_wheel_as_it_was():
    still = wheel.Wheel()
    turned = still.rotate(1, 7.25)
    assert still.turns == (0.0, 0.0) and turned.turns == (0.0, 7.25)
    for ring in (3, 4):
        assert texts(turned.at(100.0), ring) == texts(still.at(100.0 - 7.25), ring)
    assert texts(turned.at(100.0), 1) == texts(still.at(100.0), 1)
    with pytest.raises(ValueError):
        still.rotate(0, 1.0)


def test_stacked_discs_carry_the_discs_inside_them():
    independent = wheel.Wheel("1|2|34").rotate(1, 5.0)
    stacked = wheel.Wheel("1|2|34", stacked=True).rotate(1, 5.0)
    assert [independent.turn(ring) for ring in (1, 2, 3)] == [0.0, 5.0, 0.0]
    assert [stacked.turn(ring) for ring in (1, 2, 3, 0)] == [0.0, 5.0, 5.0, 5.0]


def test_every_placement_of_a_word_is_what_a_ruler_there_crosses():
    state = wheel.Wheel()
    found = wheel.placements((tuple("qokey"),), wheel.pieces(state))
    assert found
    for placement in found:
        theta = middle(placement.arc(0)) if placement.arc(0) else 0.0
        turned = state
        if placement.arc(1):
            turned = state.rotate(1, theta - middle(placement.arc(1)))
        ruler = turned.ruler(theta)
        for piece in placement.pieces:
            side = ruler.front if piece.side == wheel.FRONT else ruler.back
            cut = next(cut for cut in side if cut.item is not None and (cut.ring, cut.item.place) == (piece.ring, piece.place))
            halves = {(0, len(before)) for before, _ in cut.halves()} | {(len(cut.item.units) - len(after), len(cut.item.units)) for _, after in cut.halves()}
            assert piece.units in halves | {(0, len(cut.item.units))}, piece.describe()


def test_a_step_between_a_placement_and_itself_is_none():
    found = wheel.placements((tuple("qokey"),), wheel.pieces(wheel.Wheel()))
    total, theta, turns = compose.step_between(found[0], found[0], 2)
    assert total == 0 and theta == 0 and turns == (0.0, 0.0)


def texts(cuts, ring):
    return [cut.item.text if cut.item else None for cut in cuts if cut.ring == ring]


def middle(arc):
    return (arc[0] + arc[1]) / 2


def test_a_ruler_reaches_the_mirror_of_a_placement_without_a_half_turn():
    found = wheel.placements((tuple("qokey"),), wheel.pieces(wheel.Wheel()))
    mirror = compose.Placement(found[0].reading, found[0].pieces, tuple((disc, (lo + 180, hi + 180)) for disc, (lo, hi) in found[0].arcs), ruler=True)
    assert compose.step_between(mirror, found[0], 2)[0] == 0
