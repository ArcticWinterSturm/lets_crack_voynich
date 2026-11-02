"""
box.wheel.geometry_vm on the examples of the conversation of 1 Nov 2026 (all with the wheel as drawn) and the
tables for VM2 against the strokes they precompute. The default point is the middle of an item; the start of an
item (point 0, where the strips draw their columns) is kept as tests of the option.
"""

import pytest
import numpy as np

from box.wheel import disc
from box.wheel import geometry_vm as geometry

ZERO = geometry.Rotation.zero()
START = 0.0


def crossings(place: int, kind: str = geometry.RULER, point: float = geometry.DEFAULT_POINT) -> dict[tuple[int, int], geometry.Crossing]:
    return {(found.side, found.ring): found for found in geometry.pointer(ZERO, place, kind, point=point)}


def test_the_default_point_is_the_middle_of_an_item():
    found = geometry.thread(ZERO, (2, 2), 2)

    assert geometry.DEFAULT_POINT == 0.5
    item = geometry.wheel_items()[2][2]
    assert found.angle == pytest.approx(item.start + item.length / 2)


def test_thread_on_d_of_quarter_1_crosses_saly_otey_and_the_gap_between_l_and_r():
    found = crossings(2, geometry.THREAD)

    assert geometry.wheel_items()[2][2].text == "d" and round(geometry.wheel_items()[2][2].start) == 318
    assert {side for side, _ in found} == {geometry.FRONT}
    assert found[geometry.FRONT, 1].halves() == ("sal", "y")
    assert found[geometry.FRONT, 3].halves() == ("o", "tey")
    ring4 = found[geometry.FRONT, 4]
    assert ring4.item == geometry.GAP and ring4.is_gap
    assert geometry.wheel_items()[4][ring4.left].text == "l" and geometry.wheel_items()[4][ring4.right].text == "r"
    assert -ring4.clearance == pytest.approx(1.975)


def test_thread_at_the_start_of_d_has_the_gap_nearer_to_l():
    ring4 = crossings(2, geometry.THREAD, START)[geometry.FRONT, 4]

    assert ring4.item == geometry.GAP and -ring4.clearance == pytest.approx(1.55)


def test_tolerance_takes_the_nearer_item_and_keeps_the_gap_recognisable():
    found = geometry.thread(ZERO, (2, 2), 4, tolerance=2.0)
    at_start = geometry.thread(ZERO, (2, 2), 4, point=START, tolerance=2.0)

    assert found.text() == "r" and found.halves() == ("", "r")
    assert found.is_gap and found.clearance < 0
    assert at_start.text() == "l" and at_start.halves() == ("l", "")


def test_ruler_on_d_of_quarter_1_crosses_dkals_chety_s_across_the_centre():
    found = crossings(2)
    at_start = crossings(2, point=START)

    assert [found[geometry.BACK, ring].text() for ring in (1, 3, 4)] == ["dkals", "chety", "s"]
    assert found[geometry.BACK, 1].halves() == ("dkal", "s")
    assert at_start[geometry.BACK, 1].halves() == ("dka", "ls")


def test_ruler_on_d_of_quarter_2():
    found = crossings(19)
    at_start = crossings(19, point=START)

    assert round(geometry.wheel_items()[2][19].start) == 56
    assert [found[geometry.FRONT, ring].text() for ring in (1, 3, 4)] == ["sh", "dkedar", "x"]
    assert [found[geometry.BACK, ring].text() for ring in (1, 3, 4)] == ["okal", "@172;", "sheky"]
    assert found[geometry.BACK, 4].halves() == ("she", "ky")
    assert at_start[geometry.BACK, 4].halves() == ("sh", "eky")


def test_169v_quarter_1_has_a_gap_between_d_and_soefchees_above_it():
    found = geometry.above(ZERO, (2, 9))
    ring1 = geometry.wheel_items()[1]

    assert round(geometry.wheel_items()[2][9].start) == 354
    assert found.item == geometry.GAP and (ring1[found.left].text, ring1[found.right].text) == ("d", "soefchees")
    assert [ring1[geometry.step(found, k)].text for k in (-2, -1, 1)] == ["o", "d", "soefchees"]


