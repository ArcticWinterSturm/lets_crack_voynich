"""
box.wheel.geometry_vm on the examples of the conversation of 1 Nov 2026 (all with the wheel as drawn) and the
tables for VM2 against the strokes they precompute.
"""

import pytest
import numpy as np

from box.wheel import disc
from box.wheel import geometry_vm as geometry

ZERO = geometry.Rotation.zero()


def crossings(place: int, kind: str = geometry.RULER) -> dict[tuple[int, int], geometry.Crossing]:
    return {(found.side, found.ring): found for found in geometry.pointer(ZERO, place, kind)}


def test_thread_on_d_of_quarter_1_crosses_saly_otey_and_the_gap_beside_l():
    found = crossings(2, geometry.THREAD)

    assert geometry.wheel_items()[2][2].text == "d" and round(geometry.wheel_items()[2][2].start) == 318
    assert {side for side, _ in found} == {geometry.FRONT}
    assert found[geometry.FRONT, 1].text() == "saly"
    assert found[geometry.FRONT, 3].text() == "otey"
    ring4 = found[geometry.FRONT, 4]
    assert ring4.item == geometry.GAP and ring4.is_gap
    assert geometry.wheel_items()[4][ring4.left].text == "l" and geometry.wheel_items()[4][ring4.right].text == "r"
    assert 1 < -ring4.clearance < 2


def test_tolerance_takes_the_nearer_item_and_keeps_the_gap_recognisable():
    found = geometry.thread(ZERO, (2, 2), 4, tolerance=2.0)

    assert found.text() == "l"
    assert found.is_gap and found.clearance < 0
    assert found.halves() == ("l", "")


def test_ruler_on_d_of_quarter_1_crosses_dkals_chety_s_across_the_centre():
    found = crossings(2)

    assert [found[geometry.BACK, ring].text() for ring in (1, 3, 4)] == ["dkals", "chety", "s"]


def test_ruler_on_d_of_quarter_2():
    found = crossings(19)

    assert round(geometry.wheel_items()[2][19].start) == 56
    assert [found[geometry.FRONT, ring].text() for ring in (1, 3, 4)] == ["sh", "dkedar", "x"]
    assert [found[geometry.BACK, ring].text() for ring in (1, 3, 4)] == ["okal", "@172;", "sheky"]


def test_169v_quarter_1_has_d_above_o_left_of_it_and_soefchees_up_right():
    found = geometry.above(ZERO, (2, 9))

    assert round(geometry.wheel_items()[2][9].start) == 354
    assert found.text() == "d"
    left = geometry.wheel_items()[1][geometry.step(found, -1)]
    assert left.text == "o" and 1.5 < geometry.wheel_items()[2][9].start - left.end < 2.5
    assert geometry.wheel_items()[1][geometry.step(found, 1)].text == "soefchees"


def test_169v_quarters_2_and_4_have_a_gap_above_quarter_3_dal():
    quarter_2 = geometry.above(ZERO, (2, 26))
    quarter_3 = geometry.above(ZERO, (2, 43))
    quarter_4 = geometry.above(ZERO, (2, 60))
    ring1 = geometry.wheel_items()[1]

    assert quarter_2.item == geometry.GAP and (ring1[quarter_2.left].text, ring1[quarter_2.right].text) == ("ddal", "yty")
    assert quarter_4.item == geometry.GAP
    assert [ring1[geometry.step(quarter_4, k)].text for k in (-3, -2, -1, 1)] == ["d", "o", "l", "shkeal"]
    assert quarter_3.text() == "dal"


def test_no_thread_crosses_aiin_on_two_rings_but_the_ends_of_saiin_and_daiin():
    angles = np.arange(0, 360, 0.01)
    hits = {}
    for ring in (1, 3, 4):
        item, _, through, *_ = geometry.cross_angles(ring, angles)
        texts = np.array([text.text for text in geometry.wheel_items()[ring]] + [""])
        hits[ring] = (np.char.find(texts[item].astype(str), "aiin") >= 0, through)

    both = (hits[1][0].astype(int) + hits[3][0] + hits[4][0]) >= 2
    assert both.any()
    assert angles[both].min() >= 305.5 and angles[both].max() <= 306.2
    n_over_d = both & (hits[1][1] == 4) & (hits[3][1] == 0)
    assert n_over_d.any()


def test_ring_4_has_k_at_44_and_t_at_118():
    ring4 = geometry.wheel_items()[4]

    assert [round(ring4[place].start) for place in geometry.find_sign("k", 4)] == [44]
    assert [round(ring4[place].start) for place in geometry.find_sign("t", 4)] == [118]


@pytest.mark.parametrize(
    ("place", "ring", "halves"),
    [
        (2, 1, ("sal", "y")),
        (2, 3, ("o", "tey")),
        (3, 3, ("ote", "y")),
        (5, 1, ("v", "s")),
        (5, 3, ("of", "chey")),
        (8, 1, ("okee", "s")),
        (8, 3, ("sh", "es")),
    ],
)
def test_cut_of_the_items_by_the_measured_signs(place, ring, halves):
    # The controller's even split gave okee|s as oke|es and sh|es as she|s; the glyphs measured on the scan put
    # the line 0.2 degrees past the middle of the second e of okees and past the middle of sh.
    assert geometry.thread(ZERO, (2, place), ring).halves() == halves


