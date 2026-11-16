"""
bruteforcers.short_programs.bench_sieve: the family of programs with a state put through the sieve of I330.
"""

import random

import pytest

from box.language import bench_seam as bs
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import bench_sieve as bz


@pytest.fixture(scope="module")
def world():
    return bz.World.built()


@pytest.fixture(scope="module")
def planted(world):
    base, rules, reset = bz.planted_member(world)
    bound = bz.bound_of(world, base)
    shape = bz.shape_of(bz.LANGUAGE)
    draw = bz.draw_of(bound, base.family, shape, bz.DRAW_SEED)
    return base, bound, shape, draw, bz.written_text(world, bound, base.family, rules, reset, shape, draw)


def test_the_planted_member_passes_the_sieve(planted):
    profile = bs.profile_of(planted[4].lines)

    assert bs.passes(profile)
    assert profile.high_share > 0.9 and profile.low_share < 0.05 and profile.first_share < 0.05


def test_the_planted_text_shuffled_does_not_pass(planted):
    rng = random.Random(3)

    assert not any(bs.passes(bs.profile_of(bs.shuffled(planted[4].lines, rng))) for _ in range(5))


def test_the_planted_program_without_a_state_does_not_pass(world, planted):
    base, bound, shape, draw, _ = planted
    text = bz.written_text(world, bound, base.family, wr.Rules(), "page", shape, draw)

    assert not bs.passes(bs.profile_of(text.lines))


def test_a_page_written_line_by_line_is_the_page_written_at_once_without_a_state(world, planted):
    base, bound, shape, draw, _ = planted
    page, rows = shape.pages[0]
    one = bz.Shape(((page, rows),))
    at_once = wr.write(
        world.universe,
        bound,
        base.family,
        wr.Rules(),
        [[length for row in rows for length in row]],
        [[k for k, row in enumerate(rows) for _ in row]],
        draw.letters[:4000],
        [draw.starts[0]],
        random.Random(1),
    )
    by_lines = bz.written_text(world, bound, base.family, wr.Rules(), "page", one, draw)

    assert [word for line in by_lines.lines for word, _ in line] == [wr.eva(wr.units_written(word)) for word in at_once.sections[0]]


def test_the_family_holds_the_named_members():
    names = {(rules.name, reset) for rules, reset in bz.state_rules()}

    assert ("off", "page") in names and ("aim:random", "line") in names
    for step in (1, 67):
        assert (f"turn:word:{step},aim:last.ahead", "line") in names
    assert ("aim:last.ahead", "line") in names and ("turn:word:17", "page") in names
    assert len(names) == len(bz.state_rules()) == 1 + 2 * (1 + 14 * 3 + 3)


def test_a_member_name_reads_back(world):
    base, rules, reset = bz.planted_member(world)

    assert bz.member_named(bz.member_name(base, rules, reset)) == (base, rules, reset)
    assert bz.kind_of("off") == bz.OFF and bz.kind_of("aim:random") == bz.NULL and bz.kind_of("turn:word:1,aim:last.ahead") == bz.STATE
    with pytest.raises(ValueError):
        bz.member_named("q1+thread4+item|sign_bench|f0|off")


def test_a_row_reads_back_from_its_record(planted):
    row = bz.Row("q1+thread4+item|sign_bench|f0|aim:last.near|line", bs.profile_of(planted[4].lines), 0.151, 2)

    assert bz.Row.of_record(row.as_record()) == row and row.kind == bz.STATE and row.rules_and_reset == "aim:last.near|line"