def test_169v_quarter_1_at_its_start_has_d_above_o_left_of_it_and_soefchees_up_right():
    found = geometry.above(ZERO, (2, 9), START)
    ring1 = geometry.wheel_items()[1]

    assert found.text() == "d"
    left = ring1[geometry.step(found, -1)]
    assert left.text == "o" and 1.5 < geometry.wheel_items()[2][9].start - left.end < 2.5
    assert ring1[geometry.step(found, 1)].text == "soefchees"


def test_169v_quarters_2_and_4_have_yty_and_shkeal_above_their_middle():
    quarter_2 = geometry.above(ZERO, (2, 26))
    quarter_3 = geometry.above(ZERO, (2, 43))
    quarter_4 = geometry.above(ZERO, (2, 60))
    ring1 = geometry.wheel_items()[1]

    assert quarter_2.halves() == ("y", "ty")
    assert quarter_4.halves() == ("sh", "keal")
    # Quarter 3 falls 0.025 degrees past the end of dal, below the precision of the measured arcs.
    assert quarter_3.item == geometry.GAP and (ring1[quarter_3.left].text, ring1[quarter_3.right].text) == ("dal", "karody")
    assert -quarter_3.clearance < 0.05


def test_169v_quarters_2_and_4_at_their_start_have_a_gap_above_quarter_3_dal():
    quarter_2 = geometry.above(ZERO, (2, 26), START)
    quarter_3 = geometry.above(ZERO, (2, 43), START)
    quarter_4 = geometry.above(ZERO, (2, 60), START)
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
    ("place", "ring", "point", "halves"),
    [
        (2, 1, 0.5, ("sal", "y")),
        (2, 3, 0.5, ("o", "tey")),
        (3, 3, 0.5, ("ote", "y")),
        (5, 1, 0.5, ("vs", "")),
        (5, 3, 0.5, ("of", "chey")),
        (8, 1, 0.5, ("okees", "")),
        (8, 3, 0.5, ("she", "s")),
        # The controller's even split gave okee|s as oke|es and sh|es as she|s; the glyphs measured on the scan put
        # the line through the start of f 0.2 degrees past the middle of the second e of okees and past the middle of sh.
        (2, 1, START, ("sal", "y")),
        (2, 3, START, ("o", "tey")),
        (3, 3, START, ("ote", "y")),
        (5, 1, START, ("v", "s")),
        (5, 3, START, ("of", "chey")),
        (8, 1, START, ("okee", "s")),
        (8, 3, START, ("sh", "es")),
    ],
)
def test_cut_of_the_items_by_the_measured_signs(place, ring, point, halves):
    assert geometry.thread(ZERO, (2, place), ring, point=point).halves() == halves


def test_ch_sh_and_169v_are_one_sign():
    signs = {item.text: [sign.text for sign in item.signs] for ring in (1, 2, 3) for item in geometry.wheel_items()[ring]}

    assert signs["pchchy"] == ["p", "ch", "ch", "y"]
    assert signs["shes"] == ["sh", "e", "s"]
    assert signs["@169;v"] == ["@169;v"]


def test_an_aim_puts_the_middle_of_the_target_under_the_tip_of_the_beak():
    beak = geometry.ANCHORS[0]
    target = geometry.wheel_items()[3][6]
    rotation = geometry.Rotation.of("12|34", geometry.aim("12|34", beak, (3, 6)))
    tip = geometry.anchor_tip(geometry.wheel_items()[1][0])

    found = geometry.cross(rotation, 3, tip)
    assert found.text() == "okeeod" and found.clearance == pytest.approx(target.length / 2)
    assert found.angle == pytest.approx(target.start + target.length / 2)
    assert rotation.relative(3, 1) == pytest.approx(geometry.signed(tip - target.start - target.length / 2))
    assert geometry.thread(rotation, (1, 0), 1).text() == "v"


def test_an_aim_at_the_start_of_the_target():
    rotation = geometry.Rotation.of("12|34", geometry.aim("12|34", geometry.ANCHORS[0], (3, 6), START))

    found = geometry.cross(rotation, 3, geometry.anchor_tip(geometry.wheel_items()[1][0]))
    assert found.text() == "okeeod" and abs(found.clearance) < 1e-6


