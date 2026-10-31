"""
The margin of a control (box.result.margin) and the battery's borderline rule (box.result.borderline), on the
numbers of the battery's own examples: I215 K1 (plant median z 15.6 against 3) stands with a margin, I215 K2 (the
worst |z| of three hands 1.24 or 2.08 against 2) is near its threshold either way.
"""

import math
import random
import dataclasses

import pytest

from box import result
from box import control
from box.control import streams


def checked(*bounds: result.Bound, passed: bool | None = None) -> result.Check:
    passed = all(b.holds() for b in bounds) if passed is None else passed
    return result.Check(passed, "kontrola", bounds=bounds)


def test_a_plant_far_over_its_threshold_stands_with_a_margin():
    k1 = result.bound("K1 plant", 15.6, ">= 3", z=True)
    assert k1.distance() == pytest.approx(12.6)
    assert not checked(k1).near()


@pytest.mark.parametrize("worst", [1.24, 2.08])
def test_every_hand_of_three_under_two_is_near_its_threshold(worst):
    k2 = result.bound("K2 random", [0.3, worst, 0.8], "< 2", summary="every", z=True)
    assert k2.value == worst and k2.sigma == 1.0
    check = checked(result.bound("K1 plant", 15.6, ">= 3", z=True), k2)
    assert check.near() and check.nearest().name == "K2 random"


def test_the_median_of_n_texts_has_the_spread_of_a_median():
    values = [3.0 + 0.1 * k for k in range(25)]
    found = result.bound("plant", values, ">= 3", z=True)
    assert found.value == pytest.approx(4.2)
    assert found.sigma == pytest.approx(math.sqrt(math.pi / 2) / 5)
    assert found.distance() == pytest.approx(1.2 / found.sigma)


def test_a_share_is_decided_by_the_value_whose_crossing_would_change_it():
    plants = [5.0] * 22 + [3.4, 3.6, 2.0]
    most = result.bound("plant", plants, ">= 3", summary="at least 0.9", z=True)
    assert most.holds() and most.value == 3.6 and most.distance() == pytest.approx(0.6)
    far = result.bound("plant", [9.0] * 25, ">= 3", summary="at least 0.9", z=True)
    assert far.value == 9.0 and not checked(far).near()


def test_none_of_few_texts_far_under_the_condition_stands_with_a_margin():
    negatives = result.bound("no turn", [0.2, -0.7, 0.9], ">= 3", summary="at most 0.1", z=True)
    assert negatives.op == "<" and negatives.value == 0.9 and negatives.distance() == pytest.approx(2.1)


def test_a_share_that_no_crossing_can_change_cannot_move():
    two_to_cross = result.bound("negatives", [5.0, 0.1, 0.2, 0.3], ">= 3", summary="at most 0.5", z=True)
    assert two_to_cross.holds() and two_to_cross.value == 0.2
    anything = result.bound("negatives", [5.0, 0.1, 0.2, 0.3], ">= 3", summary="at most 1", z=True)
    assert anything.holds() and anything.distance() == math.inf
    hopeless = result.bound("plant", [float("nan")] * 3, ">= 3", summary="every", z=True)
    assert not hopeless.holds() and hopeless.distance() == -math.inf


def test_a_number_with_no_draw_in_it_never_stands_near():
    own = result.bound("own text", 1.0, ">= 1", sigma=0.0)
    assert own.distance() == math.inf and not checked(own).near()


def test_one_plain_number_falls_back_on_a_quarter_of_the_threshold():
    ratio = result.bound("shuffled over written", 1.46, "> 1")
    assert ratio.sigma == pytest.approx(1 / 8) and ratio.distance() == pytest.approx(3.68)
    with pytest.raises(ValueError, match="threshold of 0"):
        result.bound("excess", 0.2, "> 0")


def test_a_failed_check_far_under_stands_with_a_margin_and_near_it_does_not():
    far = checked(result.bound("plant", 0.4, ">= 3", z=True), result.bound("null", 0.1, "< 2", z=True))
    near = checked(result.bound("plant", 2.6, ">= 3", z=True), result.bound("null", 0.1, "< 2", z=True))
    assert far.passed is False and not far.near()
    assert near.passed is False and near.near() and near.margin() == pytest.approx(-0.4)


