import random

from analysis.f66r import colops

FAMILY = ("12|34", (3, 30))
COORDINATES = [(FAMILY[0], FAMILY[1], place) for place in range(colops.st.PLACES)]
EVERY_PLACE = list(range(colops.st.PLACES))


def same_sign_pairs(o_only: bool) -> int:
    signs = [s for s in colops.COLUMN if (s == "o") == o_only]
    return sum(signs.count(s) * (signs.count(s) - 1) // 2 for s in set(signs))


def test_a_column_driven_drive_gives_every_reset_and_steps():
    places = colops.drive(EVERY_PLACE, random.Random(1), drawn=False)
    rel, opairs, _ = colops.statistic(places, colops.COLUMN, COORDINATES)
    assert opairs == same_sign_pairs(o_only=True)
    assert 0 < rel <= same_sign_pairs(o_only=False)


def test_the_measure_sees_the_column_and_not_a_drawn_drive():
    driven = colops.drive(EVERY_PLACE, random.Random(2), drawn=False)
    drawn = colops.drive(EVERY_PLACE, random.Random(2), drawn=True)
    assert colops.measure((driven, COORDINATES), random.Random(3))["p"] <= 0.01
    assert colops.measure((drawn, COORDINATES), random.Random(3))["p"] > 0.05