def test_ch_sh_and_169v_are_one_sign():
    signs = {item.text: [sign.text for sign in item.signs] for ring in (1, 2, 3) for item in geometry.wheel_items()[ring]}

    assert signs["pchchy"] == ["p", "ch", "ch", "y"]
    assert signs["shes"] == ["sh", "e", "s"]
    assert signs["@169;v"] == ["@169;v"]


def test_an_aim_puts_the_target_under_the_tip_of_the_beak():
    beak = geometry.ANCHORS[0]
    target = (3, 6)
    rotation = geometry.Rotation.of("12|34", geometry.aim("12|34", beak, target))
    tip = geometry.anchor_tip(geometry.wheel_items()[1][0])

    found = geometry.cross(rotation, 3, tip)
    assert found.text() == "okeeod" and abs(found.clearance) < 1e-6
    assert rotation.relative(3, 1) == pytest.approx(geometry.signed(tip - geometry.wheel_items()[3][6].start))
    assert geometry.thread(rotation, (1, 0), 1).text() == "v"


def test_an_aim_within_one_disc_is_refused():
    with pytest.raises(ValueError):
        geometry.aim("12|34", geometry.ANCHORS[0], (2, 4))


def test_counts_of_turns():
    assert geometry.rotation_count("1234") == 1
    assert geometry.rotation_count("12|34") == 1 + 7 * (31 + 35) + 3 * (51 + 68)
    assert geometry.rotation_count("12|34", (geometry.ANCHORS[0],), (3,)) == 32


def test_tables_hold_the_strokes_and_survive_a_round_trip(tmp_path):
    tables = geometry.build_tables("12|34")
    tables.save(tmp_path / "geometry.npz")
    loaded = geometry.Tables.load(tmp_path / "geometry.npz")
    pairs = geometry.pair_choices("12|34")

    assert loaded.meta == tables.meta
    for ring in geometry.RINGS:
        assert np.array_equal(loaded.arrays[f"ring{ring}_item"], tables.arrays[f"ring{ring}_item"])
    for choice in (0, 1, 400, len(pairs[0].choices) - 1):
        rotation = geometry.Rotation.of("12|34", *([pairs[0].choices[choice]] if choice else []))
        for place in range(0, 68, 7):
            for found in geometry.pointer(rotation, place, geometry.RULER):
                entry = loaded.lookup(found.ring, (choice,), place, found.side)
                assert (entry["item"], entry["cut"], entry["through"], entry["left"], entry["right"]) == (found.item, found.cut, found.through, found.left, found.right)
    dense = loaded.dense()
    assert dense.shape == (geometry.rotation_count("12|34"), 68, 2, 4)
    assert dense[0, 2, geometry.FRONT, 0] == 1 and dense[0, 2, geometry.BACK, 2] == 17


def test_tables_of_three_discs_index_every_ring_by_its_own_pairs():
    tables = geometry.build_tables("1|2|34", anchors=geometry.ANCHORS[:3] + geometry.ANCHORS[6:7], target_rings=(1, 2, 3))
    pairs = geometry.pair_choices("1|2|34", geometry.ANCHORS[:3] + geometry.ANCHORS[6:7], (1, 2, 3))
    choices = (len(pairs[0].choices) - 1, len(pairs[1].choices) - 1)
    rotation = geometry.Rotation.of("1|2|34", pairs[0].choices[choices[0]], pairs[1].choices[choices[1]])

    assert tables.meta["rings"]["1"]["pairs"] == [1] and tables.meta["rings"]["3"]["pairs"] == [2]
    for found in geometry.pointer(rotation, 30, geometry.RULER):
        assert tables.lookup(found.ring, choices, 30, found.side)["item"] == found.item


def test_a_file_of_another_format_is_refused(tmp_path):
    np.savez(tmp_path / "other.npz", meta=np.array('{"format": "other"}'))

    with pytest.raises(ValueError):
        geometry.Tables.load(tmp_path / "other.npz")


def test_the_rotation_is_the_same_position_as_a_disc_wheel():
    pairs = geometry.pair_choices("12|34")
    rotation = geometry.Rotation.of("12|34", pairs[0].choices[123])

    assert isinstance(rotation.wheel(), disc.Wheel)
    for place in range(0, 68, 5):
        theta = geometry.wheel_items()[2][place].start + rotation.turn(2)
        old = {cut.ring: cut.item.place if cut.item is not None else geometry.GAP for cut in rotation.wheel().at(theta) if cut.ring in geometry.RINGS}
        for ring in geometry.RINGS:
            found = geometry.thread(rotation, (2, place), ring)
            if abs(found.clearance) > 1e-6:
                assert found.item == old[ring]