def test_a_check_whose_bounds_disagree_with_it_is_refused():
    with pytest.raises(ValueError, match="bounds say otherwise"):
        result.Check(True, "kontrola", bounds=(result.bound("plant", 1.0, ">= 3", z=True),))


def test_groups_stand_apart_and_the_nearest_group_decides():
    clear = (result.bound("A: plant", 9.0, ">= 3", z=True, group="A"),)
    near = (result.bound("B: plant", 3.5, ">= 3", z=True, group="B"),)
    lost = (result.bound("C: plant", 0.0, ">= 3", z=True, group="C"),)
    check = result.Check(True, "aspoň jedna registrace", bounds=clear + near + lost)
    assert check.near() and check.nearest().name == "B: plant"
    assert not result.Check(True, "", bounds=clear + lost).near()


def test_control_bounds_read_the_checks_as_the_verdict_does():
    rule = control.Rule(
        holds="z >= 3",
        checks=(control.Check("K1 plant", "plant", "z >= 3", "every"), control.Check("K2 random", "random", "|z| < 2", "every")),
        power=None,
        show=("z",),
        prediction="none",
    )
    run = control.Control("test", rule, lambda data, rng: {"z": data}, seed=7)
    run.header()
    for hand, (plant, random_z) in enumerate(((7.1, -0.4), (14.3, 1.24), (12.2, 0.9))):
        run.candidate("plant", f"hand {hand}", plant)
        run.candidate("random", f"hand {hand}", random_z)
    verdict = run.verdict()
    bounds = result.control_bounds(run)
    check = result.Check(result.control_passed(verdict), "", bounds=bounds)
    assert [b.value for b in bounds] == [7.1, 1.24]
    assert check.passed and check.near() and check.nearest().name == "K2 random"


def analysed(z: float, verdict: str = "platí") -> result.Result:
    bound = result.bound("K2 random", z, "< 2", z=True)
    return result.Result("bench_neighbours", "Lavice", "?", "Věta.", (), "nula", checked(bound), verdict if bound.holds() else "kontrola neprošla")


def test_a_control_with_a_margin_keeps_its_verdict():
    found = result.borderline(analysed(-0.2), None)
    assert found.verdict == "platí" and found.check.standing == "s rezervou" and found.analysis_verdict == "platí"


def test_near_and_passed_in_the_majority_of_draws_is_borderline():
    found = result.borderline(analysed(1.24), [analysed(z) for z in (0.4, 2.08, 1.9, -0.3, 2.5)])
    assert found.verdict == "hraniční" and found.analysis_verdict == "platí"
    assert found.check.repeats == (True, False, True, True, False) and found.check.standing == "hraniční"


def test_near_and_passed_in_the_minority_of_draws_is_a_failed_control():
    found = result.borderline(analysed(1.9), [analysed(z) for z in (2.4, 2.08, 1.5, 2.3, 2.6)])
    assert found.verdict == "kontrola neprošla" and found.check.standing == "na hranici, neprošla"


def test_failed_near_the_threshold_and_passed_in_the_majority_is_borderline_too():
    found = result.borderline(analysed(2.08), [analysed(z) for z in (0.4, 1.0, 1.9, 2.3, 2.6)])
    assert found.verdict == "hraniční" and found.analysis_verdict == "kontrola neprošla"


def test_a_heavy_analysis_near_its_threshold_is_borderline_unrepeated():
    found = result.borderline(analysed(1.24), None)
    assert found.verdict == "hraniční (neopakováno)" and found.check.repeats == ()


def test_draws_that_did_not_move_the_control_fail_loudly():
    with pytest.raises(ValueError, match="salt reached none"):
        result.borderline(analysed(1.24), [analysed(1.24)] * 5)


def test_no_bounds_and_no_control():
    plain = result.Result("x", "X", "?", "", (), "", result.Check(True, "prošla"), "platí")
    assert result.borderline(plain, None).check.standing == "bez rozhodujícího čísla"
    description = dataclasses.replace(plain, check=result.Check(None, "žádná"), verdict="popis")
    assert result.borderline(description, None).check.standing == ""


def test_a_salted_draw_moves_a_control_built_on_streams():
    def plant_z(salt: int) -> float:
        with streams.salted(salt):
            return random.Random(streams.salted_seed(26)).gauss(0, 1) + streams.rng(26, "plant").gauss(0, 1)

    assert len({plant_z(k) for k in range(result.REPEATS + 1)}) == result.REPEATS + 1
