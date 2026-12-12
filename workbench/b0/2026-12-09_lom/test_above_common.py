"""
Tests of above_common.py. Run from data/ with the path of above_run.py's docstring:
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-09_lom/ -q
"""

from __future__ import annotations

import functools

import numpy as np
import pytest

import beat_common as beat
import above_common as above
from box.wheel import cut
from box.wheel import two_discs


@functools.cache
def drawn() -> two_discs.Discs:
    return two_discs.Discs.drawn()


@functools.cache
def hand() -> tuple:
    text = above.manuscript("hand 2", "clean")
    words = above.worded(text, drawn())
    return text, words, above.seams_of(text, words), above.kept_table(drawn(), words.keys)


def names(discs: two_discs.Discs, ring: int) -> list[str]:
    return ["".join(signs) for signs in discs.items(ring)]


def test_turn_is_the_turn_of_two_discs() -> None:
    for turn in (0, 17, 64):
        assert above.turn_degrees(drawn(), turn) == pytest.approx(drawn().standing(turn).degrees)


def test_above_without_tolerance_is_what_a_line_through_the_point_crosses() -> None:
    discs = drawn()
    lies = above.above(discs, tolerance=0.0)
    starts, widths = above.arcs(discs, two_discs.INNER_RINGS)
    for turn in (3, 40, 64):
        middles = (starts + widths / 2 + above.turn_degrees(discs, turn)) % 360
        crossed = cut.cross_many(discs.layouts[two_discs.OUTER_RING], middles).item
        for item, over in enumerate(crossed):
            wanted = [] if int(over) == cut.GAP else [int(over)]
            assert np.flatnonzero(lies[turn, above.FORMS.index("middle"), item]).tolist() == wanted


def test_tolerance_only_adds() -> None:
    exact, slack = above.above(drawn(), 0.0), above.above(drawn(), 0.5)
    assert (slack | exact == slack).all()
    assert slack.sum() > exact.sum()


def test_oteeody_lies_under_qokar_at_the_turns_of_the_composed_procedure() -> None:
    found = {form: set(above.under_turns(drawn(), form).tolist()) for form in above.FORMS}
    assert {64, 65} <= found["start"]
    assert 63 in found["middle"]
    assert set(above.UNDER_QOKAR) <= found["start"] | found["middle"] | found["end"]


def test_end_and_start_of_a_word() -> None:
    tails, heads = above.tails_of(drawn()), above.heads_of(drawn())
    inner = ["".join(signs) for _, _, signs in above.inner_items(drawn())]

    def end_of(word: str) -> tuple[str, set[str]]:
        key = above.end_key(above.word_signs((word,)), tails)
        return key, {inner[item] for item in tails.get(key, ())}

    assert end_of("qokeedy") == ("eedy", {"oteeody"})
    assert end_of("qokeody") == ("eody", {"oteeody"})
    assert end_of("daiin") == ("daiin", {"daiin", "chedaiin"})
    assert end_of("qokain") == ("in", {"daiin", "chedaiin", "aiin"})
    assert end_of("qokal")[1] == {"dal", "deeodal", "otodal", "otal"}
    assert end_of("cthe") == ("e", {"e"})

    outer = names(drawn(), two_discs.OUTER_RING)

    def start_of(word: str) -> tuple[str, set[str]]:
        key = above.start_key(above.word_signs((word,)), heads)
        return key, {outer[item] for item in heads.get(key, ())}

    assert start_of("qokeedy") == ("qok", {"qokar"})
    assert start_of("okeedy") == ("okee", {"okees", "okeey"})
    assert start_of("chedy") == ("", set())
    assert start_of("shedy") == ("she", {"sher"})
    assert start_of("tedy") == ("", set())


def test_table_says_what_above_says() -> None:
    discs = drawn()
    _, words, _, table = hand()
    lies = above.above(discs)
    below = above.item_numbers(discs, "oteeody", True)
    over = above.item_numbers(discs, "qokar", False)
    end, start = words.keys.ends.index("eedy"), words.keys.starts.index("qok")
    assert (table[:, :, end, start] == lies[:, :, below][:, :, :, over].any((2, 3))).all()


def test_seams_are_neighbours_inside_lines() -> None:
    text, _, seams, _ = hand()
    assert (text.line[seams.second] == text.line[seams.second - 1]).all()
    assert len(seams.end) == int((text.line[1:] == text.line[:-1]).sum())
    one = int(np.flatnonzero(seams.yq)[0])
    assert text.units[seams.second[one]][0] == "q"
    assert "".join(text.units[seams.second[one] - 1]).endswith("y")


