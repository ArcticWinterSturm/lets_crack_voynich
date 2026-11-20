"""
analysis.kolo.joints, joint_pieces, word_marks, bench_sides: the word in the signs of the wheel, cut into pieces of
items, with its marks taken out.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from analysis.kolo import joints
from analysis.kolo import word_marks
from analysis.kolo import bench_sides
from analysis.kolo import joint_pieces


def signs(word: str) -> tuple[str, ...]:
    return joint_pieces.bare(joints.signs_of(word))


def test_benches_ch_and_sh_are_one_sign_and_the_rest_goes_letter_by_letter():
    assert joints.signs_of("qokeeody") == ("q", "o", "k", "e", "e", "o", "d", "y")
    assert joints.signs_of("shcthey") == ("sh", "cth", "e", "y")
    assert joints.signs_of("chckhy") == ("ch", "ckh", "y")


def test_a_word_is_cut_into_the_fewest_pieces_of_items():
    assert joint_pieces.cut(signs("qokar")) == (signs("qokar"),), "an item of ring 1 is one piece"
    assert ["".join(piece) for piece in joint_pieces.cut(signs("qokeeody"))] == ["qok", "eeody"], "f66r line 5"
    assert ["".join(piece) for piece in joint_pieces.cut(signs("chckhy"))] == ["ch", "ky"], "the bench read through"
    assert ["".join(piece) for piece in joint_pieces.cut(signs("otchedy"))] == ["ot", "ched", "y"]


def test_a_piece_is_located_only_when_it_stands_in_one_item():
    assert joint_pieces.located(signs("qokar")) == (1, 39, 0, 5)
    assert joint_pieces.located(("o",)) is None, "one sign is never located"
    assert joint_pieces.located(signs("okal")) is None, "okal stands twice on ring 1"


def test_slots_fold_the_gallows_the_benches_and_runs_of_e_and_i():
    slots = ("gallows", "bench", "e", "i")
    assert joints.fold(signs("qokeeedy"), slots) == ("q", "o", "G", "e", "d", "y")
    assert joints.fold(joints.signs_of("cthaiin"), slots + ("through",)) == ("G", "a", "i", "n")
    assert joints.fold(joints.signs_of("shol"), ("bench",)) == ("C", "o", "l")


def test_q_dy_and_ch_sh_come_out_as_marks():
    rest, marks, where = word_marks.strip(signs("qochedy"))
    assert rest == ("o", "e") and marks == ("q", "dy", "ch") and where == {"ch": "inside"}
    assert word_marks.strip(signs("qokeedy"))[:2] == (("o", "k", "e", "e"), ("q", "dy"))
    assert word_marks.q_dy_out(("d", "y")) == ("d", "y"), "dy alone stays"


def test_a_word_splits_after_its_high_place_in_the_first_three_signs():
    assert word_marks.split(signs("qokedy")) == (("q", "o", "k"), ("e", "d", "y"))
    assert word_marks.split(signs("chedy")) == (("ch",), ("e", "d", "y"))
    assert word_marks.split(signs("daiin")) is None
    assert word_marks.fold(signs("qoshey"), frozenset(word_marks.HIGH)) == ("q", "o", "X", "e", "y")


def test_the_start_of_a_word_and_the_place_of_its_gallows():
    assert [bench_sides.start(word) for word in ("cthy", "chol", "qokar")] == ["bench", "ch", "q"]
    assert [bench_sides.place_of_gallows(word) for word in ("ckhy", "qokar", "chckhy")] == [
        "start",
        "after o/qo/y",
        "inside",
    ]
