import collections

from analysis.kolo import pair_readable as pr
from bruteforcers.short_programs import bench_sieve as bz
from bruteforcers.short_programs import round_trip_prefix as rtp

BASE = "two.near|pair|q3|dr3.25|hr4.1|pr4.1.head.3|ar3.25.head.4|br4.1.tail.1"


def test_a_trip_counts_back_as_letters_back_and_every_letter_apart():
    text = bz.Text([], 0.0, 0, [[(0, 1, 2), (1, 1)], [(2,)]])
    words = [(0, 1, 3), None, (2,)]

    one = pr.counted_trip(words, text)

    assert one.back == round(3 / 6, 4)
    assert one.letters[:3] == (1.0, round(1 / 3, 3), 0.5)
    assert one.letters[3] == -1.0, "a letter not in the text"
    assert sum(0 <= share < pr.LOST_BELOW for share in one.letters) == 1


def test_the_back_counted_here_is_round_trip_prefixs_own():
    trial = rtp.Trial(rtp.DRAW_SEED, rtp.NULL_DRAWS)
    bound = trial.bound(BASE)
    members = [(rules, stretch) for rules, stretch in rtp.member_rules(rtp.TWO) if rules.aim == "plain.q1"][:4]

    for rules, stretch in members:
        assert pr.letters_trip(trial, bound, rules, stretch).back == trial.trip_fields(bound, rules, stretch)["back"], rules.name


def test_an_ending_is_the_longest_of_its_kind_and_the_cover_takes_the_t_of_most_tokens_first():
    b = {"a": [["d"] * 17 for _ in range(68)], "b": [["y"] * 17 for _ in range(68)]}
    words = [
        {"form": "shedy", "ways": [{"end": [(2, 4), (27, 1)]}]},
        {"form": "chedy", "ways": [{"end": [(2, 5)]}]},
        {"form": "otedy", "ways": [{"end": [(27, 2)]}, {"end": [(31, 6)]}]},
        {"form": "sheedy", "ways": []},
        {"form": "chdy", "ways": [{"end": [(45, 0)]}]},
    ]

    assert pr.ending_of("sheedy") == "eedy" and pr.ending_of("shedy") == "edy" and pr.ending_of("chdy") == "dy"
    got = pr.cover(words, "edy", b)
    assert (got.tokens, got.written) == (3, 3)
    assert [(T, n) for T, n, _ in got.chosen] == [(2, 2), (27, 1)]
    assert got.chosen[0][2] == collections.Counter({"d+y": 2})
    assert pr.cover(words, "eedy", b).written == 0


def test_a_cut_is_named_whole_with_its_mark_and_ring_kept():
    assert pr.as_whole("r3.25.head.4") == "r3.25.whole.4"


def test_collisions_split_into_two_items_and_one():
    found = {"t": {"book": {"roles": [{"groups": {"l | l lkeeol": 3, "v | v": 2}}]}}}

    assert pr.collisions_of(found, 0, True) == collections.Counter({"l | l lkeeol": 3})
    assert pr.collisions_of(found, 0, False) == collections.Counter({"v | v": 2})