def test_measures_on_a_made_table() -> None:
    found = np.zeros((68, 6), dtype=bool)
    found[5, [0, 1, 2]] = True
    found[9, [3, 4]] = True
    found[11, [2, 5]] = True
    paragraph = np.array([0, 0, 0, 1, 1, 1])
    yq = np.array([True, False, False, True, False, False])
    assert above.by_stretch(found, paragraph).tolist() == [True, True, True, True, True, False]
    assert above.best_turns(found[:, yq & (paragraph == 0)]).tolist() == [5]

    share, count = above.bound_stretch(found, yq, paragraph)
    everywhere = found[:, ~yq].mean(axis=0).sum()
    assert count == 4
    assert share == pytest.approx((3 - everywhere) / 4)

    held = paragraph == 1
    lift, turns = above.bound_hand(found, yq, held)
    assert turns.tolist() == [5]
    assert lift == pytest.approx(0.0 - found[:, ~yq & held].mean())
    assert np.isnan(above.bound_hand(np.zeros((68, 6), dtype=bool), yq, held)[0])


def test_excess_is_a_share_of_every_neighbour() -> None:
    text, _, seams, _ = hand()
    excess = above.excess_of(text, above.null_rng("lines", 0, "test"), draws=3)
    assert len(excess.weight) == len(seams.end)
    assert ((excess.weight >= 0) & (excess.weight <= 1)).all()
    assert 0 < excess.total < len(seams.end)


def test_two_draws_of_a_null_differ_and_one_draw_repeats() -> None:
    text, words, seams, table = hand()
    for kind in above.WHEEL_NULLS:
        one, two = above.kept_table(beat.wheel(kind, 0), words.keys), above.kept_table(beat.wheel(kind, 1), words.keys)
        assert (one != two).any(), kind
        assert (one == above.kept_table(beat.wheel(kind, 0), words.keys)).all(), kind
        assert (one != table).any(), kind

    dealt = [above.dealt_ends(table, above.null_rng("table", draw, text.name)) for draw in (0, 1, 0)]
    assert (dealt[0] != dealt[1]).any()
    assert (dealt[0] == dealt[2]).all()
    assert sorted(dealt[0].sum((0, 1, 3)).tolist()) == sorted(table.sum((0, 1, 3)).tolist())

    orders = [above.seam.inner_order(text.line, above.null_rng("order", draw, text.name)) for draw in (0, 1, 0)]
    assert (orders[0] != orders[1]).any()
    assert (orders[0] == orders[2]).all()
    moved = above.seams_of(text, words, orders[0])
    assert (moved.end != seams.end).any()
    assert sorted(orders[0].tolist()) == list(range(len(text)))


def test_inner_nulls_keep_ring_1_and_move_the_inner_disc() -> None:
    dealt = beat.wheel("inner slip", 0)
    assert names(dealt, two_discs.OUTER_RING) == names(drawn(), two_discs.OUTER_RING)
    assert names(dealt, 3) != names(drawn(), 3)
    assert sorted(names(dealt, 4)) == sorted(names(drawn(), 4))


def test_null_measures_have_every_measure() -> None:
    text, words, _, table = hand()
    for kind in above.NULLS:
        found = above.null_measured(kind, 0, text, words, "end", table, None)
        assert set(above.MEASURES) <= set(found), kind
        assert 0 <= found["hand"] <= 1, kind
    with pytest.raises(ValueError):
        above.null_measured("nothing", 0, text, words, "end", table, None)


def test_merged_gives_a_word_on_ch_the_start_of_the_word_on_sh() -> None:
    text, words, seams, _ = hand()
    merged = above.worded(text, drawn(), merged=True)
    plain_keys, merged_keys = above.word_keys(text, drawn())[1], above.word_keys(text, drawn(), merged=True)[1]
    changed = [at for at, (one, two) in enumerate(zip(plain_keys, merged_keys)) if one != two]
    assert changed
    assert all(text.units[at][0] == "ch" and not plain_keys[at] and merged_keys[at].startswith("sh") for at in changed)
    assert all(merged_keys[at] for at, units in enumerate(text.units) if units[0] == "ch")
    assert (merged.end == words.end).all()
    assert above.seams_of(text, merged).keyed.sum() > seams.keyed.sum()


def test_without_leaves_out_the_named_seams_only() -> None:
    _, words, seams, _ = hand()
    left = above.without(seams, words.keys, "n", "sh")
    gone = seams.keyed & ~left.keyed
    assert gone.any()
    assert all(words.keys.ends[end].endswith("n") for end in seams.end[gone])
    assert all(words.keys.starts[start].startswith("sh") for start in seams.start[gone])
    still = left.keyed
    assert not any(
        words.keys.ends[end].endswith("n") and words.keys.starts[start].startswith("sh")
        for end, start in zip(left.end[still], left.start[still])
    )
    assert (left.end == seams.end).all()


def test_bound_by_turn_adds_up_to_bound_stretch() -> None:
    _, _, seams, table = hand()
    found = above.kept(table, "start", seams)
    keyed = seams.keyed
    lift, taken, count = above.bound_by_turn(found, seams.yq[keyed], seams.paragraph[keyed])
    share, counted = above.bound_stretch(found, seams.yq[keyed], seams.paragraph[keyed])
    assert count == counted
    assert lift.sum() == pytest.approx(share)
    assert taken.sum() == pytest.approx(round(taken.sum()))
