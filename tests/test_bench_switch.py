import random
from types import SimpleNamespace

import numpy as np

from analysis.lavice import bench_switch as bs


def slots(*units: str) -> bs.Word:
    return tuple(bs.Slot((), u[1:-1]) if u.startswith("[") else bs.plain(u) for u in units)


def test_bench_groups_of_the_canon_are_benches_and_ch_is_not():
    assert bs.is_bench((("t", "e", "e"), ("e", "t", "e"), ("e", "e", "t"))) == "t"
    sh = tuple(o for x in "srd" for o in ((x, "e", "e"), ("e", x, "e"), ("e", "e", x)))
    assert bs.is_bench(sh) == "sh"
    assert bs.is_bench((("e", "e"),)) == ""
    assert bs.is_bench((("k", "e", "e"), ("e", "t", "e"))) == ""


def test_sites_mark_take_bare_letters_canon_only_written_out_x_ee():
    word = (bs.plain("o"), bs.plain("k"), bs.Slot((("e", "e"),)), bs.plain("y"), bs.Slot((), "t"))
    mark = [(s.first, s.last, s.cls, s.bench) for s in bs.sites_of(word, "mark")]
    canon = [(s.first, s.last, s.cls, s.bench) for s in bs.sites_of(word, "canon")]
    assert mark == [(1, 2, "k", False), (3, 4, "sh", False), (4, 5, "t", True)]
    assert canon == [(1, 3, "k", False), (4, 5, "t", True)]


def test_bench_and_written_out_keep_the_units_length():
    word = (bs.plain("q"), bs.plain("o"), bs.plain("k"), bs.Slot((("e", "e"),)), bs.plain("y"))
    site = bs.sites_of(word, "canon")[0]
    moved = bs.as_bench(word, site)
    assert bs.starts_of(moved, "canon")[-1] == bs.starts_of(word, "canon")[-1] == 6
    assert ("q", "o", "e", "k", "e", "y") in bs.readings_of(moved, "canon")
    back = bs.as_plain(moved, bs.sites_of(moved, "canon")[0], "canon")
    assert bs.readings_of(back, "canon") == bs.readings_of(word, "canon")
    assert bs.readings_of(bs.as_bench(word, bs.sites_of(word, "mark")[0]), "mark") == (("q", "o", "k", "e", "e", "y"),)


def piece(ring: int, readings: tuple) -> SimpleNamespace:
    return SimpleNamespace(ring=ring, readings=readings, describe=lambda: f"r{ring}")


def test_indicator_sees_a_switch_at_the_site_and_into_ring_2_or_4():
    word = SimpleNamespace(reading=("o", "k", "e", "y"), pieces=(piece(1, {("o",)}), piece(4, {("k", "e", "y")})))
    previous = SimpleNamespace(pieces=(piece(1, set()),))
    assert bs.split(word) == [0, 1]
    assert bs.indicator(word, previous, 1, 1) == (True, True)
    assert bs.indicator(word, previous, 2, 1) == (False, False)
    assert bs.indicator(word, previous, 0, 1) == (False, False)
    assert bs.indicator(word, None, 0, 1) is None
    assert bs.indicator(word, None, 1, 3) == (True, True)


def test_measure_sees_benches_on_switches_and_not_random_ones():
    rng = np.random.default_rng(3)
    n = 4000
    strata = rng.integers(0, 40, n)
    hit = rng.random(n) < 0.3
    planted = hit & (rng.random(n) < 0.5)
    dealt = rng.random(n) < planted.mean()
    measure = bs.measure_for("any")
    real = measure(bs.Sites(planted, {"any": hit, "24": hit}, strata, 0, 0, 0), random.Random(1))
    null = measure(bs.Sites(dealt, {"any": hit, "24": hit}, strata, 0, 0, 0), random.Random(1))
    assert real["z"] > 10 and real["rate"] == 1.0
    assert abs(null["z"]) < 3


def test_plant_marks_switch_letters_and_neg_has_as_many_benches():
    bases = [bs.Base("p", 0, ("d", "o", "k", "e", "e", "y"), ((0, 4, 3), (1, 1, 4))), bs.Base("p", 0, ("o", "t", "e", "y"), ((0, 3, 1),))] * 50
    assert bs.eligible(bases[0], "any", "mark") == [0]
    assert bs.eligible(bases[0], "24", "mark") == [0]
    assert bs.eligible(bases[1], "any", "mark") == []
    shim = SimpleNamespace(units=["o"], weights=[1], seam=None)
    shim.seam = SimpleNamespace(draw_overall=lambda rng: ("o",))
    pos, neg, n = bs.plant_texts(bases, "any", "mark", 0.3, shim, 5)
    count = lambda text: sum(s.bench != "" for w in text.words() for s in w)
    assert n == 30
    assert abs(count(pos) - n) <= 4 and abs(count(neg) - n) <= 4
