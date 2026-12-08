"""
The probe of the step that leaves a sign out: the text, the rules, the map against the tables of the component.

Run from the repo:
    PYTHONPATH=scripts:workbench/b0/2026-12-07_disky:workbench/b0/2026-12-08_vynech timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest workbench/b0/2026-12-08_vynech/test_skip_common.py -q
"""

import numpy as np
import pytest

import skip_common as common
from box.wheel import two_discs
from box.control import streams

TURN = 65


@pytest.fixture(scope="module")
def where() -> common.Layout:
    return common.layout((("tutorial", 3),))


@pytest.fixture(scope="module")
def written(where) -> np.ndarray:
    return common.written_by_turn(two_discs.Discs.drawn(), where.text, "drawn", TURN)


def test_the_tutorial_is_twenty_stretches_and_seventeen_pairs_of_neighbours(where):
    assert len(where.text.stretches) == 20 and len(where.text.tokens) == 507
    assert where.starts[0] == 0 and where.starts[1] == 41
    assert len(where.pairs) == 17 and where.unit_of_pair("tutorial").all()
    assert where.class_sizes().sum(axis=1).tolist() == [507, 56, 50]


def test_a_rule_reads_its_own_view_and_section_reads_the_view_of_always():
    rules = common.rules()
    views = [common.view_of(rule) for rule in rules if rule.when != common.SECTION]

    assert len(rules) == len(set(rules)) == len(common.SHAPES) * 41
    assert sorted(views) == list(range(len(common.SHAPES) * common.VIEWS_PER_SHAPE))
    assert common.view_of(common.Rule("b row cut", "o", common.SECTION)) == common.view_of(
        common.Rule("b row cut", "o", two_discs.ALWAYS)
    )


@pytest.mark.parametrize(
    "rule",
    [
        common.Rule("b row cut"),
        common.Rule("b row cut", "o", "always"),
        common.Rule("b row cut", "o", "on3"),
        common.Rule("b line cut (I290)", "row", "off4"),
        common.Rule("b line cut (I290)", "beak", "on1"),
        common.Rule("b row cut", "first", "always"),
        common.Rule("b row cut", "under", "off3"),
    ],
)
def test_the_map_says_what_the_table_of_the_component_writes(where, written, rule):
    skip = None if rule.when == common.NEVER else two_discs.Skip(rule.what, rule.when)
    for r, mode in enumerate(common.MODES.values()):
        table = two_discs.Discs.drawn().standing(TURN, "drawn", **mode).table(common.SHAPES[rule.shape], skip)
        wanted = [any(reading in table.vocabulary() for reading in token.readings) for token in where.text.tokens]
        assert written[r, common.view_of(rule)].tolist() == wanted


def test_the_turn_of_qokeody_writes_qokedy_only_with_the_o_left_out(where, written):
    qokedy = where.text.by_reading["qokedy"]
    qokeody = where.text.by_reading["qokeody"]

    modes = list(common.MODES)
    plain, left_out = common.view_of(common.Rule("b row cut")), common.view_of(common.Rule("b row cut", "o", "always"))

    for mode in ("nest item", "slack", "slack inner"):
        assert not written[modes.index(mode), plain, qokedy].any()
        assert written[modes.index(mode), plain, qokeody].all()
        assert written[modes.index(mode), left_out, qokedy].all()
    for mode in ("bare", "nest edge", "slack outer"):
        assert not written[modes.index(mode), left_out, qokedy].any(), "the spoke alone writes qokeeody only"
    assert written[modes.index("bare"), plain, where.text.by_reading["qokeeody"]].all()


def test_a_stretch_under_section_takes_the_setting_that_writes_more(where, written):
    counts = common.counted(written, where)[:, None]
    ruled = common.by_rule(counts)
    rules = common.rules()
    never = ruled[:, :, :, rules.index(common.Rule("b row cut"))]
    always = ruled[:, :, :, rules.index(common.Rule("b row cut", "o", "always"))]
    section = ruled[:, :, :, rules.index(common.Rule("b row cut", "o", common.SECTION))]

    assert (section[common.ALL] == np.maximum(never[common.ALL], always[common.ALL])).all()
    out = common.leaves_out(counts, common.Rule("b row cut", "o", common.SECTION))
    assert (section[1][out] == always[1][out]).all() and (section[1][~out] == never[1][~out]).all()
    assert counts[common.ALL].max() <= max(len(stretch.tokens) for stretch in where.text.stretches)


def test_the_sums_take_the_best_turn_and_a_common_turn_never_writes_more_than_two_own(where, written):
    counts = np.concatenate([common.counted(written, where)[:, None]] * 2, axis=1)
    counts[:, 1] //= 2
    sums = common.sums_of(counts, where)

    assert (sums.turn == 0).all() or (counts[common.ALL, 1] > counts[common.ALL, 0]).any() is False
    assert (sums.words[common.ALL] == common.by_rule(counts)[common.ALL].max(axis=0)).all()
    own = sums.words[common.ALL][..., where.pairs[:, 0]] + sums.words[common.ALL][..., where.pairs[:, 1]]
    assert (sums.pair <= own).all() and sums.pair.shape == (len(common.MODES), len(common.rules()), 17)
    again = common.Sums.loaded(sums.stored("drawn/drawn/0"), "drawn/drawn/0")
    assert (again.turn == sums.turn).all() and (again.pair == sums.pair).all()


def test_shifted_borders_keep_every_word_on_its_page(where):
    order = common.shifted_order(where, streams.np_rng(common.SEED, "test"))
    page_of = np.array([stretch.page for stretch in where.text.stretches])[where.text.stretch_of]

    assert sorted(order.tolist()) == list(range(507)) and (order != np.arange(507)).all()
    assert (page_of[order] == page_of).all()
    written = np.zeros((1, 507), dtype=bool)
    written[0, :41] = True
    assert common.counted(written, where)[common.ALL, 0, 0] == 41
    assert common.counted(written, where, order)[common.ALL, 0].sum() == 41
    assert common.counted(written, where, order)[common.ALL, 0, 0] < 41


def test_the_null_wheels_are_the_three_of_the_component():
    drawn = two_discs.Discs.drawn()
    place = drawn.items(4).index(tuple("oteeody"))

    assert common.wheel("matched", 0).items(4).index(tuple("oteeody")) == place
    assert common.wheel("slip", 0).items(4) == common.wheel("matched", 0).items(4)
    assert common.wheel("slip", 0).atoms[4] != common.wheel("matched", 0).atoms[4]
    assert common.wheel("ring", 0).items(1) != common.wheel("matched", 0).items(1)
    with pytest.raises(ValueError):
        common.wheel("pooled", 0)
