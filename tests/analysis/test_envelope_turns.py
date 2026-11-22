import json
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


PAIR = "two.near|pair|q1|dr4.33|hr3.20|pr4.33.head.3|ar3.20.head.4|br3.20.tail.1"
NEXT = "two.near|next|q2|dr3.18|hr4.1|pr3.18.head.1|ar3.18.head.4|br3.18.head.4"


def test_a_base_is_told_by_its_parts_with_each_piece_under_the_dial_or_the_hold():
    told = et.features_of(PAIR)
    split = et.features_of("two.near|pair|q1|dr4.33|hr3.20|pr4.33.head.1/r4.33.head.3/0101|ar3.20.head.4|br3.20.tail.1")

    assert told == {"rest": "pair", "quarter": "q1", "dial": "r4.33", "hold": "r3.20", "prefix": "dial.head.3", "a": "hold.head.4", "b": "hold.tail.1"}
    assert split["prefix"] == "dial.head.1/dial.head.3/0101"
    assert et.features_of("two.near|one|q1|dr4.7|hr3.20|pr4.7.head.3|ar3.20.head.4|b-")["b"] == "-"


def test_the_bases_past_sieve_0_come_out_of_the_checkpoints_and_a_short_rest_renames_pair_alone(tmp_path):
    record = {"envelope": {PAIR: {"off": 0.4, "q": 0.54}, NEXT: {"q": 0.51}, PAIR.replace("q1", "q2"): {"q": 0.3}}}
    path = tmp_path / "a.json"
    path.write_text(json.dumps(record))

    assert et.passed_bases([str(path)], None) == sorted([PAIR, NEXT])
    assert et.passed_bases([str(path)], "pairone") == [PAIR.replace("|pair|", "|pairone|")]


def test_the_ranking_goes_by_the_gap_and_counts_the_draws_that_reach_the_drawn_wheel():
    found = {
        et.DRAWN: {"x": {"shares": {"q": 0.5, "qo": 0.6}}, "y": {"shares": {"q": 0.7}}},
        1: {"x": {"shares": {"q": 0.4}}, "y": {"shares": {"q": 0.7}}},
        2: {"x": {"shares": {"q": 0.6}}, "y": {"shares": {"q": 0.69}}},
    }
    rows = et.ranked_rows(["y", "x"], found, [1, 2])

    assert [row["base"] for row in rows] == ["x", "y"]
    assert rows[0]["gap"] == 0.1 and rows[0]["reached"] == 1 and rows[1]["reached"] == 1


def test_a_member_is_above_only_over_its_valid_draws():
    one = et.Compared("m", {"parsed": {"pages": 0.3, "A": 0.2, "B": 0.1}}, [{"parsed": {"pages": 0.2, "A": 0.1, "B": 0.3}}, {"parsed": {"pages": 0.1, "A": 0.3, "B": 0.1}}], 3)
    tie = et.Compared("m", {"parsed": {"pages": 0.2}}, [{"parsed": {"pages": 0.2}}], 0)

    assert one.above() and not tie.above() and not et.Compared("m", one.drawn, [], 5).above()
    assert math.isclose(one.mean("pages"), 0.15) and et.Compared("m", one.drawn, [], 5).mean("pages") is None
