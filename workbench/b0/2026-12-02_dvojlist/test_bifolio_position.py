"""
Tests of bifolio_position on made up numbers and pages (no manuscript).

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-12-02_dvojlist timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-02_dvojlist/test_bifolio_position.py -q
"""

from __future__ import annotations

import random

import numpy as np
import pytest

import bifolio_common as common
import bifolio_position as position


def nested(bifolia: int, quire: str = "X") -> dict[str, list[tuple[common.Leaf, common.Leaf]]]:
    pairs = []
    for sheet in range(1, bifolia + 1):
        a, b = sheet, 2 * bifolia + 1 - sheet
        pairs.append(
            tuple(
                common.Leaf(quire, str(sheet), half, (f"f{n}r", f"f{n}v"), ("r", "v"))
                for half, n in (("a", a), ("z", b))
            )
        )
    return {quire: pairs}


def test_residual_link_ignores_what_the_groups_share() -> None:
    rng = np.random.default_rng(1)
    level = rng.normal(size=12) * 5
    shared = [(level[k] + rng.normal(size=4), level[k] + rng.normal(size=4)) for k in range(12)]
    hidden = rng.normal(size=(12, 4))
    linked = [
        (level[k] + hidden[k] + 0.3 * rng.normal(size=4), level[k] + hidden[k] + 0.3 * rng.normal(size=4))
        for k in range(12)
    ]

    blind = position.residual_link(shared, rng, draws=2000)
    seen = position.residual_link(linked, rng, draws=2000)

    assert blind.p > 0.01 and abs(blind.r) < 0.4
    assert seen.r > 0.7 and seen.p < 0.01 and seen.n == 48


def test_difference_link_sees_a_shared_page_value_and_is_flat_without() -> None:
    rng = np.random.default_rng(2)
    hidden = rng.normal(size=21)

    seen = position.difference_link(
        hidden + 0.3 * rng.normal(size=21), hidden + 0.3 * rng.normal(size=21), rng, draws=2000
    )
    ps = [position.difference_link(rng.normal(size=21), rng.normal(size=21), rng, draws=300).p for _ in range(300)]

    assert seen.r > 0.7 and seen.p < 0.01
    assert 0.4 < float(np.mean(ps)) < 0.6
    assert float(np.mean(np.array(ps) < 0.05)) < 0.1


def test_shift_link_counts_every_combination_and_keeps_an_arc_out() -> None:
    rng = np.random.default_rng(3)
    arc = np.sin(np.linspace(0, np.pi, 20))
    smooth = [(arc + 0.05 * rng.normal(size=20), arc + 0.05 * rng.normal(size=20))]
    hidden = rng.normal(size=20)
    linked = [
        (hidden + 0.2 * rng.normal(size=20), hidden + 0.2 * rng.normal(size=20)),
        (hidden[:10], hidden[:10] + 0.1),
    ]

    blind = position.shift_link(smooth)
    seen = position.shift_link(linked)

    assert blind.nulls == 20 and blind.r > 0.9
    assert seen.nulls == 200 and seen.p == pytest.approx(1 / 200)


def test_ordered_quires_and_the_least_p_of_the_shifts() -> None:
    bifolia = nested(3)
    order = {f"f{n}r": n for n in range(1, 7)}
    values = {f"f{n}{side}": float(n) for n in range(1, 7) for side in "rv"}

    quires = position.ordered_quires(bifolia, values, order)
    found, pairs, leaves = quires["X"]

    assert list(found) == [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    assert sorted(pairs) == [(0, 5), (1, 4), (2, 3)]
    assert [leaf.pages[0] for leaf in leaves] == [f"f{n}r" for n in range(1, 7)]
    assert position.least_share(6, pairs) == pytest.approx(2 / 6)


def test_shift_mirror_reaches_its_least_p_on_a_mirror_and_not_on_a_walk() -> None:
    rng = np.random.default_rng(4)
    order = {f"f{n}r": n for n in range(1, 13)}
    bifolia = nested(6)
    setting = {sheet: rng.normal() for sheet in range(1, 7)}
    mirrored = {f"f{n}{side}": setting[min(n, 13 - n)] for n in range(1, 13) for side in "rv"}
    walk = dict(zip((f"f{n}{side}" for n in range(1, 13) for side in "rv"), np.repeat(np.arange(12.0), 2)))

    r, p, combinations, least = position.shift_mirror(position.ordered_quires(bifolia, mirrored, order))
    r_walk, p_walk, _, _ = position.shift_mirror(position.ordered_quires(bifolia, walk, order))

    assert combinations == 12 and least == pytest.approx(1 / 6)
    assert r == pytest.approx(1.0) and p == pytest.approx(1 / 6)
    assert r_walk < 0 and p_walk > 0.5


def test_planted_values_move_each_page_by_its_own_shift() -> None:
    words = [common.Token(("ch", "y"), False)] * 120 + [common.Token(("sh", "y"), False)] * 80
    words += [common.Token(("o", "k", "y"), False)] * 50 + [common.Token(("o", "t", "y"), False)] * 50
    pages = [common.PageText(name, "2", "B", tuple(words)) for name in ("f1r", "f1v", "f2r")]
    quire_of = {page.name: "X" for page in pages}
    shifts = {"f1r": 0.1, "f1v": -0.2}

    for family, variable, start in (("ch", "ch_share", 0.6), ("k", "k_share", 0.5)):
        out = position.planted_values(pages, shifts, quire_of, family, random.Random(5))
        values = common.column(out, variable, False)

        assert 0.05 < values["f1r"] - start < 0.15
        assert -0.27 < values["f1v"] - start < -0.13
        assert values["f2r"] == pytest.approx(start)


def test_arc_of_marks_the_outermost_and_the_innermost_bifolium() -> None:
    arc = position.arc_of(nested(5))

    assert [arc[f"f{n}r"] for n in range(1, 11)] == [-1, 1, 1, 1, -1, -1, 1, 1, 1, -1]
