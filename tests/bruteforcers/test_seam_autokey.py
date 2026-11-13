import collections

import numpy as np
import pytest

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import seam_autokey as sa

PROGRAM = st.Program("q1", ("below", "bench2"), "item")


@pytest.fixture(scope="module")
def world():
    wheel = st.Wheel()
    composer = st.Composer(wheel)
    universe = rd.Universe.of(wheel)
    bound = wr.bind(composer, universe, PROGRAM, sa.GAP)
    return composer, universe, bound


@pytest.fixture(scope="module")
def f58r(world):
    return sa.PageWords.of(world[1], "f58r")


def chain(units):
    return tuple(((tuple(u),), False) for u in units)


def test_seam_units_join_the_a_family():
    assert sa.seam_units(chain([("d",), ("a",), ("i",), ("i",), ("n",)])) == ("d", "aiin")
    assert sa.seam_units(chain([("a", "r")])) == ("ar",)
    assert sa.seam_units(chain([("o",), ("a",)])) == ("o", "a")
    assert sa.seam_units(chain([("ch",), ("e",), ("dy",)])) == ("ch", "e", "dy")


def test_bare_is_the_coverage_of_the_best_turn_per_paragraph(world, f58r):
    _, universe, bound = world
    got = f58r.coverage(universe, [bound.books])
    cov = rd.Coverage(universe, rd.page_of(universe, f58r.sections, lines=f58r.lines))
    best = np.max([cov.per_setting(b).max(0) for b in bound.books], axis=0).sum() / f58r.words
    assert got["bare"][0] == pytest.approx(best)
    assert got["ceiling"][0] >= max(got[rule][0] for rule in wr.AIMS)


def test_a_plant_written_by_the_vm_under_the_aim_is_covered_whole(world, f58r):
    _, universe, bound = world
    plain = [int(x) for x in pl.latin_letters(4000)]
    _, made = sa.write_plant(universe, bound, wr.Rules(aim="last.near"), f58r, plain, 0.0, 11)
    planted = sa.PageWords.of_sections(universe, "f58r", made.sections, f58r.lines)
    got = planted.coverage(universe, [bound.books])
    assert got["last.near"][0] == 1.0


def test_mutual_information_of_a_seam_that_copies_is_the_entropy():
    pairs = [("o", "o"), ("d", "d")] * 50
    assert sa.mutual_information(pairs) == pytest.approx(1.0)
    assert sa.mutual_information([("o", "d"), ("o", "o"), ("d", "d"), ("d", "o")]) == pytest.approx(0.0)
    counts = collections.Counter(pairs)
    assert sa.lifts(counts)[("o", "o")] == (2.0, 50)


def test_the_place_on_a_static_ring_is_the_same_at_every_turn(world):
    composer, _, _ = world
    places = wr.piece_places(composer, st.Program("q1", ("above",), "item"))
    for family in wr.FAMILIES:
        alive = places[family][:, :, 0] >= 0
        for letter in range(st.NP):
            got = set(places[family][alive[:, letter], letter, 0].tolist())
            assert len(got) <= 1


def test_a_plant_under_the_place_is_read_and_covered_whole(world, f58r):
    _, universe, bound = world
    plain = [int(x) for x in pl.latin_letters(4000)]
    rules = wr.Rules(aim=wr.AIM_PLACE)
    _, made = sa.write_plant(universe, bound, rules, f58r, plain, 0.0, 11)
    planted = sa.PageWords.of_sections(universe, "f58r", made.sections, f58r.lines)
    places = [[q[:, :, 0] for q in bound.places]]
    got = planted.coverage(universe, [bound.books], (wr.AIM_PLACE, "bare"), places)
    assert got[wr.AIM_PLACE][0] == 1.0
    ctx = wr.Context.of(universe, made.sections, f58r.lines)
    assert wr.read(ctx, bound, rules).words_read == 1.0


@pytest.mark.parametrize("rule", ["plain.q1", "plain.same"])
def test_a_plant_under_the_plain_letter_is_read_and_covered_whole(world, f58r, rule):
    _, universe, bound = world
    plain = [int(x) for x in pl.latin_letters(4000)]
    rules = wr.Rules(aim=rule)
    _, made = sa.write_plant(universe, bound, rules, f58r, plain, 0.0, 11)
    planted = sa.PageWords.of_sections(universe, "f58r", made.sections, f58r.lines)
    got = planted.coverage(universe, [bound.books], (rule, "bare"))
    assert got[rule][0] == 1.0
    ctx = wr.Context.of(universe, made.sections, f58r.lines)
    assert wr.read(ctx, bound, rules).words_read == 1.0
