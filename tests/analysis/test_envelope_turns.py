import math
import random
import collections

from analysis.kolo import envelope_turns as et


def aim(delta: int, item: str = "x") -> et.Aim:
    return et.Aim(delta, 1, item)


def word(ways: list[tuple[et.Piece, ...]]) -> et.Word:
    decompositions = sum(math.prod(len(piece.aims) for piece in way) for way in ways)
    return et.Word("p", 0, 0, "w", len(ways), decompositions, ways, 1, 1)


def test_runs_go_round_the_circle_and_the_whole_circle_is_one_run():
    assert et.circular_runs({66, 67, 0, 1, 10}) == [[10], [66, 67, 0, 1]]
    assert et.circular_runs(set(range(68))) == [list(range(68))]


def test_a_shuffled_word_keeps_its_q_prefix_in_front_and_its_units():
    chain = tuple((((letter,), False),) for letter in "qokedy")
    rng = random.Random(3)
    out = [et.shuffled_units(chain, "qo", rng) for _ in range(20)]

    assert all(one[:2] == chain[:2] for one in out)
    assert all(collections.Counter(one) == collections.Counter(chain) for one in out)
    assert len(set(out)) > 1


def test_the_turn_of_a_word_is_forced_where_every_way_agrees_on_the_aim_of_its_first_piece():
    agreeing = word([(et.Piece("o", 0, (aim(5),)), et.Piece("l", 1, (aim(9), aim(20)))), (et.Piece("o", 0, (aim(5),)), et.Piece("l", 1, (aim(30),)))])
    torn = word([(et.Piece("o", 0, (aim(5),)),), (et.Piece("ol", 0, (aim(6),)),)])

    assert agreeing.turn((0, 1), strict=True) is None, "two decompositions: not forced whole"
    assert agreeing.turn((0, 1), strict=False) == aim(5)
    assert agreeing.turn((0, 1), last=True, strict=False) is None, "its last piece stands under three aims"
    assert torn.turn((0, 1), strict=False) is None
    assert word([(et.Piece("s", 0, (aim(53),)),)]).turn((0, 1)) == aim(53)


def test_a_role_without_a_turn_hands_the_turn_to_the_next_piece():
    one = word([(et.Piece("o", 0, (aim(0),)), et.Piece("l", 1, (aim(9),)))])

    assert one.turn((1,), strict=False) == aim(9)


def test_conditional_entropy_is_zero_where_the_feature_names_the_turn():
    pairs = [("y", aim(1)), ("y", aim(1)), ("n", aim(16)), ("n", aim(16))]

    assert et.conditional_entropy(pairs) == 0.0
    assert et.conditional_entropy([("y", aim(1)), ("y", aim(16))]) == 1.0