def test_an_aim_within_one_disc_is_refused():
    with pytest.raises(ValueError):
        geometry.aim("12|34", geometry.ANCHORS[0], (2, 4))


def test_counts_of_turns():
    separate = 1 + 7 * (31 + 36) + 3 * (51 + 68)
    joined = 1 + 7 * ((31 - 6 + 3) + (36 - 26 + 4)) + 3 * ((51 - 19 + 9) + 68)
    both = 1 + 7 * ((31 + 3) + (36 + 4)) + 3 * ((51 + 9) + 68)

    assert geometry.rotation_count("1234") == 1
    assert geometry.rotation_count("12|34", mode=geometry.SEPARATE) == separate
    assert geometry.rotation_count("12|34", mode=geometry.JOINED) == joined
    assert geometry.rotation_count("12|34") == both
    assert geometry.rotation_count("12|34", (geometry.ANCHORS[0],), (3,), mode=geometry.SEPARATE) == 32


def test_runs_of_neighbouring_marks():
    texts = {ring: [run.text for run in geometry.runs(ring)] for ring in geometry.RINGS}

    assert texts[1] == ["vsar", "od", "lm", "fo", "sy", "ar", "vr", "dol", "ok"]
    assert texts[2] == []
    assert texts[3] == ["od", "lo", "sy"]
    assert texts[4] == ["ovlrm", "efsylkxlr", "osytlsdyd", "xsl"]
    assert geometry.runs(1)[7].places == (42, 43, 44)
    assert (geometry.ANCHORS[4].ring, geometry.ANCHORS[4].place) == (1, 35) and geometry.runs(1)[6].places == (35, 36)


def test_a_wider_rule_joins_the_seam_of_ring_4_into_one_run_across_place_0():
    wide = geometry.RunRule(gap=2.0)
    across = geometry.runs(4, wide)[-1]

    assert across.text == "xslovlrm" and across.places == (33, 34, 35, 0, 1, 2, 3, 4)
    found = geometry.crossing_at(4, 293.0, rule=wide)
    assert found.item == geometry.GAP and found.joined.text() == "xslovlrm" and found.joined.halves() == ("xsl", "ovlrm")
    assert geometry.step(found, 1, joined=True, rule=wide) == 5
    assert geometry.step(found, -1, joined=True, rule=wide) == 32


def test_a_line_between_two_marks_of_a_run_reads_the_gap_or_the_run():
    found = geometry.crossing_at(1, 250.65)

    assert found.item == geometry.GAP
    assert found.joined.text() == "dol" and found.joined.halves() == ("d", "ol") and found.joined.through == -1
    assert found.readings(geometry.SEPARATE) == (found,)
    assert found.readings(geometry.JOINED) == (found.joined,)
    assert found.readings(geometry.BOTH) == (found, found.joined)


def test_a_line_through_a_mark_of_a_run_and_steps_by_items_or_by_units():
    o = geometry.wheel_items()[1][43]
    found = geometry.crossing_at(1, o.start + o.length / 2)
    ring1 = geometry.wheel_items()[1]

    assert found.text() == "o" and found.joined.text() == "dol"
    assert [ring1[geometry.step(found, k)].text for k in (-1, 1)] == ["d", "l"]
    assert [ring1[geometry.step(found, k, joined=True)].text for k in (-1, 1, 2)] == ["okal", "shkeal", "dydas"]


def test_a_word_beside_a_run_is_never_read_as_the_run():
    shkeal = geometry.wheel_items()[1][45]
    found = geometry.crossing_at(1, shkeal.start + 0.1, tolerance=5.0)

    assert found.text() == "shkeal" and found.joined is None


