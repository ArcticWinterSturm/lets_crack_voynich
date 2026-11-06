import random
import collections

import numpy as np
import pytest

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import seam_shape as ss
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


def drawn_table(universe, bound, seed):
    rng = random.Random(seed)
    table = list(ss.keep_table(universe))
    for e in ss.table_entries(universe, bound):
        table[e] = rng.choice([p for p in range(wr.FAMILY) if bound.alive(0)[p]])
    return tuple(table)


def test_the_table_rule_round_trips_its_name():
    rules = wr.Rules(aim=wr.AIM_TABLE, aim_table=(3, wr.KEEP, 67))
    assert wr.rules_named(rules.name) == rules
    with pytest.raises(ValueError):
        wr.Rules(aim=wr.AIM_TABLE)
    with pytest.raises(ValueError):
        wr.Rules(aim="last.near", aim_table=(1,))


def test_the_table_aims_the_beak_by_the_last_unit_and_keep_keeps(world):
    _, universe, _ = world
    pieces = tuple(universe.pieces)
    keys = wr.table_keys(pieces)
    table = tuple(5 if key == "y" else wr.KEEP for key in keys)
    targets = wr.aim_targets(pieces, wr.AIM_TABLE, table)
    for k, piece in enumerate(pieces):
        expected = np.full(wr.FAMILY, 5) if piece[-1] == "y" else np.arange(wr.FAMILY)
        assert (targets[k] == expected).all()


def test_a_plant_under_a_table_is_read_and_covered_whole(world, f58r):
    _, universe, bound = world
    table = drawn_table(universe, bound, 3)
    rules = wr.Rules(aim=wr.AIM_TABLE, aim_table=table)
    plain = [int(x) for x in pl.latin_letters(4000)]
    alive = np.flatnonzero(bound.alive(0))
    shape = [[max(1, len(w[0])) for w in s] for s in f58r.sections]
    made = wr.write(universe, bound, 0, rules, shape, f58r.lines, plain, [int(alive[0])] * len(shape), random.Random(1))
    planted = sa.PageWords.of_sections(universe, "f58r", made.sections, f58r.lines)
    assert ss.coverage_of(universe, planted, [[bound.books[0]]], table) == 1.0
    ctx = wr.Context.of(universe, made.sections, f58r.lines)
    assert wr.read(ctx, bound, rules, (0,)).words_read == 1.0


def test_plants_written_paragraph_by_paragraph_are_the_fixed_draws(world, f58r):
    _, universe, bound = world
    plain = [int(x) for x in pl.latin_letters(ss.PLANT_LETTERS * 3)]
    plants = ss.Plants.drawn(universe, bound, 0, f58r, plain, 2, 5, 0)
    table = drawn_table(universe, bound, 4)
    first = plants.write(table)
    again = plants.write(table)
    assert first[0] == again[0] and first[1] == again[1]
    assert first[0] and 0 <= first[1] < 1


def test_the_shape_of_a_seam_against_itself_is_one_and_against_its_mirror_is_negative():
    seam = collections.Counter({("y", "q"): 40, ("y", "o"): 5, ("n", "o"): 40, ("n", "q"): 5, ("l", "d"): 20})
    seam += collections.Counter({("l", "q"): 10, ("l", "o"): 10, ("y", "d"): 10, ("n", "d"): 10})
    assert ss.weighted_shape(seam, seam) == pytest.approx(1.0, abs=0.02)
    mirror = collections.Counter({(a, {"q": "o", "o": "q"}.get(b, b)): c for (a, b), c in seam.items()})
    assert ss.weighted_shape(mirror, seam) < 0
