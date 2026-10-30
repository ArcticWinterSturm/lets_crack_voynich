import random

import numpy as np

from box.wheel import icount
from analysis.kolo import jump_map as jm


def tok(units: str, written: str | None = None) -> jm.Tok:
    u = tuple(units.split("."))
    return jm.Tok(written or "".join(u), (u,), u, jm.seam_class(u[-1][-1]))


def test_groups_by_the_canonical_start():
    assert jm.group_of(("q", "o", "k", "e", "e", "y")) == "q"
    assert jm.group_of(("s", "e", "e", "d", "y")) == "sh"
    assert jm.group_of(("s", "o", "r")) == "so"
    assert jm.group_of(("s", "ar")) == "other"
    assert jm.group_of(("p", "e", "e", "d", "y")) == "pch"


def test_distance_to_an_arc_across_zero():
    assert jm.distance((350.0, 10.0), 0.0) == 0.0
    assert jm.distance((350.0, 10.0), 20.0) == 10.0
    assert jm.distance((350.0, 10.0), 300.0) == 50.0
    assert jm.distance((-10.0, 10.0), 355.0) == 0.0


def test_targets_are_the_ring_1_items_of_the_rays():
    assert jm.target_units("q") == ("q", "o", "k", "ar")
    assert jm.target_units("sh") == ("s", "e", "e")
    lo, hi, mid = jm.target_arc(39)
    assert (lo, hi) == (222.3, 231.45) and abs(mid - 226.875) < 1e-9


def test_repeats_see_planted_doubles_and_the_page_null_keeps_the_share():
    rng = random.Random(3)
    pages = []
    for p in range(20):
        lines = []
        for _ in range(10):
            line = []
            for _ in range(8):
                if line and line[-1].canon[0] == "q" and rng.random() < 0.5:
                    line.append(line[-1])
                else:
                    line.append(tok(rng.choice(["q.o.k.ee.y", "ee.d.y", "o.l", "d.aiin", "s.ee.y"])))
            lines.append(line)
        pages.append((f"p{p}", lines))
    rows = jm.repeat_rows(jm.Pairs.of(pages), "q", np.random.default_rng(1))
    assert rows["ident"] > 0.5
    for null in ("free", "page", "seam"):
        assert rows[f"ident {null}"][2] > 3


def test_plant_jump_writes_the_target_and_moves_the_beak():
    layout = [("p1", [8] * 30), ("p2", [8] * 30)]
    letters = list(range(17)) * 50
    shim = icount.Shim([("o", "k", "ar"), ("d", "aiin")])
    target = jm.target_units("q")
    jump = jm.write_plant(layout, letters, target, 0.2, True, 5, shim)
    neg = jm.write_plant(layout, letters, target, 0.2, False, 5, shim)
    count = lambda text: sum(t is not None and t.canon == target for _, lines in text for line in lines for t in line)
    assert count(jump) >= count(neg) > 40
    assert [len(line) for _, lines in jump for line in lines] == [len(line) for _, lines in neg for line in lines]
    assert jump != neg


def test_measure_jump_finds_a_planted_pull_and_not_a_flat_one():
    rng = np.random.default_rng(0)
    n = 4000
    strata = rng.integers(0, 20, n)
    flag = rng.random(n) < 0.15
    flat = jm.JumpData(rng.random(n), strata, flag)
    pulled = jm.JumpData(np.where(flag, rng.random(n) * 0.5 + 0.5, rng.random(n)), strata, flag)
    assert abs(jm.measure_jump(flat, random.Random(1))["z"]) < 3
    assert jm.measure_jump(pulled, random.Random(1))["z"] > 3