def test_an_aim_at_a_run_puts_its_middle_under_the_tip():
    pair = geometry.pair_choices("12|34")[0]
    at_runs = [choice for choice in pair.choices[1:] if choice.run is not None]
    beak = geometry.ANCHORS[0]
    ring1_run_aims = [choice for choice in geometry.pair_choices("12|34", (geometry.ANCHORS[5],), (1,))[0].choices[1:] if choice.run is not None]

    assert len(at_runs) == 7 * (3 + 4) + 3 * 9
    assert all(choice.run is None for choice in geometry.pair_choices("12|34", mode=geometry.SEPARATE)[0].choices[1:])
    run = geometry.runs(3)[0]
    rotation = geometry.Rotation.of("12|34", geometry.aim("12|34", beak, (3, run.places[0]), run=run))
    found = geometry.cross(rotation, 3, geometry.anchor_tip(geometry.wheel_items()[1][0]))
    assert found.joined.text() == "od" and found.angle == pytest.approx((run.start + run.length / 2) % 360)
    assert [choice.text() for choice in ring1_run_aims] == [found_run.text for found_run in geometry.runs(1)]


def test_tables_hold_the_strokes_and_survive_a_round_trip(tmp_path):
    tables = geometry.build_tables("12|34")
    tables.save(tmp_path / "geometry.npz")
    loaded = geometry.Tables.load(tmp_path / "geometry.npz")
    pairs = geometry.pair_choices("12|34")
    on_runs = 0

    assert loaded.meta == tables.meta
    assert loaded.meta["point"] == 0.5 and loaded.meta["runs"]["mode"] == geometry.BOTH
    for ring in geometry.RINGS:
        assert np.array_equal(loaded.arrays[f"ring{ring}_item"], tables.arrays[f"ring{ring}_item"])
        assert [run["text"] for run in loaded.meta["rings"][str(ring)]["runs"]] == [run.text for run in geometry.runs(ring)]
        assert np.array_equal(loaded.arrays[f"ring{ring}_item_run"], geometry.item_runs(ring))
    assert loaded.arrays["ring1_runs"][7].tolist() == [42, 3]
    for choice in (0, 1, 400, len(pairs[0].choices) - 1):
        rotation = geometry.Rotation.of("12|34", *([pairs[0].choices[choice]] if choice else []))
        for place in range(0, 68, 7):
            for found in geometry.pointer(rotation, place, geometry.RULER):
                entry = loaded.lookup(found.ring, (choice,), place, found.side)
                assert (entry["item"], entry["cut"], entry["through"], entry["left"], entry["right"]) == (found.item, found.cut, found.through, found.left, found.right)
                joined = found.joined
                assert entry["run"] == (geometry.NO_RUN if joined is None else joined.run.index)
                if joined is not None:
                    on_runs += 1
                    assert (entry["run_cut"], entry["run_through"]) == (joined.cut, joined.through)
    assert on_runs > 0
    dense = loaded.dense()
    assert dense.shape == (geometry.rotation_count("12|34"), 68, 2, 4)
    assert dense[0, 2, geometry.FRONT, 0] == 1 and dense[0, 2, geometry.BACK, 2] == 17
    assert loaded.dense("run")[0, 2, geometry.BACK, 3] == 2


def test_separate_tables_have_no_runs_and_carry_their_point():
    tables = geometry.build_tables("12|34", point=START, mode=geometry.SEPARATE)

    assert tables.meta["point"] == START and tables.meta["runs"]["fields"] == []
    assert not any("run" in name for name in tables.arrays)
    assert set(tables.lookup(4, (0,), 2)) == set(geometry.TABLE_FIELDS)
    assert tables.lookup(1, (0,), 2)["item"] == 1 and tables.lookup(1, (0,), 2)["cut"] == 3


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


def test_an_unknown_mode_is_refused():
    with pytest.raises(ValueError):
        geometry.targets(1, "glued")


def test_the_rotation_is_the_same_position_as_a_disc_wheel():
    pairs = geometry.pair_choices("12|34")
    rotation = geometry.Rotation.of("12|34", pairs[0].choices[123])

    assert isinstance(rotation.wheel(), disc.Wheel)
    for place in range(0, 68, 5):
        theta = geometry.point_of(geometry.wheel_items()[2][place], geometry.DEFAULT_POINT) + rotation.turn(2)
        old = {cut.ring: cut.item.place if cut.item is not None else geometry.GAP for cut in rotation.wheel().at(theta) if cut.ring in geometry.RINGS}
        for ring in geometry.RINGS:
            found = geometry.thread(rotation, (2, place), ring)
            if abs(found.clearance) > 1e-6:
                assert found.item == old[ring]
